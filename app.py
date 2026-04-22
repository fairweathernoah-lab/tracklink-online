import os
import sqlite3
from datetime import datetime
from flask import Flask, request, jsonify, send_from_directory, render_template_string

app = Flask(__name__, static_folder=".", static_url_path="")

DB_PATH = os.path.join(os.path.dirname(__file__), "data", "submissions.db")


def get_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            service TEXT,
            message TEXT,
            submitted_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def index():
    return send_from_directory(".", "index.html")


@app.route("/api/quote", methods=["POST"])
def submit_quote():
    data = request.get_json(silent=True) or request.form.to_dict()

    name    = (data.get("name")    or "").strip()
    email   = (data.get("email")   or "").strip()
    phone   = (data.get("phone")   or "").strip()
    service = (data.get("service") or "").strip()
    message = (data.get("message") or "").strip()

    if not name or not email:
        return jsonify({"ok": False, "error": "Name and email are required."}), 400

    conn = get_db()
    conn.execute(
        "INSERT INTO quotes (name, email, phone, service, message, submitted_at) VALUES (?,?,?,?,?,?)",
        (name, email, phone, service, message, datetime.utcnow().isoformat()),
    )
    conn.commit()
    conn.close()

    return jsonify({"ok": True, "message": "Thanks! We'll be in touch within 24 hours."})


ADMIN_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>Admin — Mike's HVAC</title>
<script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-100 min-h-screen font-sans">
<header class="bg-[#162839] text-white px-8 py-5 flex items-center justify-between">
    <div>
        <h1 class="text-xl font-bold tracking-tight">Mike's HVAC — Admin</h1>
        <p class="text-slate-400 text-sm mt-0.5">Quote Submissions</p>
    </div>
    <span class="bg-white/10 text-white text-sm px-3 py-1 rounded-full">{{ count }} total</span>
</header>
<main class="max-w-6xl mx-auto px-8 py-10">
    {% if rows %}
    <div class="bg-white rounded-xl shadow overflow-hidden">
        <table class="w-full text-sm">
            <thead class="bg-slate-50 border-b border-slate-200">
                <tr>
                    <th class="text-left px-5 py-3 font-semibold text-slate-600">#</th>
                    <th class="text-left px-5 py-3 font-semibold text-slate-600">Name</th>
                    <th class="text-left px-5 py-3 font-semibold text-slate-600">Email</th>
                    <th class="text-left px-5 py-3 font-semibold text-slate-600">Phone</th>
                    <th class="text-left px-5 py-3 font-semibold text-slate-600">Service</th>
                    <th class="text-left px-5 py-3 font-semibold text-slate-600">Message</th>
                    <th class="text-left px-5 py-3 font-semibold text-slate-600">Submitted</th>
                </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
                {% for row in rows %}
                <tr class="hover:bg-slate-50 transition-colors">
                    <td class="px-5 py-3 text-slate-400">{{ row['id'] }}</td>
                    <td class="px-5 py-3 font-medium text-slate-800">{{ row['name'] }}</td>
                    <td class="px-5 py-3"><a href="mailto:{{ row['email'] }}" class="text-blue-600 hover:underline">{{ row['email'] }}</a></td>
                    <td class="px-5 py-3 text-slate-600">{{ row['phone'] or '—' }}</td>
                    <td class="px-5 py-3">
                        {% if row['service'] %}
                        <span class="bg-slate-100 text-slate-700 px-2 py-0.5 rounded text-xs font-medium">{{ row['service'] }}</span>
                        {% else %}—{% endif %}
                    </td>
                    <td class="px-5 py-3 text-slate-600 max-w-xs truncate">{{ row['message'] or '—' }}</td>
                    <td class="px-5 py-3 text-slate-400 whitespace-nowrap">{{ row['submitted_at'][:16].replace('T', ' ') }} UTC</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
    {% else %}
    <div class="text-center py-24 text-slate-400">
        <p class="text-4xl mb-4">📋</p>
        <p class="text-lg font-medium">No submissions yet.</p>
        <p class="text-sm mt-1">Quotes submitted through the site will appear here.</p>
    </div>
    {% endif %}
</main>
</body>
</html>"""


@app.route("/admin")
def admin():
    conn = get_db()
    rows = conn.execute("SELECT * FROM quotes ORDER BY id DESC").fetchall()
    conn.close()
    return render_template_string(ADMIN_TEMPLATE, rows=rows, count=len(rows))


if __name__ == "__main__":
    init_db()
    print("\n  Mike's HVAC server running:")
    print("  →  Site:   http://localhost:3000")
    print("  →  Admin:  http://localhost:3000/admin\n")
    app.run(host="0.0.0.0", port=3000, debug=True)

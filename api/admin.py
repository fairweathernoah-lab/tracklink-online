from http.server import BaseHTTPRequestHandler
import os
import psycopg2


TEMPLATE = """<!DOCTYPE html>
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
    <span class="bg-white/10 text-white text-sm px-3 py-1 rounded-full">{count} total</span>
</header>
<main class="max-w-6xl mx-auto px-8 py-10">
    {body}
</main>
</body>
</html>"""

EMPTY = """<div class="text-center py-24 text-slate-400">
    <p class="text-4xl mb-4">&#128203;</p>
    <p class="text-lg font-medium">No submissions yet.</p>
    <p class="text-sm mt-1">Quotes submitted through the site will appear here.</p>
</div>"""


def build_table(rows):
    if not rows:
        return EMPTY
    cells = ""
    for r in rows:
        sid, name, email, phone, service, message, submitted_at = r
        service_tag = (
            f'<span class="bg-slate-100 text-slate-700 px-2 py-0.5 rounded text-xs font-medium">{service}</span>'
            if service else "—"
        )
        ts = str(submitted_at)[:16].replace("T", " ") + " UTC" if submitted_at else "—"
        msg = (message or "—")[:80]
        cells += f"""<tr class="hover:bg-slate-50 transition-colors">
            <td class="px-5 py-3 text-slate-400">{sid}</td>
            <td class="px-5 py-3 font-medium text-slate-800">{name}</td>
            <td class="px-5 py-3"><a href="mailto:{email}" class="text-blue-600 hover:underline">{email}</a></td>
            <td class="px-5 py-3 text-slate-600">{phone or "—"}</td>
            <td class="px-5 py-3">{service_tag}</td>
            <td class="px-5 py-3 text-slate-600 max-w-xs truncate">{msg}</td>
            <td class="px-5 py-3 text-slate-400 whitespace-nowrap">{ts}</td>
        </tr>"""
    return f"""<div class="bg-white rounded-xl shadow overflow-hidden">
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
        <tbody class="divide-y divide-slate-100">{cells}</tbody>
    </table>
</div>"""


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            conn = psycopg2.connect(os.environ["DATABASE_URL"])
            cur = conn.cursor()
            cur.execute("SELECT id, name, email, phone, service, message, submitted_at FROM quotes ORDER BY id DESC")
            rows = cur.fetchall()
            cur.close()
            conn.close()
        except Exception:
            rows = []

        html = TEMPLATE.format(count=len(rows), body=build_table(rows)).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", len(html))
        self.end_headers()
        self.wfile.write(html)

    def log_message(self, *args):
        pass

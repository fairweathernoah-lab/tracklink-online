from http.server import BaseHTTPRequestHandler
import json
import os
import psycopg2
from datetime import datetime


def get_conn():
    return psycopg2.connect(os.environ["DATABASE_URL"])


def ensure_table(conn):
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id SERIAL PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            service TEXT,
            message TEXT,
            submitted_at TIMESTAMPTZ DEFAULT NOW()
        )
    """)
    conn.commit()
    cur.close()


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length) or b"{}")
        except Exception:
            body = {}

        name    = (body.get("name")    or "").strip()
        email   = (body.get("email")   or "").strip()
        phone   = (body.get("phone")   or "").strip()
        service = (body.get("service") or "").strip()
        message = (body.get("message") or "").strip()

        if not name or not email:
            self._respond(400, {"ok": False, "error": "Name and email are required."})
            return

        try:
            conn = get_conn()
            ensure_table(conn)
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO quotes (name, email, phone, service, message) VALUES (%s,%s,%s,%s,%s)",
                (name, email, phone, service, message),
            )
            conn.commit()
            cur.close()
            conn.close()
        except Exception as e:
            self._respond(500, {"ok": False, "error": "Database error."})
            return

        self._respond(200, {"ok": True, "message": "Thanks! We'll be in touch within 24 hours."})

    def _respond(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", len(body))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass

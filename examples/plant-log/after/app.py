"""Plant Log: remembers when you last watered each plant."""
import sqlite3
from datetime import datetime
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs

TITLE = "Plant Log"
DB = Path("/app/data/plants.db")

STYLE = """body{font:18px/1.5 system-ui,sans-serif;max-width:34rem;margin:3rem auto;padding:0 1rem;color:#1d2b22;background:#f4f8f2}
h1{margin-bottom:1rem}form{display:flex;gap:.5rem;margin-bottom:1.5rem}input{flex:1;min-width:0;font:inherit;padding:.5rem;border:1px solid #8aa293;border-radius:6px}
button{font:inherit;padding:.5rem 1rem;border:0;border-radius:6px;background:#22633d;color:#fff}
li{display:flex;justify-content:space-between;padding:.7rem 0;border-top:1px solid #cddbd0}ul{list-style:none;padding:0}"""


def db():
    DB.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB)
    connection.execute("CREATE TABLE IF NOT EXISTS watered (plant TEXT, at TEXT)")
    return connection


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        connection = db()
        rows = connection.execute("SELECT plant, at FROM watered ORDER BY rowid DESC").fetchall()
        connection.close()
        items = "".join(f"<li><b>{escape(plant)}</b><span>{at}</span></li>" for plant, at in rows)
        page = (f"<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content='width=device-width'>"
                f"<title>{TITLE}</title><style>{STYLE}</style><h1>{TITLE}</h1>"
                f"<form method=post><input name=plant aria-label=Plant placeholder='Which plant?' required><button>Watered</button></form>"
                f"<ul>{items or '<li>Nothing watered yet.</li>'}</ul>").encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)

    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()
        plant = parse_qs(body).get("plant", [""])[0].strip()
        if plant:
            connection = db()
            connection.execute("INSERT INTO watered VALUES (?, ?)", (plant, datetime.now().strftime("%d %b, %H:%M")))
            connection.commit()
            connection.close()
        self.send_response(303)
        self.send_header("Location", "/")
        self.end_headers()


ThreadingHTTPServer(("", 8000), Handler).serve_forever()

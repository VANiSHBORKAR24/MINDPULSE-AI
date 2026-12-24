#!/usr/bin/env python3
"""
MindPulse AI — Localhost Study OS Server & Persistent Auth/History Backend
Runs cleanly on http://localhost:8765 using Python standard library (zero external deps).
"""

import hashlib
import hmac
import http.cookies
import json
import mimetypes
import os
import secrets
import sqlite3
import sys
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "mindpulse_data.db"
DEFAULT_PORT = int(os.environ.get("MINDPULSE_PORT", "8765"))
SESSION_COOKIE = "mp_session"


def get_db():
    conn = sqlite3.connect(str(DB_PATH), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    with conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                stream TEXT NOT NULL,
                idealab_id TEXT DEFAULT '',
                pass_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                xp INTEGER DEFAULT 0,
                streak INTEGER DEFAULT 1,
                created_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS sessions (
                token TEXT PRIMARY KEY,
                email TEXT NOT NULL,
                expires_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY,
                email TEXT NOT NULL,
                title TEXT NOT NULL,
                mode TEXT NOT NULL,
                payload_json TEXT NOT NULL,
                updated_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS user_state (
                email TEXT PRIMARY KEY,
                xp INTEGER DEFAULT 0,
                streak INTEGER DEFAULT 1,
                weak_topics_json TEXT DEFAULT '[]',
                quests_json TEXT DEFAULT '{}',
                vibe TEXT DEFAULT 'lofi',
                updated_at INTEGER NOT NULL
            );
            """
        )
        # Seed default student account for quick 1-click internship demo login
        row = conn.execute("SELECT email FROM users WHERE email = ?", ("vanish@lnct.ac.in",)).fetchone()
        if not row:
            salt, h = hash_password("mindpulse2026")
            conn.execute(
                "INSERT INTO users (email, name, stream, idealab_id, pass_hash, salt, xp, streak, created_at) VALUES (?,?,?,?,?,?,?,?,?)",
                ("vanish@lnct.ac.in", "Vanish Borkar", "B.Tech • SmartFab IDEA Lab", "IDEAL0336SAC292023", h, salt, 95, 1, int(time.time())),
            )
    conn.close()


def hash_password(password: str, salt: str | None = None):
    if salt is None:
        salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 120000).hex()
    return salt, digest


def verify_password(password: str, salt: str, expected_hash: str) -> bool:
    _, calc = hash_password(password, salt)
    return hmac.compare_digest(calc, expected_hash)


class MindPulseHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def log_message(self, format, *args):
        pass  # Keep silent when run as background desktop app

    def _send_json(self, code: int, data: dict, cookies_out=None):
        raw = json.dumps(data).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        if cookies_out:
            for c in cookies_out:
                self.send_header("Set-Cookie", c)
        self.end_headers()
        self.wfile.write(raw)

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0:
            return {}
        raw = self.rfile.read(min(length, 5_000_000))
        try:
            return json.loads(raw.decode("utf-8"))
        except Exception:
            return {}

    def _current_session_email(self):
        cookie_hdr = self.headers.get("Cookie", "")
        if not cookie_hdr:
            return None
        c = http.cookies.SimpleCookie()
        try:
            c.load(cookie_hdr)
        except Exception:
            return None
        if SESSION_COOKIE not in c:
            return None
        token = c[SESSION_COOKIE].value
        conn = get_db()
        row = conn.execute(
            "SELECT email, expires_at FROM sessions WHERE token = ?", (token,)
        ).fetchone()
        conn.close()
        if not row or row["expires_at"] < int(time.time()):
            return None
        return row["email"]

    def _issue_session_cookie(self, email: str, remember: bool = True) -> str:
        token = secrets.token_urlsafe(32)
        ttl = 30 * 86400 if remember else 86400
        exp = int(time.time()) + ttl
        conn = get_db()
        with conn:
            conn.execute("INSERT INTO sessions (token, email, expires_at) VALUES (?,?,?)", (token, email, exp))
        conn.close()
        max_age = f"; Max-Age={ttl}" if remember else ""
        return f"{SESSION_COOKIE}={token}; Path=/; HttpOnly; SameSite=Lax{max_age}"

    def _user_profile_payload(self, email: str):
        conn = get_db()
        u = conn.execute("SELECT email, name, stream, idealab_id, xp, streak FROM users WHERE email = ?", (email,)).fetchone()
        st = conn.execute("SELECT xp, streak, weak_topics_json, quests_json, vibe FROM user_state WHERE email = ?", (email,)).fetchone()
        hist_rows = conn.execute(
            "SELECT payload_json FROM history WHERE email = ? ORDER BY updated_at DESC LIMIT 25", (email,)
        ).fetchall()
        conn.close()
        if not u:
            return None
        history = []
        for r in hist_rows:
            try:
                history.append(json.loads(r["payload_json"]))
            except Exception:
                pass
        return {
            "user": {
                "email": u["email"],
                "name": u["name"],
                "stream": u["stream"],
                "idealab_id": u["idealab_id"],
            },
            "state": {
                "xp": st["xp"] if st else u["xp"],
                "streak": st["streak"] if st else u["streak"],
                "weakTopics": json.loads(st["weak_topics_json"]) if st else [],
                "quests": json.loads(st["quests_json"]) if st else {},
                "vibe": st["vibe"] if st else "lofi",
            },
            "history": history,
        }

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/health":
            return self._send_json(200, {"ok": True, "app": "MindPulse AI", "port": self.server.server_address[1]})

        if path == "/api/me":
            email = self._current_session_email()
            if not email:
                return self._send_json(200, {"authenticated": False})
            payload = self._user_profile_payload(email)
            if not payload:
                return self._send_json(200, {"authenticated": False})
            payload["authenticated"] = True
            return self._send_json(200, payload)

        if path == "/" or path == "":
            self.path = "/index.html"

        return super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path
        body = self._read_json()

        if path == "/api/signup":
            email = (body.get("email") or "").strip().lower()
            password = (body.get("password") or "").strip()
            name = (body.get("name") or "Student").strip()
            stream = (body.get("stream") or "B.Tech / Science").strip()
            idealab_id = (body.get("idealab_id") or "").strip()
            remember = bool(body.get("remember", True))
            if not email or len(password) < 4:
                return self._send_json(400, {"ok": False, "error": "Enter valid email and password (4+ chars)."})
            conn = get_db()
            exists = conn.execute("SELECT 1 FROM users WHERE email = ?", (email,)).fetchone()
            if exists:
                conn.close()
                return self._send_json(409, {"ok": False, "error": "Account already exists. Please Sign In instead."})
            salt, ph = hash_password(password)
            with conn:
                conn.execute(
                    "INSERT INTO users (email, name, stream, idealab_id, pass_hash, salt, xp, streak, created_at) VALUES (?,?,?,?,?,?,?,?,?)",
                    (email, name, stream, idealab_id, ph, salt, 25, 1, int(time.time())),
                )
            conn.close()
            cookie = self._issue_session_cookie(email, remember=remember)
            payload = self._user_profile_payload(email)
            payload["ok"] = True
            return self._send_json(200, payload, cookies_out=[cookie])

        if path == "/api/login":
            email = (body.get("email") or "").strip().lower()
            password = (body.get("password") or "").strip()
            remember = bool(body.get("remember", True))
            conn = get_db()
            u = conn.execute("SELECT email, pass_hash, salt FROM users WHERE email = ?", (email,)).fetchone()
            conn.close()
            if not u or not verify_password(password, u["salt"], u["pass_hash"]):
                return self._send_json(401, {"ok": False, "error": "Invalid email or password."})
            cookie = self._issue_session_cookie(email, remember=remember)
            payload = self._user_profile_payload(email)
            payload["ok"] = True
            return self._send_json(200, payload, cookies_out=[cookie])

        if path == "/api/demo-login":
            # Quick 1-click intern login for localhost convenience
            email = "vanish@lnct.ac.in"
            cookie = self._issue_session_cookie(email, remember=True)
            payload = self._user_profile_payload(email)
            payload["ok"] = True
            return self._send_json(200, payload, cookies_out=[cookie])

        if path == "/api/logout":
            cookie_hdr = self.headers.get("Cookie", "")
            c = http.cookies.SimpleCookie()
            try:
                c.load(cookie_hdr)
                if SESSION_COOKIE in c:
                    conn = get_db()
                    with conn:
                        conn.execute("DELETE FROM sessions WHERE token = ?", (c[SESSION_COOKIE].value,))
                    conn.close()
            except Exception:
                pass
            return self._send_json(200, {"ok": True}, cookies_out=[f"{SESSION_COOKIE}=; Path=/; Max-Age=0; HttpOnly"])

        if path == "/api/state":
            email = self._current_session_email()
            if not email:
                return self._send_json(401, {"ok": False, "error": "Not signed in"})
            xp = int(body.get("xp", 0))
            streak = int(body.get("streak", 1))
            weak = json.dumps(body.get("weakTopics", []))
            quests = json.dumps(body.get("quests", {}))
            vibe = str(body.get("vibe", "lofi"))
            conn = get_db()
            with conn:
                conn.execute(
                    """INSERT INTO user_state (email, xp, streak, weak_topics_json, quests_json, vibe, updated_at)
                       VALUES (?,?,?,?,?,?,?)
                       ON CONFLICT(email) DO UPDATE SET
                       xp=excluded.xp, streak=excluded.streak, weak_topics_json=excluded.weak_topics_json,
                       quests_json=excluded.quests_json, vibe=excluded.vibe, updated_at=excluded.updated_at""",
                    (email, xp, streak, weak, quests, vibe, int(time.time())),
                )
            conn.close()
            return self._send_json(200, {"ok": True})

        if path == "/api/history":
            email = self._current_session_email()
            if not email:
                return self._send_json(401, {"ok": False, "error": "Not signed in"})
            snap = body.get("snapshot")
            if not snap or not snap.get("title"):
                return self._send_json(400, {"ok": False, "error": "Invalid snapshot"})
            sid = int(snap.get("id") or int(time.time() * 1000))
            title = str(snap["title"])
            mode = str(snap.get("mode", "mindmap"))
            now = int(time.time())
            conn = get_db()
            with conn:
                conn.execute("DELETE FROM history WHERE email = ? AND lower(title) = lower(?)", (email, title))
                conn.execute(
                    "INSERT INTO history (id, email, title, mode, payload_json, updated_at) VALUES (?,?,?,?,?,?)",
                    (sid, email, title, mode, json.dumps(snap), now),
                )
            conn.close()
            return self._send_json(200, {"ok": True})

        return self._send_json(404, {"ok": False, "error": "Unknown API endpoint"})


def run_server(port: int = DEFAULT_PORT):
    init_db()
    server = ThreadingHTTPServer(("127.0.0.1", port), MindPulseHandler)
    print(f"MindPulse AI running at http://localhost:{port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else DEFAULT_PORT
    run_server(p)

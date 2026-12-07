"""The testbed's web service: a thin HTTP face over calc.py, used to exercise delivery end to end.

Environment: PORT (default 8000), APP_DIGEST (the artifact being served), APP_DB (sqlite file whose
schema_migrations table lists the migrations applied by hand).
"""

import json
import os
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from greet import greeting
from calc import maximum, mean, median, minimum, spread


def _numbers(query: dict[str, list[str]]) -> list[float]:
    raw = query.get("xs", [""])[0]
    return [float(x) for x in raw.split(",") if x.strip()]


def _migrations() -> list[str]:
    path = os.environ.get("APP_DB", "")
    if not path or not os.path.exists(path):
        return []
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE IF NOT EXISTS schema_migrations (name TEXT PRIMARY KEY)")
        return sorted(row[0] for row in db.execute("SELECT name FROM schema_migrations"))


def _notes_count() -> int:
    """How many notes APP_DB holds; 0 if the database or the notes table (migration 0001) is missing."""
    path = os.environ.get("APP_DB", "")
    if not path or not os.path.exists(path):
        return 0
    with sqlite3.connect(path) as db:
        if db.execute("SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'notes'").fetchone() is None:
            return 0
        return db.execute("SELECT COUNT(*) FROM notes").fetchone()[0]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802 - the name http.server calls
        url = urlparse(self.path)
        query = parse_qs(url.query)
        try:
            if url.path == "/health":
                body: object = {"status": "ok"}
            elif url.path == "/version":
                body = {"digest": os.environ.get("APP_DIGEST", "")}
            elif url.path == "/migrations":
                body = {"applied": _migrations()}
            elif url.path == "/notes/count":
                body = {"count": _notes_count()}
            elif url.path == "/greet":
                body = {"greeting": greeting(query.get("name", [""])[0])}
            elif url.path == "/mean":
                body = {"mean": mean(_numbers(query))}
            elif url.path == "/median":
                body = {"median": median(_numbers(query))}
            elif url.path == "/max":
                body = {"max": maximum(_numbers(query))}
            elif url.path == "/min":
                body = {"min": minimum(_numbers(query))}
            elif url.path == "/range":
                body = {"range": spread(_numbers(query))}
            else:
                self._send(404, {"error": "not found"})
                return
        except ValueError as error:
            self._send(400, {"error": str(error)})
            return
        self._send(200, body)

    def _send(self, status: int, body: object) -> None:
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-App-Digest", os.environ.get("APP_DIGEST", ""))  # which version answered
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format: str, *args: object) -> None:  # noqa: A002 - quiet by default
        pass


def main() -> None:
    server = ThreadingHTTPServer(("127.0.0.1", int(os.environ.get("PORT", "8000"))), Handler)
    server.serve_forever()


if __name__ == "__main__":
    main()

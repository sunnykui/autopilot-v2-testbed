import json
import os
import sqlite3
import tempfile
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock

from app import Handler, _notes_count

MIGRATION = Path(__file__).parent / "migrations" / "0001_notes.sql"
DROP_EMPTY = Path(__file__).parent / "migrations" / "0002_drop_empty_notes.sql"


class NotesCountTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = os.path.join(self.tmp.name, "app.db")
        patcher = mock.patch.dict(os.environ, {"APP_DB": self.db})
        patcher.start()
        self.addCleanup(patcher.stop)

    def migrate(self, notes: list[str]) -> None:
        with sqlite3.connect(self.db) as db:
            db.executescript(MIGRATION.read_text())
            db.executemany("INSERT INTO notes (text) VALUES (?)", [(n,) for n in notes])
        db.close()

    def test_missing_database(self) -> None:
        self.assertEqual(_notes_count(), 0)
        self.assertFalse(os.path.exists(self.db))

    def test_unmigrated_database(self) -> None:
        sqlite3.connect(self.db).close()
        self.assertEqual(_notes_count(), 0)

    def test_empty_table(self) -> None:
        self.migrate([])
        self.assertEqual(_notes_count(), 0)

    def test_counts_notes(self) -> None:
        self.migrate(["a", "b", "c"])
        self.assertEqual(_notes_count(), 3)

    def test_drop_empty_notes_migration(self) -> None:
        self.migrate(["a", "", " ", "   ", " b ", "c"])
        self.assertEqual(_notes_count(), 6)
        with sqlite3.connect(self.db) as db:
            db.executescript(DROP_EMPTY.read_text())
        db.close()
        self.assertEqual(_notes_count(), 3)

    def test_endpoint(self) -> None:
        self.migrate(["a", "b"])
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        url = f"http://127.0.0.1:{server.server_address[1]}/notes/count"
        with urllib.request.urlopen(url, timeout=10) as response:
            self.assertEqual((response.status, json.loads(response.read())), (200, {"count": 2}))


if __name__ == "__main__":
    unittest.main()

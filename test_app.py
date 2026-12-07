import json
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

from app import Handler


class MaxEndpointTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()

    def get(self, path: str) -> tuple[int, object]:
        with urllib.request.urlopen(self.base + path, timeout=10) as response:
            return response.status, json.loads(response.read())

    def test_max(self) -> None:
        self.assertEqual(self.get("/max?xs=1,5,3"), (200, {"max": 5.0}))

    def test_max_empty(self) -> None:
        self.assertEqual(self.get("/max?xs="), (200, {"max": 0.0}))

    def test_min(self) -> None:
        self.assertEqual(self.get("/min?xs=1,2,3"), (200, {"min": 1.0}))

    def test_min_unordered(self) -> None:
        self.assertEqual(self.get("/min?xs=3,-2,5"), (200, {"min": -2.0}))

    def test_min_empty_is_bad_request(self) -> None:
        with self.assertRaises(urllib.error.HTTPError) as caught:
            self.get("/min?xs=")
        self.assertEqual(caught.exception.code, 400)
        caught.exception.close()

    def test_range(self) -> None:
        self.assertEqual(self.get("/range?xs=1,2,5"), (200, {"range": 4.0}))

    def test_range_empty_is_bad_request(self) -> None:
        with self.assertRaises(urllib.error.HTTPError) as caught:
            self.get("/range?xs=")
        self.assertEqual(caught.exception.code, 400)
        caught.exception.close()


if __name__ == "__main__":
    unittest.main()

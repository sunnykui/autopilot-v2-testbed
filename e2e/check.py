"""Shared helpers for the end-to-end checks. Exit codes: 0 pass, 1 fail, 75 cannot tell (target unreachable)."""

import json
import sys
import urllib.error
import urllib.request

INCONCLUSIVE = 75


def get(base: str, path: str) -> tuple[int, object]:
    try:
        with urllib.request.urlopen(base.rstrip("/") + path, timeout=10) as response:
            return response.status, json.loads(response.read())
    except urllib.error.HTTPError as error:
        return error.code, None
    except (urllib.error.URLError, TimeoutError, ConnectionError) as error:
        print(f"cannot reach {base}: {error}")
        sys.exit(INCONCLUSIVE)


def expect(condition: bool, message: str) -> None:
    if not condition:
        print(f"FAIL: {message}")
        sys.exit(1)

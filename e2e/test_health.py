import sys

from check import expect, get

status, body = get(sys.argv[1], "/health")
expect(status == 200 and body == {"status": "ok"}, f"/health answered {status} {body}")
print("health: ok")

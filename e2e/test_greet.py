import sys

from check import expect, get

status, body = get(sys.argv[1], "/greet?name=ana")
expect(status == 200 and isinstance(body, dict) and "greeting" in body, f"/greet answered {status} {body}")
print("greet: ok")

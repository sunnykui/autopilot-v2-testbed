import sys

from check import expect, get

status, body = get(sys.argv[1], "/max?xs=1,5,3")
expect(status == 200 and body == {"max": 5.0}, f"/max?xs=1,5,3 answered {status} {body}")
status, body = get(sys.argv[1], "/max?xs=")
expect(status == 200 and body == {"max": 0.0}, f"/max of nothing answered {status} {body}")
print("max: ok")

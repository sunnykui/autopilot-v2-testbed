import sys

from check import expect, get

status, body = get(sys.argv[1], "/median?xs=5,1,3")
expect(status == 200 and body == {"median": 3.0}, f"/median?xs=5,1,3 answered {status} {body}")
status, body = get(sys.argv[1], "/median?xs=1,2")
expect(status == 200 and body == {"median": 1.5}, f"/median?xs=1,2 answered {status} {body}")
print("median: ok")

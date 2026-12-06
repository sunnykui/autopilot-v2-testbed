import sys

from check import expect, get

status, body = get(sys.argv[1], "/mean?xs=2,4,9")
expect(status == 200 and body == {"mean": 5.0}, f"/mean?xs=2,4,9 answered {status} {body}")
status, body = get(sys.argv[1], "/mean?xs=")
expect(status == 200 and body == {"mean": 0.0}, f"/mean of nothing answered {status} {body}")
print("mean: ok")

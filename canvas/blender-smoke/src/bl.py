"""Tiny client for the blender-mcp add-on socket (localhost:9876).
usage: python bl.py <command> [json-params]
       python bl.py code <file.py>      # run a file inside Blender
"""
import json, socket, sys

def call(cmd, params=None, timeout=300):
    s = socket.create_connection(("127.0.0.1", 9876), timeout=10)
    s.settimeout(timeout)
    s.sendall(json.dumps({"type": cmd, "params": params or {}}).encode())
    buf = b""
    while True:
        chunk = s.recv(65536)
        if not chunk:
            break
        buf += chunk
        try:
            out = json.loads(buf.decode())
            s.close()
            return out
        except json.JSONDecodeError:
            continue
    raise RuntimeError("connection closed early")

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "code":
        params = {"code": open(sys.argv[2], encoding="utf-8").read()}
        cmd = "execute_code"
    else:
        params = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
    print(json.dumps(call(cmd, params), indent=2)[:6000])

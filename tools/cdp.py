#!/usr/bin/env python3
"""cdp.py — minimaler Chrome-DevTools-Protocol-Client (nur Standardbibliothek).

Reicht fuer das, was die Entwickler-Werkzeuge dieses Projekts brauchen:
Targets auflisten, eine Seite verbinden, JavaScript auswerten, Screenshot,
Seite neu laden, Netzwerk-Anfragen mitschneiden.

Beispiel:
    import cdp
    c, page = cdp.connect(9233)
    print(c.eval("document.title"))
"""
import base64
import json
import os
import socket
import struct
import urllib.request


class WS:
    def __init__(self, url, timeout=60):
        assert url.startswith("ws://")
        hostport, _, path = url[5:].partition("/")
        host, _, port = hostport.partition(":")
        self.sock = socket.create_connection((host, int(port or 80)), timeout=timeout)
        key = base64.b64encode(os.urandom(16)).decode()
        self.sock.sendall((
            "GET /%s HTTP/1.1\r\nHost: %s\r\nUpgrade: websocket\r\n"
            "Connection: Upgrade\r\nSec-WebSocket-Key: %s\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n" % (path, hostport, key)
        ).encode())
        resp = b""
        while b"\r\n\r\n" not in resp:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise RuntimeError("Handshake fehlgeschlagen")
            resp += chunk
        if b"101" not in resp.split(b"\r\n", 1)[0]:
            raise RuntimeError("Upgrade abgelehnt: " + resp.split(b"\r\n", 1)[0].decode(errors="replace"))
        self.buf = resp.split(b"\r\n\r\n", 1)[1]

    def _read(self, n):
        while len(self.buf) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise RuntimeError("Verbindung geschlossen")
            self.buf += chunk
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def recv(self):
        payload = b""
        while True:
            hdr = self._read(2)
            fin = hdr[0] & 0x80
            op = hdr[0] & 0x0F
            ln = hdr[1] & 0x7F
            if ln == 126:
                ln = struct.unpack(">H", self._read(2))[0]
            elif ln == 127:
                ln = struct.unpack(">Q", self._read(8))[0]
            if hdr[1] & 0x80:
                mask = self._read(4)
                data = bytes(b ^ mask[i % 4] for i, b in enumerate(self._read(ln)))
            else:
                data = self._read(ln)
            if op == 9:      # Ping
                continue
            if op == 8:      # Close
                raise RuntimeError("Verbindung geschlossen")
            payload += data
            if fin:
                return payload

    def send_text(self, text):
        data = text.encode()
        mask = os.urandom(4)
        n = len(data)
        hdr = b"\x81"
        if n < 126:
            hdr += bytes([0x80 | n])
        elif n < 65536:
            hdr += bytes([0x80 | 126]) + struct.pack(">H", n)
        else:
            hdr += bytes([0x80 | 127]) + struct.pack(">Q", n)
        self.sock.sendall(hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))


class CDP:
    def __init__(self, ws_url):
        self.ws = WS(ws_url)
        self.i = 0

    def call(self, method, params=None):
        self.i += 1
        iid = self.i
        self.ws.send_text(json.dumps({"id": iid, "method": method, "params": params or {}}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("id") == iid:
                return msg

    def eval(self, expr):
        r = self.call("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": True})
        res = r.get("result", {})
        if "exceptionDetails" in res:
            return {"error": json.dumps(res["exceptionDetails"])[:400]}
        return res.get("result", {}).get("value")

    def screenshot(self, path):
        r = self.call("Page.captureScreenshot", {"format": "png"})
        data = r.get("result", {}).get("data")
        if not data:
            raise RuntimeError("Screenshot fehlgeschlagen")
        open(path, "wb").write(base64.b64decode(data))
        return path


def pages(port):
    d = json.load(urllib.request.urlopen("http://127.0.0.1:%d/json/list" % port, timeout=5))
    return [x for x in d if x.get("type") == "page"]


def connect(port, prefer=None):
    p = pages(port)
    if not p:
        raise RuntimeError("kein Tab auf Port %d" % port)
    if prefer:
        hit = [x for x in p if prefer in x.get("url", "")]
        if hit:
            p = hit
    p.sort(key=lambda x: (0 if "diesiedleronline" in x.get("url", "") else 1, 0 if x.get("title") else 1))
    return CDP(p[0]["webSocketDebuggerUrl"]), p[0]

"""Static file server for the Subject Register frontend.

Serves ``web/`` on http://localhost:8000.

Stdlib only. The stdlib CLI (``python -m http.server``) uses an accept
backlog of 5, which drops connections when many browser workers fetch ES
modules at once. This server keeps the same SimpleHTTPRequestHandler but
raises the backlog so parallel test workers are reliable.
"""

from __future__ import annotations

import functools
import http.server
import socket
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):  # noqa: A002 - stdlib signature
        pass


class Server(http.server.ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True
    request_queue_size = 128


class ServerV6(Server):
    address_family = socket.AF_INET6

    def server_bind(self):
        try:
            self.socket.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 0)
        except OSError:
            pass
        super().server_bind()


def make_server(port: int) -> http.server.HTTPServer:
    handler = functools.partial(Handler, directory=str(WEB))
    try:
        return ServerV6(("::", port), handler)
    except OSError:
        return Server(("", port), handler)


def main() -> int:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    with make_server(port) as httpd:
        print(f"Serving {WEB} on http://localhost:{port}", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

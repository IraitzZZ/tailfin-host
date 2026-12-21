from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import re


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def send_response(self, code, message=None):
        self.response_code = code
        super().send_response(code, message)

    def end_headers(self):
        if self.response_code not in (200, 304):
            super().end_headers()
            return
        path = self.path.split("?", 1)[0]
        if self.command in ("GET", "HEAD") and path in ("/", "/index.html"):
            self.send_header("Cache-Control", "no-cache")
        elif self.command in ("GET", "HEAD") and re.fullmatch(
            r"/assets/[^/]+-[A-Za-z0-9_-]{8}\.(?:js|css|wasm)", path
        ):
            self.send_header("Cache-Control", "public, max-age=31536000, immutable")
        super().end_headers()


site_dir = Path(os.environ.get("TAILFIN_SITE_DIR", "dist")).resolve()
ThreadingHTTPServer(
    ("127.0.0.1", 8080),
    partial(Handler, directory=str(site_dir)),
).serve_forever()

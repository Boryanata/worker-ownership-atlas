"""Serve the built site locally without browser caching during edits."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class NoCacheHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, max-age=0")
        super().end_headers()


site = Path(__file__).resolve().parents[1] / "site"
handler = partial(NoCacheHandler, directory=str(site))

if __name__ == "__main__":
    print("Serving", site, "at http://127.0.0.1:8000/", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8000), handler).serve_forever()

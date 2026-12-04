#!/usr/bin/env python3
"""Preview the website locally, the way GitHub Pages serves it.

    python3 _scripts/serve.py [port]     (or: make serve)

Like GitHub Pages: /padi-open-water-course serves padi-open-water-course.html,
unknown pages get 404.html, and the _ folders (tools, notes) are hidden.
"""
import functools
import http.server
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIVATE = {"README.md", "Makefile", "LICENSE"}  # kept off the site by _config.yml


class Handler(http.server.SimpleHTTPRequestHandler):
    def send_head(self):
        path = self.path.split("?", 1)[0].split("#", 1)[0]
        first = path.lstrip("/").split("/", 1)[0]
        if first.startswith(("_", ".")) or first in PRIVATE:
            return self.not_found()
        local = self.translate_path(path)
        if not os.path.exists(local) and os.path.exists(local + ".html"):
            self.path = path + ".html"
        elif not os.path.exists(local):
            return self.not_found()
        return super().send_head()

    def not_found(self):
        with open(os.path.join(ROOT, "404.html"), "rb") as f:
            body = f.read()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)
        return None


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    handler = functools.partial(Handler, directory=ROOT)
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as httpd:
        print(f"Previewing at http://localhost:{port}  (Ctrl+C to stop)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()

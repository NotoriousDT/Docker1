import os
from http.server import BaseHTTPRequestHandler, HTTPServer

APP_NAME = os.getenv("APP_NAME", "default-app")
LOG_PATH = "/app/logs/access.log"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(f"GET {self.path}\n")

        body = f"Hello from container! App: {APP_NAME}\n".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("Server started on port 8080", flush=True)
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()

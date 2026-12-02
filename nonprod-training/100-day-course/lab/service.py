from http.server import BaseHTTPRequestHandler, HTTPServer

def status(ready):
    return 200 if ready else 503

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        found = self.path in ("/health", "/ready")
        self.send_response(status(True) if found else 404)
        self.end_headers()
        self.wfile.write(b"ready\n" if found else b"missing\n")

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()

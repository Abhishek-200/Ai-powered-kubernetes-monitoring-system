from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                "service": "auth-service",
                "status": "healthy"
            }).encode())

        elif self.path == '/login':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                "token": "abc123",
                "user": "abhishek"
            }).encode())

    def log_message(self, format, *args):
        pass

print("Auth Service running on port 8001")
HTTPServer(('0.0.0.0', 8001), Handler).serve_forever()

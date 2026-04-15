from http.server import HTTPServer, BaseHTTPRequestHandler
import json

ORDERS = [
    {"id": 1, "product": "Laptop", "user": "abhishek", "status": "delivered"},
    {"id": 2, "product": "Phone", "user": "rahul", "status": "pending"}
]

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                "service": "order-service",
                "status": "healthy"
            }).encode())

        elif self.path == '/orders':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                "orders": ORDERS
            }).encode())

    def log_message(self, format, *args):
        pass

print("Order Service running on port 8003")
HTTPServer(('0.0.0.0', 8003), Handler).serve_forever()

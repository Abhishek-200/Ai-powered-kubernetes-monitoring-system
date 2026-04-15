from http.server import HTTPServer, BaseHTTPRequestHandler
import json

PRODUCTS = [
    {"id": 1, "name": "Laptop", "price": 999},
    {"id": 2, "name": "Phone", "price": 499},
    {"id": 3, "name": "Tablet", "price": 299}
]

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                "service": "product-service",
                "status": "healthy"
            }).encode())

        elif self.path == '/products':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({
                "products": PRODUCTS
            }).encode())

    def log_message(self, format, *args):
        pass

print("Product Service running on port 8002")
HTTPServer(('0.0.0.0', 8002), Handler).serve_forever()

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import requests

SERVICES = {
    "auth": "http://localhost:30001/health",
    "product": "http://localhost:30002/products",
    "order": "http://localhost:30003/orders"
}

def check_services():
    results = {}
    for name, url in SERVICES.items():
        try:
            res = requests.get(url, timeout=2)
            results[name] = " OK" if res.status_code == 200 else " ERROR"
        except:
            results[name] = " DOWN"
    return results

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            data = check_services()

            html = f"""
            <html>
            <head>
                <title>AI Monitor Dashboard</title>
                <meta http-equiv="refresh" content="5">
            </head>
            <body>
                <h1>  AI Microservices Monitor</h1>
                <table border="1" cellpadding="10">
                    <tr><th>Service</th><th>Status</th></tr>
                    <tr><td>Auth</td><td>{data['auth']}</td></tr>
                    <tr><td>Product</td><td>{data['product']}</td></tr>
                    <tr><td>Order</td><td>{data['order']}</td></tr>
                </table>
            </body>
            </html>
            """

            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(html.encode())

print("Dashboard running on port 5000")
HTTPServer(('0.0.0.0', 5000), Handler).serve_forever()

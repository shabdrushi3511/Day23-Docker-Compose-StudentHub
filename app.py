from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class StudentHubHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        response = {
            "application": "StudentHub",
            "day": 23,
            "backend": "Python",
            "status": "Running successfully",
            "message": "Hello from Docker Compose Backend!"
        }

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(json.dumps(response).encode())

server = HTTPServer(("0.0.0.0", 5000), StudentHubHandler)

print("StudentHub Backend running on port 5000")

server.serve_forever()

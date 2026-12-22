
import json  # Import tools for JSON serialization.
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer  # Import multithreaded HTTP server classes.
from urllib.parse import urlparse, parse_qs  # Import URL and query parsing tools.

REVIEWS = [  # Define synthetic customer review records.
    {"id": 101, "rating": 5, "text": "Great product!", "created_at": "2026-12-01T10:00:00Z"},  # Positive review.
    {"id": 102, "rating": 2, "text": "Delivery was slow.", "created_at": "2026-12-02T11:00:00Z"},  # Negative review.
    {"id": 103, "rating": 3, "text": "It works as expected.", "created_at": "2026-12-03T12:00:00Z"},  # Neutral review.
]  # Finish the synthetic dataset.


class ReviewHandler(BaseHTTPRequestHandler):  # Define how the server handles requests.

    def send_json(self, status, payload):  # Define a reusable JSON response method.
        body = json.dumps(payload).encode("utf-8")  # Convert Python data into JSON bytes.
        self.send_response(status)  # Send the HTTP status code.
        self.send_header("Content-Type", "application/json")  # Declare the response format.
        if status == 401:  # Check whether authentication failed.
            self.send_header("WWW-Authenticate", 'Bearer realm="local-demo"')  # Declare the authentication challenge.
        self.end_headers()  # Finish sending response headers.
        self.wfile.write(body)  # Send the JSON response body.

    def do_GET(self):  # Handle incoming GET requests.
        parsed_url = urlparse(self.path)  # Separate the URL path and query string.

        if parsed_url.path not in ("/reviews", "/private/reviews"):  # Check whether the endpoint exists.
            self.send_json(404, {"error": "Endpoint not found"})  # Return a not-found response.
            return  # Stop processing this request.

        if parsed_url.path == "/private/reviews":  # Check whether authentication is required.
            if self.headers.get("Authorization") != "Bearer demo-token":  # Validate the synthetic token.
                self.send_json(401, {"error": "Unauthorized"})  # Reject unauthorized requests.
                return  # Stop processing this request.

        params = parse_qs(parsed_url.query)  # Convert query parameters into a dictionary.

        try:  # Begin validating the requested limit.
            limit = int(params.get("limit", ["3"])[0])  # Read the limit or use three as the default.
            if not 1 <= limit <= 3:  # Restrict the demo limit to one through three.
                raise ValueError("Invalid limit")  # Signal an invalid parameter.
        except ValueError:  # Handle invalid limit values.
            self.send_json(400, {"error": "Limit must be between 1 and 3"})  # Return a bad-request response.
            return  # Stop processing this request.

        selected_reviews = REVIEWS[:limit]  # Select the requested number of reviews.
        payload = {"count": len(selected_reviews), "results": selected_reviews}  # Build the response dictionary.
        self.send_json(200, payload)  # Return the selected reviews successfully.

server = ThreadingHTTPServer(("127.0.0.1", 8765), ReviewHandler)  # Create a multithreaded local HTTP server.
print("Mock API running at http://127.0.0.1:8765")  # Display the server address.
server.serve_forever()  # Keep listening for incoming requests.

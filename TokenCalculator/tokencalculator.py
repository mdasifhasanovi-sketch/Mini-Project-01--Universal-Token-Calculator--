import argparse
import json
import math
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


MAX_REQUEST_BYTES = 1_000_000


def estimate_tokens(text):
    """Roughly estimate tokens using about 4 characters per token."""
    return math.ceil(len(text) / 4)


class TokenCalculatorHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404, "Page not found.")
            return

        page_path = Path(__file__).with_name("index.html")
        try:
            page = page_path.read_bytes()
        except OSError:
            self.send_error(500, "Could not read the frontend page.")
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)

    def do_POST(self):
        if self.path != "/api/count":
            self.send_error(404, "Endpoint not found.")
            return

        try:
            content_length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_json(400, {"error": "Invalid Content-Length header."})
            return

        if content_length > MAX_REQUEST_BYTES:
            self.send_json(413, {"error": "Text is too large to estimate."})
            return

        try:
            data = json.loads(self.rfile.read(content_length))
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "Request body must be valid JSON."})
            return

        if not isinstance(data, dict) or not isinstance(data.get("text"), str):
            self.send_json(400, {"error": "Request must include text as a string."})
            return

        text = data["text"]
        self.send_json(
            200,
            {
                "characters": len(text),
                "words": len(text.split()),
                "tokens": estimate_tokens(text),
            },
        )

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run_cli():
    text = input("Enter text to estimate its token count: ")
    print(f"\nCharacters: {len(text)}")
    print(f"Universal rough estimate: {estimate_tokens(text)} tokens")
    print("(Approximate only; exact counts vary by model and tokenizer.)")


def run_server():
    server = ThreadingHTTPServer(("127.0.0.1", 8000), TokenCalculatorHandler)
    print("Open http://127.0.0.1:8000 in your browser.")
    print("Press Ctrl+C to stop the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


def main():
    parser = argparse.ArgumentParser(description="Estimate LLM token counts.")
    parser.add_argument(
        "--cli",
        action="store_true",
        help="use the original command-line calculator instead of the web page",
    )
    args = parser.parse_args()

    if args.cli:
        run_cli()
    else:
        run_server()


if __name__ == "__main__":
    main()

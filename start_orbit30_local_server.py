from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import webbrowser
import threading

PORT = 8080
ROOT = Path(__file__).resolve().parent

class Handler(SimpleHTTPRequestHandler):
    extensions_map = SimpleHTTPRequestHandler.extensions_map.copy()
    extensions_map.update({
        ".webmanifest": "application/manifest+json",
        ".js": "text/javascript",
    })

def open_browser():
    webbrowser.open(f"http://localhost:{PORT}/index.html")

if __name__ == "__main__":
    print(f"CosmoPlan is running at http://localhost:{PORT}/index.html")
    print("Keep this window open while using the app. Press Ctrl+C to stop.")
    threading.Timer(0.8, open_browser).start()
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nCosmoPlan server stopped.")

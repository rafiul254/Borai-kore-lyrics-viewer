import http.server
import threading
import webbrowser
import os
import time
PORT = 8765
STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=STATIC_DIR, **kwargs)

    def log_message(self, format, *args):
        pass

def start_server():
    with http.server.HTTPServer(("", PORT), Handler) as httpd:
        httpd.serve_forever()

if __name__ == "__main__":
    url = f"http://localhost:{PORT}/index.html"

    print()
    print("  ♪  বড়াই করে — Cinematic Lyrics Viewer")
    print("  ─────────────────────────────────────────")
    print(f"  → Server running at  {url}")
    print("  → Opening browser...")
    print("  → Press  Ctrl+C  to stop\n")

    t = threading.Thread(target=start_server, daemon=True)
    t.start()

    time.sleep(0.6)
    webbrowser.open(url)

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n  ✓  Server stopped. Bye! 🎵\n")

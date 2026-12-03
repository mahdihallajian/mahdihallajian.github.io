"""
Local Development Server with Live Rebuild.

Usage:
    python serve.py
    python serve.py --port 8080
    python serve.py --port 8080 --no-watch
"""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import threading
import time

from build import ROOT, build_site


class QuietHandler(SimpleHTTPRequestHandler):
    """Serve static files cleanly from the built dist/ directory."""

    def log_message(self, format, *args):
        # Keep console output clean during local development
        print(f"[server] {self.address_string()} - {format % args}")


def snapshot_mtimes() -> dict[Path, float]:
    """Record modification times of all source and public files."""
    mtimes: dict[Path, float] = {}
    for folder in (ROOT / "src", ROOT / "public"):
        if not folder.exists():
            continue
        for path in folder.rglob("*"):
            if path.is_file() and "__pycache__" not in path.parts:
                mtimes[path] = path.stat().st_mtime
    build_file = ROOT / "build.py"
    if build_file.exists():
        mtimes[build_file] = build_file.stat().st_mtime
    return mtimes


def watch_and_rebuild(out_dir: Path, stop_event: threading.Event) -> None:
    """Poll source files every 0.7s and rebuild automatically on changes."""
    last = snapshot_mtimes()
    while not stop_event.is_set():
        time.sleep(0.7)
        current = snapshot_mtimes()
        if current != last:
            last = current
            try:
                pages = build_site(out_dir=out_dir, reload_modules=True)
                print(f"[watch] Rebuilt {len(pages)} pages.")
            except Exception as exc:
                print(f"[watch] Rebuild failed: {exc}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Preview the academic website locally.")
    parser.add_argument("--port", type=int, default=8000, help="Port to listen on (default: 8000)")
    parser.add_argument("--no-watch", action="store_true", help="Disable auto-rebuild watcher")
    args = parser.parse_args()

    out_dir = ROOT / "dist"
    pages = build_site(out_dir=out_dir)
    print(f"Initial build complete ({len(pages)} HTML pages).")

    stop_event = threading.Event()
    if not args.no_watch:
        watcher = threading.Thread(
            target=watch_and_rebuild,
            args=(out_dir, stop_event),
            daemon=True,
        )
        watcher.start()

    handler = partial(QuietHandler, directory=str(out_dir))
    server = ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    print(f"Serving at http://127.0.0.1:{args.port}/ (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping local server.")
    finally:
        stop_event.set()
        server.server_close()


if __name__ == "__main__":
    main()

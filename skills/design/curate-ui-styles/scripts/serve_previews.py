# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Serve an interview on loopback with 3 to 5 choices per question."""

import argparse
import json
import pathlib
import re
import tempfile
import threading
import time
from http import server as http_server
from typing import NamedTuple

HOST = "127.0.0.1"
PREVIEW_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\.html")
CHOICES_BY_COUNT = {str(n): tuple("ABCDE"[:n]) for n in (3, 4, 5)}
WAIT_SECONDS = 180
ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
VIEWER_POLICY = (
    "default-src 'none'; script-src 'self'; style-src 'unsafe-inline'; "
    "connect-src 'self'; frame-src 'self'; frame-ancestors 'none'; "
    "form-action 'none'; base-uri 'none'"
)
PREVIEW_POLICY = (
    "sandbox; default-src 'none'; style-src 'unsafe-inline'; img-src data:; "
    "frame-ancestors 'self'; form-action 'none'; base-uri 'none'"
)


def _regular_file(path: pathlib.Path) -> bool:
    return not path.is_symlink() and path.is_file()


def _valid_preview(directory: pathlib.Path, name: str) -> bool:
    return (
        len(name) <= 128
        and bool(PREVIEW_NAME.fullmatch(name))
        and _regular_file(directory / name)
    )


def _read_state(path: pathlib.Path) -> str:
    if not _regular_file(path):
        return ""
    try:
        with path.open(encoding="ascii") as stream:
            return stream.read(256)
    except (OSError, UnicodeError):
        return ""


def _write_state(path: pathlib.Path, value: str) -> None:
    """Replace one state file without letting readers see a partial write."""
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="ascii", dir=path.parent, delete=False
    ) as stream:
        temporary = pathlib.Path(stream.name)
        try:
            stream.write(value)
            stream.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


class Preview(NamedTuple):
    mode: str
    name: str
    choices: tuple[str, ...]


def _current(directory: pathlib.Path) -> Preview | None:
    mode, _, rest = _read_state(directory / ".current-preview").partition(" ")
    name, _, count = rest.partition(" ")
    if not _valid_preview(directory, name):
        return None
    if mode == "review":
        return Preview(mode, name, ())
    # Older question files stored only the mode and filename.
    if mode == "question" and (choices := CHOICES_BY_COUNT.get(count or "3")):
        return Preview(mode, name, choices)
    return None


def _active_question(directory: pathlib.Path, name: str) -> Preview | None:
    current = _current(directory)
    if current and current.mode == "question" and current.name == name:
        return current
    return None


def _answer_path(directory: pathlib.Path, name: str) -> pathlib.Path:
    return directory / f".{name}.answer"


def _wait_for_answer(directory: pathlib.Path, question: Preview) -> bool:
    """Print the answer for exactly this question, or return false on timeout."""
    deadline = time.monotonic() + WAIT_SECONDS
    while True:
        answer = _read_state(_answer_path(directory, question.name))
        if answer in question.choices:
            print(answer)
            return True
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return False
        time.sleep(min(0.25, remaining))


def serve(directory: pathlib.Path) -> None:
    """Start the viewer and expose only its assets, previews, and answer API."""
    viewer = (ASSETS / "interview-viewer.html").read_bytes()
    javascript = (ASSETS / "interview-viewer.js").read_bytes()
    answer_lock = threading.Lock()

    class PreviewHandler(http_server.BaseHTTPRequestHandler):
        """Handle a single local preview or answer request."""

        timeout = 5

        def log_request(self, code="-", size="-") -> None:
            if self.path != "/state" or code != 200:
                super().log_request(code, size)

        def do_GET(self) -> None:
            self._get()

        def do_HEAD(self) -> None:
            self._get()

        def do_POST(self) -> None:
            if not self._check_host():
                return
            if self.path != "/answer":
                self.send_error(404)
                return
            if self.headers.get_all("Origin") != [f"http://{authority}"]:
                self.send_error(403)
                return
            if self.headers.get_content_type() != "application/json":
                self.send_error(415)
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= 256:
                    raise ValueError("invalid answer length")
                payload = json.loads(self.rfile.read(length))
                name = payload["preview"]
                choice = payload["choice"]
                if not isinstance(name, str) or not isinstance(choice, str):
                    raise TypeError("invalid answer")
            except (ValueError, TypeError, KeyError):
                self.send_error(400)
                return
            with answer_lock:
                current = _active_question(directory, name)
                if not current:
                    self.send_error(409, "This question is no longer active")
                    return
                if choice not in current.choices:
                    self.send_error(400, "Choose one of the displayed options")
                    return
                path = _answer_path(directory, name)
                if path.exists() or path.is_symlink():
                    self.send_error(409, "This question already has an answer")
                    return
                try:
                    _write_state(path, choice)
                except OSError:
                    self.send_error(500, "Could not save the answer")
                    return
            self._send(204, b"", "text/plain")

        def _check_host(self) -> bool:
            if self.headers.get_all("Host") == [authority]:
                return True
            self.send_error(400)
            return False

        def _get(self) -> None:
            if not self._check_host():
                return
            route = self.path.partition("?")[0]
            if route == "/":
                self._send(200, viewer, "text/html", VIEWER_POLICY, "DENY")
            elif route == "/viewer.js":
                self._send(200, javascript, "text/javascript")
            elif route == "/state":
                current = _current(directory)
                state = None
                if current:
                    answer = (
                        _read_state(_answer_path(directory, current.name))
                        if current.choices
                        else None
                    )
                    state = {
                        "mode": current.mode,
                        "preview": current.name,
                        "choices": current.choices,
                        "answer": answer if answer in current.choices else None,
                    }
                self._send(200, json.dumps(state).encode("ascii"), "application/json")
            elif route.startswith("/") and _valid_preview(directory, route[1:]):
                try:
                    content = (directory / route[1:]).read_bytes()
                except OSError:
                    self.send_error(404)
                    return
                self._send(200, content, "text/html", PREVIEW_POLICY, "SAMEORIGIN")
            else:
                self.send_error(404)

        def _send(
            self, code: int, content: bytes, media_type: str, policy="", framing=""
        ) -> None:
            self.send_response(code)
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            if code != 204:
                self.send_header("Content-Type", f"{media_type}; charset=utf-8")
                self.send_header("Content-Length", str(len(content)))
            if policy:
                self.send_header("Content-Security-Policy", policy)
                self.send_header("X-Frame-Options", framing)
            self.end_headers()
            if self.command != "HEAD" and content:
                self.wfile.write(content)

    with http_server.ThreadingHTTPServer((HOST, 0), PreviewHandler) as server:
        authority = f"{HOST}:{server.server_port}"
        print(f"http://{authority}", flush=True)
        server.serve_forever()


def main() -> int:
    """Serve, show a preview, or wait for one answer from the browser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "preview_dir", type=pathlib.Path, help="one interview's previews/"
    )
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument(
        "--show-question", metavar="HTML", help="show a question preview"
    )
    actions.add_argument(
        "--show-review", metavar="HTML", help="show a read-only review"
    )
    actions.add_argument(
        "--wait-for-answer",
        metavar="HTML",
        help="print the selected letter, or exit 3 after 180 seconds",
    )
    parser.add_argument(
        "--choices",
        choices=CHOICES_BY_COUNT,
        help="number of options for --show-question (default: 3 for new questions)",
    )
    parser.epilog = (
        "Without an option, open the printed URL. Press Ctrl+C to stop. "
        "Example: %(prog)s previews --show-question 01-main-style.html --choices 5"
    )
    args = parser.parse_args()
    if args.choices is not None and args.show_question is None:
        parser.error("--choices requires --show-question")
    try:
        directory = args.preview_dir.resolve(strict=True)
    except (OSError, RuntimeError):
        parser.error(f"cannot resolve preview directory: {args.preview_dir}")
    if not directory.is_dir():
        parser.error("preview directory must be a directory")
    try:
        if args.wait_for_answer is not None:
            name = args.wait_for_answer
            current = _active_question(directory, name)
            if not current:
                parser.error("show this question before waiting for its answer")
            return 0 if _wait_for_answer(directory, current) else 3
        for mode, name in (
            ("question", args.show_question),
            ("review", args.show_review),
        ):
            if name is not None:
                if not _valid_preview(directory, name):
                    parser.error(
                        "provide the filename of an existing preview HTML, not a path"
                    )
                state = f"{mode} {name}"
                if mode == "question":
                    current = _active_question(directory, name)
                    if current:
                        if args.choices and len(current.choices) != int(args.choices):
                            parser.error("use a new filename when changing the options")
                        return 0
                    state += f" {args.choices or '3'}"
                _write_state(directory / ".current-preview", state)
                return 0
        serve(directory)
    except KeyboardInterrupt:
        return 130
    except OSError as error:
        parser.exit(1, f"Preview command failed: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

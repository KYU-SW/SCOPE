"""Start the real server on a spare port and fetch its pages."""
import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request

import pytest

from conftest import APP

pytest.importorskip("torch")


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture(scope="module")
def server():
    port = free_port()
    env = dict(os.environ, SCOPE_PORT=str(port), PYTHONUTF8="1")
    proc = subprocess.Popen([sys.executable, str(APP / "work/serve_philadelphia_screening.py")], env=env,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    base = f"http://127.0.0.1:{port}"
    for _ in range(120):
        try:
            urllib.request.urlopen(base + "/", timeout=2)
            break
        except (urllib.error.URLError, ConnectionError):
            if proc.poll() is not None:
                pytest.fail(proc.stdout.read().decode(errors="replace"))
            time.sleep(1)
    yield base
    proc.terminate()
    proc.wait(timeout=30)


def get(url):
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return r.status, r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", errors="replace")


def test_main_page(server):
    status, page = get(server + "/")
    assert status == 200 and "SCOPE" in page and "@@" not in page  # all template slots filled


def test_annotation_page(server):
    assert get(server + "/annotate")[0] == 200


def test_example_page_handles_missing_photos(server):
    assert get(server + "/example")[0] in (200, 404)


def test_unknown_page_404(server):
    assert get(server + "/nope")[0] == 404

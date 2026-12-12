"""Shared test setup: app code on the import path, a synthetic photo (no real photos are distributed)."""
import base64
import io
import json
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
APP = REPO / "app"
sys.path.insert(0, str(APP / "work"))
sys.path.insert(0, str(APP / "tools"))

# Two long chr9-like and two short chr22-like shapes on a white page, in the boxes below.
BOXES = {"9": [[40, 30, 100, 250], [120, 30, 180, 250]], "22": [[300, 120, 350, 210], [380, 120, 430, 210]]}


def synthetic_photo():
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (480, 280), "white")
    d = ImageDraw.Draw(img)
    for number, boxes in BOXES.items():
        for x0, y0, x1, y1 in boxes:
            d.rounded_rectangle((x0 + 12, y0 + 10, x1 - 12, y1 - 10), radius=14, fill=(150, 150, 150))
            step = 22 if number == "9" else 18
            for y in range(y0 + 22, y1 - 14, step):
                d.rectangle((x0 + 14, y, x1 - 14, y + 6), fill=(60, 60, 60))
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return buf.getvalue()


@pytest.fixture(scope="session")
def photo_b64():
    return base64.b64encode(synthetic_photo()).decode()


@pytest.fixture(scope="session")
def api():
    import scope_site_api
    return scope_site_api


def call(api, path, body, origin="http://127.0.0.1:8765", host="127.0.0.1:8765", ctype="application/json"):
    data = json.dumps(body).encode()
    headers = {"Host": host, "Origin": origin, "Content-Type": ctype, "Content-Length": str(len(data))}
    status, out = api.handle(path, headers, lambda n: data[:n])
    return status, json.loads(out)

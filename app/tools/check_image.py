"""Run one photo through the same steps as the site, without a browser.

    python app/tools/check_image.py photo.jpg                 # layout guessed automatically
    python app/tools/check_image.py photo.jpg --layout metaphase

Steps: find chr9/chr22 (automatic positions, not confirmed by a person) -> v6 rule -> print the verdict.
Research and education only: not a diagnosis, and the score is not a probability.
"""
import argparse
import base64
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "work"))
import scope_site_api as api  # noqa: E402

HEADERS = {"Host": "127.0.0.1:8765", "Origin": "http://127.0.0.1:8765", "Content-Type": "application/json"}
LABEL = {"suspected": "t(9;22) suspected - expert review needed", "not_exceeded": "t(9;22) threshold not exceeded",
         "held": "held (not enough to decide)"}


def call(path, payload):
    data = json.dumps(payload).encode()
    status, out = api.handle(path, dict(HEADERS, **{"Content-Length": str(len(data))}), lambda n: data[:n])
    body = json.loads(out)
    if status != 200:
        sys.exit(f"{path} failed ({status}): {body.get('error', body)}")
    return body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--layout", default="auto", choices=["auto", "karyogram", "metaphase"])
    args = ap.parse_args()
    base = dict(image_base64=base64.b64encode(Path(args.image).read_bytes()).decode(), request_id="cli", input_id="cli")
    found = call("/scope/detect", dict(base, layout=args.layout))
    print(f"photo type: {found['photo_type']}, boxes: "
          f"chr9 x{len(found['boxes'].get('9', []))}, chr22 x{len(found['boxes'].get('22', []))}")
    result = call("/scope/score", dict(base, boxes=found["boxes"], photo_type=found["photo_type"]))
    v6 = result.get("ph_v6", {})
    print(f"v6: {LABEL.get(v6.get('status'), v6.get('status'))}"
          + (f"  (score {v6['score']:.2f}, threshold {v6['threshold']})" if "score" in v6 else "")
          + ("  [metaphase route: exploratory]" if v6.get("route") == "metaphase" else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())

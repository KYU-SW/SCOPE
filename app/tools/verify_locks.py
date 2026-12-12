"""Check that the locked judgement models, decision files and evaluation code are byte-identical to the lock records.

    python app/tools/verify_locks.py

Standard library only (runs in CI without PyTorch). Exit code 1 if any file is missing or changed.
The v6 rule was locked on 2026-11-28 before scoring the held-out sets; a changed file means results are no longer
comparable to the reported ones.
"""
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]

CHECKS = {
    "app/outputs/ph_model_v6/v6_lock.json": {
        "model": "app/outputs/ph_model_v6/20261128_135740/best.pt",
        "decision": "app/outputs/ph_model_v6/20261128_135740/frozen_decision.json",
        "mask_code": "app/work/ph_holdout_masks.py",
        "eval_code": "app/work/ph_eval_v1.py",
    },
    "app/work/locks/fresh3_lock.json": {
        "v6_model": "app/outputs/ph_model_v6/20261128_135740/best.pt",
        "v6_decision": "app/outputs/ph_model_v6/20261128_135740/frozen_decision.json",
        "v3_model": "app/outputs/ph_model_v3/20261127_213000/best.pt",
        "v3_decision": "app/outputs/ph_model_v3/20261127_213000/frozen_decision.json",
        "mask_code": "app/work/ph_holdout_masks.py",
        "box_code": "research/judgement_v6/ph_fresh2_boxes.py",
        "eval_code": "research/judgement_v6/ph_fresh3_eval.py",
    },
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main():
    failed = 0
    for lock, fields in CHECKS.items():
        record = json.loads((REPO / lock).read_text(encoding="utf8"))
        for key, rel in fields.items():
            path = REPO / rel
            if not path.exists():
                print(f"MISSING  {rel}  ({lock}:{key})")
                failed += 1
            elif sha256(path) != record[key]:
                print(f"CHANGED  {rel}  ({lock}:{key})")
                failed += 1
            else:
                print(f"ok       {rel}")
    print("all lock checks passed" if not failed else f"{failed} lock check(s) failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

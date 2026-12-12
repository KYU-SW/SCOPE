"""Checks that need no PyTorch: locks, record paths, required files."""
import json
import re

from conftest import APP


def test_locked_files_unchanged():
    import verify_locks
    assert verify_locks.main() == 0


def test_records_use_relative_paths():
    """Record files must not point at a particular PC (C:\\..., /home/...)."""
    bad = []
    for path in (APP / "outputs").rglob("*.json"):
        for value in re.findall(r'"((?:[A-Za-z]:[\\/]|/(?:home|Users)/)[^"]*)"', path.read_text(encoding="utf-8")):
            bad.append(f"{path.relative_to(APP)}: {value[:60]}")
    assert not bad, "\n".join(bad)


def test_required_model_files_present():
    import importlib.util
    spec = importlib.util.spec_from_file_location("setup_scope", APP / "setup_scope.py")
    setup = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(setup)
    missing = [r for r in setup.REQUIRED if not (APP / r).exists()]
    assert not missing


def test_size_model_cache_matches_key():
    data = json.loads((APP / "outputs/ph_size_model_v2.json").read_text(encoding="utf-8"))
    assert data["source"] == "ph_eval_v1.fit_size_model" and len(data["coef"][0]) == 2

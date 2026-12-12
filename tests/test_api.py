"""Site API end to end on CPU: request checks, detection, v6 judgement, 3D-free result contract.

Runs the real models (v6, v3, segmentation, detector) on a synthetic photo, so it catches missing packages,
missing model files and broken imports. The synthetic photo is not a chromosome image: the verdict itself is not
meaningful, only that it is produced, well formed and reproducible.
"""
import math

import pytest

from conftest import BOXES, call

pytest.importorskip("torch")

VERDICTS = {"suspected", "not_exceeded", "held"}
# v6 score for the synthetic photo with BOXES (karyogram route), recorded 2026-12-13 on CPU.
# A change larger than the tolerance means the scoring path changed.
EXPECTED_V6 = -11.871
TOL = 0.05


def body(photo_b64, **extra):
    return dict(image_base64=photo_b64, request_id="t", input_id="t", **extra)


def test_foreign_origin_refused(api, photo_b64):
    assert call(api, "/scope/detect", body(photo_b64, layout="auto"), origin="http://evil.test")[0] == 403


def test_non_json_refused(api, photo_b64):
    assert call(api, "/scope/detect", body(photo_b64, layout="auto"), ctype="text/plain")[0] == 400


def test_bad_layout_refused(api, photo_b64):
    assert call(api, "/scope/detect", body(photo_b64, layout="x"))[0] == 400


def test_bad_image_refused(api):
    assert call(api, "/scope/detect", dict(image_base64="AAAA", request_id="t", input_id="t", layout="auto"))[0] == 400


def test_overlapping_boxes_refused(api, photo_b64):
    boxes = {"9": [BOXES["9"][0]] * 2, "22": BOXES["22"]}
    assert call(api, "/scope/score", body(photo_b64, boxes=boxes, photo_type="karyogram"))[0] == 400


@pytest.mark.parametrize("layout", ["auto", "karyogram", "metaphase"])
def test_detect_answers_without_score(api, photo_b64, layout):
    status, out = call(api, "/scope/detect", body(photo_b64, layout=layout))
    assert status == 200 and "boxes" in out and "ph_v6" not in out and out["request_id"] == "t"


@pytest.fixture(scope="module")
def karyogram_result(api, photo_b64):
    status, out = call(api, "/scope/score", body(photo_b64, boxes=BOXES, photo_type="karyogram"))
    assert status == 200, out
    return out


def test_v6_verdict_well_formed(karyogram_result):
    v6 = karyogram_result["ph_v6"]
    assert karyogram_result["ph_active"] == "ph_v6" and v6["model_id"] == "ph_v6_ft_size"
    assert v6["status"] in VERDICTS
    if v6["status"] != "held":
        assert math.isfinite(v6["score"]) and abs(v6["score"] - v6["threshold"] - v6["margin"]) < 1e-9
        assert v6["threshold"] == pytest.approx(-2.901)
        assert v6["validation"]["n"] == 22


def test_v6_score_reproducible(api, photo_b64, karyogram_result):
    again = call(api, "/scope/score", body(photo_b64, boxes=BOXES, photo_type="karyogram"))[1]["ph_v6"]
    first = karyogram_result["ph_v6"]
    assert again["status"] == first["status"]
    if "score" in first:
        assert again["score"] == pytest.approx(first["score"], abs=1e-6)
        if EXPECTED_V6 is not None:
            assert first["score"] == pytest.approx(EXPECTED_V6, abs=TOL)


def test_v3_shown_for_comparison(karyogram_result):
    assert karyogram_result["ph_v3"]["status"] in VERDICTS


def test_ef_held_without_base_classifier(karyogram_result):
    """The 1.2 GB E/F base classifier is not distributed; E/F must then be held, not crash."""
    import scope_paths
    if scope_paths.encoder_path().exists():
        pytest.skip("base classifier installed on this machine")
    assert karyogram_result["overall"]["reason"] == "encoder_not_installed"


def test_metaphase_route_is_exploratory(api, photo_b64):
    status, out = call(api, "/scope/score", body(photo_b64, boxes=BOXES, photo_type="metaphase"))
    assert status == 200 and out["ph_v6"].get("route") == "metaphase"
    assert out["ph_v3"]["status"] == "held"

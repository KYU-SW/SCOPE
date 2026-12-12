"""SCOPE 설치 점검. 저장소를 받고 패키지를 설치한 뒤 실행한다.

    python app/setup_scope.py

1. 사이트에 필요한 모델 파일이 모두 있는지 확인한다.
2. 그래픽카드(CUDA)와 E/F 보조 지표용 기반 모델 설치 여부를 알려 준다.
기록 파일(JSON)의 경로는 app/ 기준 상대 경로라서 폴더를 옮겨도 고칠 것이 없다.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REQUIRED = [
    "outputs/ph_model_v6/20261128_135740/best.pt",
    "outputs/ph_model_v6/20261128_135740/frozen_decision.json",
    "outputs/ph_model_v6/v6_lock.json",
    "outputs/ph_model_v3/20261127_213000/best.pt",
    "outputs/ph_size_model_v2.json",
    "outputs/box_mask_v1/20261121_202118_857812/best.pt",
    "outputs/karyo_label_ocr/model.pt",
    "outputs/paper_evidence_v23/fixed_model_plan.json",
    "work/tvg-detector-package/tvg_9_22_detector.pt",
    "work/serve_philadelphia_screening.py",
]


def check():
    missing = [r for r in REQUIRED if not (ROOT / r).exists()]
    if missing:
        print("필요한 파일이 없습니다:\n  " + "\n  ".join(missing))
        return False
    print(f"모델 파일: 필요한 {len(REQUIRED)}개 모두 있음")
    try:
        import torch
        print("그래픽카드:", "CUDA 사용" if torch.cuda.is_available() else "없음 → CPU로 실행(느림)")
    except ImportError:
        print("PyTorch가 설치되지 않았습니다. README의 설치 순서를 따르세요.")
        return False
    sys.path.insert(0, str(ROOT / "work"))
    from scope_paths import encoder_path
    if encoder_path().exists():
        print("E/F 보조 지표: 기반 모델 있음")
    else:
        print("E/F 보조 지표: 기반 모델 없음 → '설치 안 됨'으로 표시 (t(9;22) v6 판정과 3D는 정상 동작)")
    return True


if __name__ == "__main__":
    ok = check()
    import os
    server = os.path.relpath(ROOT / "work" / "serve_philadelphia_screening.py")
    print(f"준비 완료. 실행: python {server} → http://127.0.0.1:8765" if ok else "준비 안 됨")
    sys.exit(0 if ok else 1)

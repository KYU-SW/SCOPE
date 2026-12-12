# PHILASCOPE 앱 — 설치와 실행

> 연구·교육용 시제품입니다. 의료기기가 아니며 진단에 쓰면 안 됩니다. 점수는 확률이 아닙니다.

이 폴더(`app/`)만 있으면 사이트를 띄울 수 있습니다. 판정 모델 가중치와 실행에 필요한 기록이 함께 들어 있습니다.

## 요구 사항

| 항목 | 내용 |
|---|---|
| 운영체제 | Windows 10/11 (실행 스크립트 기준. 코드 자체는 Python이라 다른 OS에서도 대부분 동작) |
| Python | 3.12 |
| 그래픽카드 | 선택. NVIDIA(CUDA)가 있으면 빠르고, 없으면 CPU로 동작 |
| 디스크 | 저장소 약 140 MB + Python 패키지 약 1~3 GB |

## 설치

저장소 맨 위 폴더에서 실행합니다.

```powershell
python -m venv .venv
.venv\Scripts\activate
```

PyTorch는 그래픽카드에 맞는 것을 먼저 설치합니다.

```powershell
# NVIDIA 그래픽카드 (CUDA 12.8)
pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128
# 그래픽카드가 없으면
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

나머지 패키지를 설치하고 설치 상태를 점검합니다.

```powershell
pip install -r app/requirements.txt
python app/setup_scope.py
```

`setup_scope.py`는 필요한 모델 파일이 모두 있는지, 그래픽카드와 E/F 보조 지표용 기반 모델이 있는지 알려 줍니다. 기록 파일의 경로는 `app/` 기준 상대 경로라서 폴더를 옮겨도 다시 할 일이 없습니다.

## 실행

```powershell
python app/work/serve_philadelphia_screening.py
```

브라우저에서 http://127.0.0.1:8765 를 엽니다. 다른 포트를 쓰려면 `$env:SCOPE_PORT = "8800"`처럼 지정합니다. 설치 점검과 서버 실행을 한 번에 하려면 `app/run_scope.bat`을 더블클릭해도 됩니다.

- 서버를 켠 뒤 모델을 다 불러올 때까지 30초쯤 걸립니다.
- 사이트는 이 PC(127.0.0.1)에서만 열립니다. 올린 사진은 저장하지 않습니다.

브라우저 없이 사진 한 장만 확인할 수도 있습니다.

```powershell
python app/tools/check_image.py 내사진.jpg
```

## 점검 도구

| 명령 | 내용 |
|---|---|
| `python app/tools/verify_locks.py` | 판정 모델 v6·v3 가중치, 판정 기준, 평가 코드가 잠근 기록(SHA-256)과 같은지 확인. PyTorch 없이 실행 |
| `python app/tools/check_image.py <사진>` | 사이트와 같은 순서(위치 찾기 → v6 판정)로 사진 한 장 확인 |
| `python -m pytest` | 자동 시험: 잠금, 기록 경로, 사이트 API(실제 모델로 합성 사진 판정), 서버 화면. `pip install pytest` 필요 |

GitHub에 올릴 때마다 `.github/workflows/check.yml`이 문법 검사, 잠금 확인, CPU 종단 간 시험을 자동으로 돌립니다.

## 폴더 구조

```
app/
├── setup_scope.py        설치 점검
├── run_scope.bat         점검 + 서버 실행
├── requirements.txt
├── tools/                점검 도구
├── work/                 사이트가 실제로 쓰는 코드 (파일 설명: work/README.md, 연구 코드는 ../research/)
│   ├── serve_philadelphia_screening.py   서버 시작점
│   ├── scope_site_api.py                 요청 검사·분석 실행
│   ├── scope_ph_v6.py                    판정 규칙 v6
│   ├── locks/                            잠금 기록
│   └── tvg-detector-package/             중기세포 위치 찾기 AI (검출기 v5)
└── outputs/              모델 가중치와 실행에 필요한 기록
    ├── ph_model_v6/      판정 모델 v6 (현재 판정에 사용)
    ├── ph_model_v3/      판정 모델 v3 (비교용)
    ├── ph_size_model_v2.json   길이 비율 모델 계수
    ├── box_mask_v1/      윤곽 분할 모델
    └── karyo_label_ocr/  핵형도 번호 인식 모델
```

## 포함되지 않은 것

- **E/F 보조 지표용 기반 분류 모델(1.2 GB):** GitHub 파일 크기 제한(100 MB)을 넘어서 올리지 않았습니다.
  - 없으면 결과 화면의 "E/F 보조 지표"만 "보류"로 나옵니다.
  - t(9;22) v6 판정, 위치 찾기, 윤곽, 3D는 그대로 동작합니다.
  - 파일이 있으면 `app/external/chromosome_ai/tvg_stage2/models/number_652_dual_finetune_v1/best.pth`에 두거나, 환경변수 `SCOPE_CHROMOSOME_AI`로 폴더를 지정합니다.
- **사진·데이터셋·논문 그림:** 재배포하지 않습니다. 시험할 사진은 직접 준비하세요.

## 문제 해결

| 증상 | 해결 |
|---|---|
| `setup_scope.py`가 "필요한 파일이 없습니다" | 저장소를 zip이 아니라 `git clone`으로 받았는지, 받는 중 끊기지 않았는지 확인 |
| 잠금 검사 실패(`CHANGED`) | 파일이 바뀐 것. Windows에서 줄바꿈이 바뀌었으면 `git checkout -- app research`로 되돌림 |
| 8765 포트 사용 중 | 이미 켜 둔 서버를 끄거나 `SCOPE_PORT`로 다른 포트 지정 |
| 분석이 아주 느림 | 그래픽카드 없이 CPU로 도는 중. 정상 동작 |

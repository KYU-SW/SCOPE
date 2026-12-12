# app/work — 사이트 실행 코드

> 설치·실행 방법은 [app/README.md](../README.md)를 보세요.

이 폴더에는 **지금 돌아가는 사이트가 실제로 불러 쓰는 파일만** 있습니다(서버에서 시작해 import를 따라가 확인). 학습·평가·자료 수집 같은 연구 코드는 [`research/`](../../research/)에 있습니다.

> 연구·교육용 시제품입니다. 의료기기가 아니며, 결과는 질환이나 전좌의 확정 진단이 아닙니다. 점수는 확률이 아닙니다.

## 주요 파일

| 구분 | 파일 | 역할 |
| --- | --- | --- |
| 서버 | `serve_philadelphia_screening.py` | 로컬 서버(127.0.0.1, 기본 8765 · `SCOPE_PORT`로 변경), 화면 조립, 요청 분기 |
| 서버 | `scope_site_api.py` | 요청 출처·크기 검사, 상자 검사, 분석 실행 |
| 판정 | `scope_ph_v6.py` | t(9;22) 판정 규칙 v6 (이미지 모델 + 길이 비율 모델, 기준 −2.901) |
| 판정 | `scope_ph_v3.py` | 이전 판정 모델 v3 (비교용 표시) |
| 판정 | `ph_eval_v1.py`, `ph_holdout_masks.py` | v6 점수 계산·조각 만들기 (**잠금 파일, 수정 금지**) |
| 판정 | `scope_size_cache.py` | 길이 비율 모델 계수 불러오기 |
| 분석 | `scope_ef_screening.py` | 사진 종류별 위치 찾기, 쌍 상자 나누기, 윤곽 분리, E/F 보조 지표 |
| 분석 | `karyogram_detect_v1.py`, `karyo_label_ocr.py` | 핵형도 배열 읽기, 인쇄 번호 인식 |
| 분석 | `detect_tvg_9_22.py`, `tvg-detector-package/` | 중기세포 9번·22번 위치 찾기 (검출기 v5) |
| 분석 | `ph_metaphase_pieces.py` | 중기세포 조각 만들기 (탐색 단계) |
| 3D | `build_chromosome_meshes.py`, `scope_karyogram_3d.html` | 사진 윤곽·밝기로 3D 표면 만들기와 WebGL 표시 |
| 화면 | `screening_page.template.html`, `scope_upload_panel.html`, `philadelphia_uploaded_exchange.html`, `scope_theme_future.css`, `screening_3d_focus.css` | 사진 분석 화면 |
| 화면 | `mask_annotation.html`, `mask_annotation_store.py` | 연구용 윤곽 정답 만들기 (`/annotate`) |
| 경로 | `scope_paths.py` | 저장소 밖 파일(E/F 기반 모델) 위치, 기록 파일 상대 경로 풀기 |
| 실행 | `launch_scope.py`, `start_scope_public.ps1`, `scope_demo.py` | 실행 도우미, 공개 주소(Tailscale Funnel) 실행, 자동 시연 |
| 잠금 | `locks/` | 판정 모델 v6 잠금 기록 (아래) |

나머지 모듈(`train_synthetic_pair_v2.py`, `review_reference_masks_v8.py`, `compare_segmented_translocation_v3.py` 등)은 이름은 학습·검토용이지만, 사이트가 그 안의 함수(윤곽 분할 모델, 특징 추출, E/F 점수)를 불러 씁니다.

## 잠금 기록 (`locks/`)

- `v6_frozen_decision.json`: 판정 규칙과 기준값 −2.901, 기준을 정한 방식과 한계
- `v6_lock.json`: 모델·기준·코드 파일의 SHA-256 지문 (2026-11-28 13:57)
- `fresh3_lock.json`: 처음 보는 사진 시험(3차) 전에 잠근 시험 목록·모델·코드 지문

`python app/tools/verify_locks.py`로 확인합니다. 사이트도 켤 때 모델·기준·조각 코드 지문을 확인하고, 다르면 판정하지 않습니다.

## 기록 파일의 경로

`app/outputs/` 안의 기록(JSON)은 `app/` 기준 상대 경로(`outputs/...`)로 서로를 가리킵니다. 코드는 `scope_paths.resolve()`로 이 경로를 풉니다. 저장소에 없는 원자료는 `external/chromosome_ai/...`로 적혀 있습니다.

## 저장소에 넣지 않은 것

- E/F 보조 지표용 기반 분류 모델(1.2 GB, GitHub 크기 제한)
- 사진, 데이터셋, 논문 그림, 주석 데이터, 사진에서 만든 3D 데이터 (재배포하지 않는다는 팀 원칙)

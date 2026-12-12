# research — 학습·평가·자료 수집 코드 (보관)

사이트를 만드는 과정에서 쓴 연구 코드입니다. **사이트 실행에는 필요 없습니다.** 실행되는 앱은 [`app/`](../app/)에 있습니다.

> 이 폴더의 스크립트는 기록 보존용입니다. 대부분 저장소에 넣지 않은 원자료(TVG 데이터셋, 논문 그림, 주석)와 개발 당시 폴더 구조를 전제로 해서, 받은 그대로는 실행되지 않습니다. 어떤 실험을 어떤 순서로 했는지 추적하는 용도로 봐 주세요. 문법 검사는 CI에서 계속 합니다.

| 폴더 | 내용 | 파일 수 |
|---|---|:---:|
| [`judgement_v6/`](judgement_v6/) | 판정 모델 v6: 학습 자료 구성, 논문 그림 미세조정, 기준 확정·잠금, 3차 시험(**`ph_fresh2_boxes.py`, `ph_fresh3_eval.py`는 잠금 파일**) | 5 |
| [`judgement_old/`](judgement_old/) | 이전 판정 버전 v1~v5 개발·시험 | 9 |
| [`detector/`](detector/) | 중기세포 검출기 학습(v5 포함)·평가, 가상 중기세포 생성, 핵형도 배열 인식 | 8 |
| [`metaphase/`](metaphase/) | 중기세포 판정 경로 평가 (탐색 단계) | 2 |
| [`ef_experiments/`](ef_experiments/) | E/F 보조 지표 실험 v4~v35 (현재는 보조 지표로만 표시) | 29 |
| [`data_collection/`](data_collection/) | 공개 논문 핵형도 그림 수집 도구 (v6 학습·시험 자료) | 12 |
| [`legacy_ui/`](legacy_ui/) | 현재 사이트로 대체된 옛 화면과 3D 미리보기 | 10 |
| [`early_gate/`](early_gate/) | 초기 선별 실험과 예시 자료 | 8 |
| [`figures/`](figures/) | 발표·판넬 그림 생성과 판넬 편집 스크립트 | 9 |
| [`dev_tests/`](dev_tests/) | 개발 PC용 옛 시험 (실제 사진 경로 필요). 저장소 시험은 [`tests/`](../tests/) | 2 |

## 실행해 보려면

연구 스크립트는 `app/work`의 모듈을 불러 씁니다. 저장소 맨 위에서 다음처럼 경로를 잡고 실행합니다.

```powershell
$env:PYTHONPATH = "app/work"
python research/judgement_v6/ph_v6_finalize.py
```

원자료 위치는 `app/work/scope_paths.py`의 `chromosome_ai()`가 정합니다(`SCOPE_CHROMOSOME_AI` 환경변수 또는 `app/external/chromosome_ai`).

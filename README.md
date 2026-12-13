<div align="center">

<img src="docs/images/banner.png" alt="SCOPE — 사진 한 장으로 9번·22번 염색체를 살펴봅니다" width="100%">

<br>

**염색체 사진 한 장에서 t(9;22) 필라델피아 전좌를 찾아 보여 주는 판독 보조 웹 시제품**

[![check](https://github.com/KYU-SW/SCOPE/actions/workflows/check.yml/badge.svg)](https://github.com/KYU-SW/SCOPE/actions/workflows/check.yml)
[![release](https://img.shields.io/badge/release-v1.1.0-40d6f0)](https://github.com/KYU-SW/SCOPE/releases/tag/v1.1.0)
![tests](https://img.shields.io/badge/tests-pytest%20%C2%B7%20CPU-0A9EDC?logo=pytest&logoColor=white)
![python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![pytorch](https://img.shields.io/badge/PyTorch-2.x-EE4C2C?logo=pytorch&logoColor=white)
![webgl](https://img.shields.io/badge/3D-WebGL-990000?logo=webgl&logoColor=white)
![platform](https://img.shields.io/badge/Windows-GPU%20%7C%20CPU-0078D6?logo=windows&logoColor=white)
![use](https://img.shields.io/badge/용도-연구·교육용-a78bfa)

[**빠른 시작**](#-빠른-시작) · [**기능**](#-기능) · [**동작 방식**](#-동작-방식) · [**가상 전좌**](#-가상-전좌-데이터) · [**성능**](#-성능) · [**설계 문서**](#-설계-문서) · [**팀**](#-팀)

<br>

<img src="docs/images/demo.gif" alt="SCOPE 사용 흐름: 화면 → 사진 선택 → 위치 찾기(3D) → 위치 확인 → 윤곽 확인 → 판정 → 3D 모형" width="88%">

</div>

<br>

> [!WARNING]
> **연구·교육용 시제품입니다.** 의료기기가 아니며 진단에 쓰면 안 됩니다. 화면의 점수는 확률이 아닙니다.
> 실제 환자 중기세포와 임상 적용은 검증하지 않았습니다.

## 📌 소개

만성 골수성 백혈병(CML)의 표지인 **필라델피아 염색체**는 9번과 22번 염색체 끝이 서로 바뀐 **t(9;22) 전좌**로 생깁니다.
현미경 사진에서 이 변화를 찾으려면 숙련된 사람이 작은 22번 염색체의 길이 차이를 눈으로 비교해야 합니다.

SCOPE는 이 과정을 돕는 웹 애플리케이션입니다. 사진 한 장을 올리면 **AI가 9번·22번 염색체를 찾고**, 사람이 위치를 확인한 뒤 **잠근 규칙(v6)으로 전좌 의심 여부를 판정**하고, 사진 속 염색체를 **3D 모형**으로 보여 줍니다.

- 🏥 **병원 자료 없이 학습:** 공개 정상 염색체 사진을 잘라 바꿔 붙여 만든 **가상 전좌**로 학습했습니다.
- 🔒 **기준을 먼저 잠그고 한 번만 채점:** 판정 모델·기준·평가 코드를 SHA-256으로 잠근 뒤 처음 보는 자료로 채점했습니다.
- 💻 **모든 분석은 내 PC에서:** 사진을 외부 서버로 보내지 않습니다.

## ✨ 기능

<table>
<tr>
<td width="50%" valign="top">

### 1. 위치 찾기
핵형도는 표준 배열 규칙과 번호 인식 AI로, 흩어진 중기세포는 **검출기 v5**로 9번·22번을 찾습니다. 사람이 확인하고 고칠 수 있습니다.

<img src="docs/images/karyogram_3d.jpg" alt="핵형도 3D 보기에서 9번(청록)·22번(보라) 강조">

</td>
<td width="50%" valign="top">

### 2. 윤곽 확인
상자 안의 염색체를 배경과 분리합니다. 자동 윤곽이 틀리면 붓으로 고치고 다시 분석합니다.

<img src="docs/images/masks.jpg" alt="9번·22번 염색체 윤곽 확인 화면">

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 3. t(9;22) 판정
**이미지 모델 점수 + 길이 비율 점수**를 더해 잠근 기준값과 비교합니다. 결과는 의심 / 기준 미초과 / 보류 세 가지입니다.

<img src="docs/images/result.jpg" alt="판정 결과 카드: t(9;22) 기준 미초과">

</td>
<td width="50%" valign="top">

### 4. 3D 비교
사진의 윤곽과 밝기로 만든 9번·22번 3D 모형을 돌려 보며 원본과 비교합니다.

<img src="docs/images/model_3d.jpg" alt="CML 핵형도 사진으로 만든 9번·22번 염색체 3D 모형">

</td>
</tr>
</table>

<sub>화면 속 사진: Normal male 46,XY human karyotype (1~3번), Chronic myeloid leukaemia karyotype 9;22 (4번 3D 모형). 모두 Wessex Reg. Genetics Centre, Wellcome Collection (CC BY 4.0).</sub>

## 🚀 빠른 시작

```powershell
git clone https://github.com/KYU-SW/SCOPE.git
cd SCOPE
python -m venv .venv
.venv\Scripts\activate
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu   # NVIDIA GPU면 cu128 휠
pip install -r app/requirements.txt
python app/setup_scope.py                       # 설치 점검
python app/work/serve_philadelphia_screening.py # → http://127.0.0.1:8765
```

설치가 끝나면 `app/run_scope.bat` 더블클릭으로 다시 켤 수 있습니다. 시험은 `pip install pytest` 후 `python -m pytest`로 돌립니다. 브라우저 없이 사진 한 장만 확인하려면:

```powershell
python app/tools/check_image.py 내사진.jpg
# photo type: karyogram, boxes: chr9 x2, chr22 x2
# v6: t(9;22) threshold not exceeded  (score -10.39, threshold -2.901)
```

<details>
<summary><b>요구 사항 · 설치 상세 · 문제 해결</b></summary>

<br>

| 항목 | 내용 |
|---|---|
| Python | 3.12 |
| 그래픽카드 | 선택. NVIDIA(CUDA)면 빠르고, 없으면 CPU로 동작 |
| 디스크 | 저장소 약 140 MB + 패키지 1~3 GB |
| 포함하지 않은 것 | E/F 보조 지표용 기반 모델(1.2 GB, GitHub 크기 제한). 없으면 E/F만 "보류"로 나오고 v6 판정·3D는 정상 |

자세한 내용은 [app/README.md](app/README.md)를 보세요.

</details>

## 🧠 동작 방식

```mermaid
flowchart LR
    A["📷 사진 업로드<br/>핵형도 · 중기세포"] --> B{"사진 종류"}
    B -->|핵형도| C["배열 규칙 +<br/>번호 인식 AI"]
    B -->|중기세포| D["검출기 v5<br/>(ResNet-18 기반)"]
    C --> E["👤 위치 확인·수정"]
    D --> E
    E --> F["윤곽 분리<br/>밝기 → 분할 AI"]
    F --> G["이미지 모델<br/>8가지 보기 평균"]
    F --> H["길이 비율 모델<br/>9번·22번 면적비"]
    G --> I(("합산 점수"))
    H --> I
    I -->|"≥ −2.901"| J["🟠 t(9;22) 의심<br/>전문가 검토 필요"]
    I -->|"< −2.901"| K["🔵 기준 미초과"]
    F --> L["🧊 3D 모형"]
    style I fill:#1e293b,stroke:#40d6f0,color:#fff
    style J fill:#7c2d12,stroke:#fb923c,color:#fff
    style K fill:#0c4a6e,stroke:#38bdf8,color:#fff
```

<details>
<summary><b>전체 시스템 아키텍처 보기</b></summary>
<br>
<img src="docs/images/architecture.png" alt="SCOPE 시스템 아키텍처: 사용자·웹 UI·로컬 서버·AI 분석·로컬 리소스·학습 계층">
</details>

**판정 규칙 v6**

$$\text{score} = \operatorname{logit}\big(\text{CNN}_{v6}\big) + \operatorname{logit}\big(\text{LR}_{size}(r_{22}, r_{9})\big), \qquad \text{의심} \iff \text{score} \ge -2.901$$

- `CNN v6`: 9·22번 쌍 이미지 모델(ResNet-18). 쌍 순서 × 상하 × 좌우 뒤집기 **8가지 보기 평균**
- `LR size`: 짝 사이 작은 쪽/큰 쪽 면적 비율로 본 로지스틱 회귀
- 점수는 두 모델의 근거를 더한 값이며 **확률이 아닙니다**

## 🧪 가상 전좌 데이터

병원의 실제 환자 사진 없이 학습하려고, 공개된 <b>정상</b> 염색체 사진(TVG 중기세포 데이터셋, CC BY-SA 4.0)에서 9번·22번을 잘라 실제 t(9;22)처럼 끝부분을 바꿔 붙였습니다.

<p align="center">
<img src="docs/images/synthetic_translocation.png" alt="가상 t(9;22) 만들기 개념도: 정상 9번의 9q34 끝과 22번의 22q11 아래쪽을 바꿔 der(9)와 der(22)를 만들고, 같은 자리를 잘랐다 원래대로 붙인 대조도 만든다" width="92%">
</p>

| 단계 | 하는 일 | 코드 |
|---|---|---|
| ① 조각 모으기 | 정상 사진에서 9번 2개·22번 2개의 윤곽을 따서 세움. 휘거나 겹친 조각은 정답(양성/음성)을 정하기 <b>전에</b> 걸러 냄 | `load_bank`, `straight` |
| ② 자를 위치 | 유전체 지도(GRCh38) 기준 비율: 9번은 ABL1(9q34) 아래 끝 <b>약 5.6 %</b>, 22번은 BCR(22q11)까지 위쪽 <b>약 46 %</b> 유지. 매번 조금씩 흔듦(9번 3–10 %, 22번 36–56 %) | `CUT9_TIP`, `CUT22_KEEP` |
| ③ 바꿔 붙이기 | 9번 하나와 22번 하나를 골라 끝을 맞바꿔 <b>der(9)</b>와 <b>der(22)(필라델피아 염색체)</b>를 만듦. 이음매는 가운데를 맞추고 살짝 흐리게 처리 | `synth`, `_split`, `_join` |
| ④ 대조 만들기 | 음성의 절반은 <b>같은 자리를 잘랐다가 원래대로 다시 붙인</b> 그림. 모델이 이음매 흔적만 보고 양성을 맞히지 못하게 함 | `synth(label=0)` |
| ⑤ 실제 사진처럼 | 크기·회전·순서를 무작위로 바꾸고, 응축 정도·인쇄 화질·윤곽 오차(밝은 띠 빠짐, 끝 잘림)를 양성·음성 구분 없이 똑같이 넣음 | `render`, `_style`, `mask_error` |

- **판정 모델:** 이 가상 데이터로 먼저 학습한 뒤, 논문 그림 112건으로 미세조정했습니다(학습 단계마다 실제 32장 + 가상 32장).
- **중기세포 위치 찾기(검출기):** 같은 방법으로 실제 TVG 중기세포 사진 안의 9번·22번을 der(9)·der(22)로 바꿔 끼운 가상 중기세포도 만들었습니다(`research/detector/tvg_synth_metaphase.py`).
- **한계:** 사진만으로는 염색체의 위아래(p/q 방향)를 알 수 없어 자르는 쪽을 무작위로 골랐습니다(절반은 반대쪽 끝). 그래서 가상 데이터는 학습·점검용이며 실제 양성 사진 시험을 대신하지 않습니다. 핵형도 성능은 실제 논문 그림으로만 쟀고, 중기세포는 양성이 모두 가상이라 <b>탐색 단계</b>입니다.

## 📊 성능

판정 기준을 잠근 뒤, 학습에 쓰지 않은 자료로 **한 번만** 채점했습니다.

| 시험 | 자료 | 결과 |
|---|---|:---:|
| 처음 보는 논문 핵형도 | 양성 9 · 정상 13 | **22 / 22** <sub>(95% 신뢰 하한 84.6%)</sub> |
| 중기세포 · 사람이 그린 위치 | 가상 전좌 포함 | **95.2%** |
| 중기세포 · AI가 찾은 위치 | 가상 전좌 포함 | **90.6%** |
| 중기세포 위치 찾기(검출기 v5) | 4개 모두 정확 | 41 / 58 |

> [!NOTE]
> 중기세포 양성 사진은 모두 가상 전좌라서 **탐색 단계**입니다. 잠금 기록은 `python app/tools/verify_locks.py`로 누구나 확인할 수 있습니다. GitHub Actions는 올릴 때마다 잠금 확인과 함께, CPU에서 실제 모델을 돌리는 종단 간 시험(`tests/`)을 실행합니다.

## 🗂 저장소 구성

```
SCOPE/
├── app/                     ▶ 실행되는 웹 애플리케이션
│   ├── work/                  사이트가 실제로 쓰는 코드만 (서버 시작점: serve_philadelphia_screening.py)
│   ├── outputs/               모델 가중치(v6·v3·검출기·분할·번호 인식)와 기록
│   ├── tools/                 verify_locks.py · check_image.py
│   ├── setup_scope.py         설치 점검
│   └── run_scope.bat          점검 + 서버 실행
├── tests/                   자동 시험 (pytest: 잠금 · API · 서버)
├── research/                학습 · 평가 · 자료 수집 코드 (보관용, 실행에는 불필요)
├── pyproject.toml           패키지 정보 · 시험 설정
├── 01_제안 … 06_완료          설계 산출물
├── 07_회의록 및 자료           회의록 · 문서 양식 · 발표 · 판넬 · 영상
├── archive/early/            프로젝트 초기 노트북 (최종 앱과 무관)
├── docs/images/              README 이미지
└── .github/                  CI · 이슈 양식
```

## 🛠 기술 스택

| 영역 | 사용 기술 |
|---|---|
| AI | PyTorch · torchvision (ResNet-18 판정 모델·검출기) · timm · scikit-learn |
| 영상 처리 | NumPy · SciPy · Pillow |
| 서버 | Python 표준 `http.server` (외부 프레임워크 없음, 로컬 전용) |
| 화면 · 3D | HTML · CSS · JavaScript · WebGL (외부 3D 라이브러리 없이 직접 구현) |
| 품질 | SHA-256 잠금 · pytest 종단 간 시험 · GitHub Actions |

## 📑 설계 문서

| 단계 | 산출물 |
|---|---|
| 01 제안 | [주제제안서](01_제안/1.1%20주제제안서) · [개발계획서](01_제안/1.2%20개발계획서) · [로고선정서](01_제안/1.3%20로고선정서) |
| 02 분석 | [형상관리계획서](02_분석/2.1%20형상관리계획서) · [품질관리계획서](02_분석/2.2%20품질관리계획서) · [요구사항분석서](02_분석/2.3%20요구사항분석서) · [위험관리계획서](02_분석/2.4%20위험관리계획서) · [위험분석서](02_분석/2.5%20위험분석서) · [요구사항심사서](02_분석/2.6%20요구사항심사서) · [산출물관리계획서](02_분석/2.7%20산출물관리계획서) |
| 03 설계 | [기본설계서](03_설계/3.1%20기본설계서) · [상세설계서](03_설계/3.2%20상세설계서) |
| 04 구현 | [단위시험계획서](04_구현/4.1%20단위시험계획서) · [통합시험계획서](04_구현/4.2%20통합시험계획서) · [소스코드문서관리서](04_구현/4.3%20소스코드문서관리서) |
| 05 시험 | [단위시험결과서](05_시험/5.1%20단위시험결과서) · [통합시험결과서](05_시험/5.2%20통합시험결과서) |
| 06 완료 | [개발완료보고서](06_완료/6.1%20개발완료보고서) · [사용자 매뉴얼](06_완료/6.2%20사용자메뉴얼) |

## 👥 팀

<div align="center">

| <img src="https://img.shields.io/badge/PM-고나연-40d6f0?style=for-the-badge" alt="PM 고나연"> | <img src="https://img.shields.io/badge/QA-강인호-a78bfa?style=for-the-badge" alt="QA 강인호"> | <img src="https://img.shields.io/badge/ENG-김승준-fb923c?style=for-the-badge" alt="ENG 김승준"> |
|:---:|:---:|:---:|
| 기획 · 일정 · 형상/산출물 관리<br>완료 보고 | 품질 · 요구사항 · 위험 관리<br>단위/통합 시험 | 설계 · AI · 웹 · 3D 구현<br>소스코드 문서 · 사용자 매뉴얼 |

**2026-2학기 융합설계및프로젝트Ⅱ · SCOPE조**

</div>

## 📜 변경 기록 · 출처

- 버전별 변경 사항: [CHANGELOG.md](CHANGELOG.md)
- **TVG 중기세포 데이터셋 (CC BY-SA 4.0):** 위치 찾기 AI 학습과 가상 전좌 생성에 사용
- **공개 논문 속 핵형도 그림 112건:** 판정 모델 v6 미세조정에 사용. 그림 자체는 재배포하지 않습니다
- **README 화면 속 사진 (CC BY 4.0, Wessex Reg. Genetics Centre, Wellcome Collection):** [Normal male 46,XY human karyotype](https://wellcomecollection.org/works/zd7rdetc) · [Chronic myeloid leukaemia karyotype 9;22](https://wellcomecollection.org/works/t4dsq2x7) (3D 모형 그림. 이 사진은 자동 위치 찾기가 되지 않아 사이트의 "평면에서 위치 고치기"로 위치를 표시함)
- 모델 가중치는 수업 프로젝트의 연구·교육용 결과물로 공개합니다. 다른 용도로 쓰기 전에 각 자료의 이용 조건을 확인하세요. 코드 라이선스는 아직 정하지 않았습니다.

<div align="center"><sub>Made with 🧬 by SCOPE조</sub></div>

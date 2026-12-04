# 데이터 분석가를 위한 파이썬 (3시간)

파이썬의 "기능 목록"이 아니라 **"분석가가 파이썬을 실제로 어떻게 쓰는가"** 를 다루는 3시간 강의 자료입니다.
모든 주제는 "왜 이걸 쓰는가, 실무에서 언제 쓰는가"로 시작하고, 마지막에는 공공 API 수집 → 정리 → 저장 → 시각화 → 시계열 분해까지 한 흐름으로 완성합니다.

- **대상**: SQL과 엑셀에 익숙하고 파이썬은 입문~초급인 데이터 분석가
- **진행 방식**: 노트북 5개를 순서대로 실행하며 설명. 각 노트북 끝에 "직접 해보기" 연습 2개 (해답은 접힌 셀)
- **데이터**: 필요한 데이터는 `data/` 에 들어 있습니다. 05의 공공데이터 API 호출만 인터넷 연결이 필요합니다 (API 키는 없어도 됩니다).

## 시간표 (총 180분)

| 시간 | 파트 | 노트북 | 내용 |
|---|---|---|---|
| 0:00 – 0:45 | 1부. 환경과 작동 원리 (45분) | `01_intro_and_setup` | 파이썬으로 할 수 있는 것(최종 결과물 미리보기) 10분 · 패키지 매니저와 uv 20분 · `.py` vs 노트북, 인터프리터와 커널, 마크다운 15분 |
| 0:45 – 1:00 | 2부. 파이썬 기본기 (35분) | `02_python_basics` | 데이터 타입, 변수, 연산자 (15분) |
| 1:00 – 1:20 | | `03_class_module_import` | `notebooks/sales_report.py` 의 클래스를 import 해서 객체 만들기·메서드 호출, 라이브러리·패키지·모듈 (20분) |
| 1:20 – 1:30 | ☕ 휴식 (10분) | | |
| 1:30 – 2:10 | 3부. 데이터 다루기 (40분) | `04_pandas` | numpy 한 셀 + pandas 본편 25분 · 저장 형식(csv/parquet/json/md) 5분 · 시각화 기초 10분 |
| 2:10 – 3:00 | 4부. 미니 프로젝트 (50분) | `05_mini_project` | `.env`와 서울 공공데이터 API 호출 15분 · DataFrame→정리→parquet→시각화 15분 · AirPassengers 시계열 분해 20분 |

## 환경 세팅

### 1. uv 설치 (한 번만)

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. 프로젝트 환경 만들기

```bash
cd python-for-analysts
uv sync                 # uv.lock 그대로 .venv 생성 (Python 3.12 가 없으면 uv 가 자동 설치)
```

`uv sync` 를 하면 분석 패키지(pandas, statsmodels 등)와 노트북 도구(jupyterlab 등, dev 그룹)가 함께 설치됩니다.

### 3. 노트북 열기

```bash
uv run jupyter lab      # 브라우저에서 notebooks/ 폴더를 열고 01부터 실행
```

VS Code를 쓴다면 `notebooks/01_intro_and_setup.ipynb` 를 열고 오른쪽 위 **커널 선택 → `.venv` (Python 3.12)** 를 고르세요.

### 4. (선택) 서울 열린데이터광장 API 키

```bash
cp .env.example .env    # Windows: copy .env.example .env
# .env 를 열어 SEOUL_API_KEY=발급받은_키 입력
```

- 키는 [서울 열린데이터광장](https://data.seoul.go.kr) 회원가입 후 마이페이지 → 인증키 신청에서 바로 발급됩니다.
- **키가 없어도 됩니다.** 공개 샘플 키(`sample`, 요청당 최대 5건)로 진행합니다. 05는 실제 API를 호출하므로 인터넷 연결이 필요합니다.
- `.env` 는 `.gitignore` 에 있어 커밋되지 않습니다. **실제 키를 코드나 `.env.example` 에 쓰지 마세요.**

### 5. 전체 노트북 실행 검증 (강사용)

```bash
uv run jupyter nbconvert --to notebook --execute notebooks/*.ipynb --output-dir output/executed
```

강의 전에 한 번 돌려서 모든 노트북이 처음부터 끝까지 오류 없이 실행되는지 확인합니다. 결과는 `output/executed/` 에 저장되고 git에는 올라가지 않습니다.

## 폴더 구조

```
python-for-analysts/
├── pyproject.toml          # 프로젝트 정의와 의존성 (uv 로 관리)
├── uv.lock                 # 정확한 버전 잠금 → 모든 수강생이 같은 환경
├── .python-version         # 3.12
├── .env.example            # SEOUL_API_KEY= (견본. 실제 키는 .env 에)
├── .gitignore              # .env, .venv, data/raw, output/* 등 제외
├── notebooks/
│   ├── 01_intro_and_setup.ipynb
│   ├── 02_python_basics.ipynb
│   ├── 03_class_module_import.ipynb
│   ├── 04_pandas.ipynb
│   ├── 05_mini_project.ipynb
│   └── sales_report.py     # 03에서 import 하는 예제 모듈 (클래스 하나, 메서드 2개)
├── data/                   # 강의용 데이터 (출처는 data/README.md)
│   ├── AirPassengers.csv
│   └── orders.csv, products.csv, customers.csv, promotions.csv
└── output/                 # 실습 결과물 저장 위치 (내용은 git 제외)
```

## 노트북 구성 요약

| 노트북 | 셀 수 (코드 / 마크다운) | 실습 산출물 (`output/`) |
|---|---|---|
| 01_intro_and_setup | 27 (8 / 19) | `01_monthly_report.xlsx` |
| 02_python_basics | 37 (18 / 19) | — |
| 03_class_module_import | 29 (14 / 15) | — |
| 04_pandas | 80 (51 / 29) | `sales.csv/.parquet/.json`, `category_summary.md`, `big.csv/.parquet` |
| 05_mini_project | 59 (34 / 25) | `subway_day.parquet` |

각 노트북 상단에 학습 목표 3줄과 예상 소요 시간이 있고, 마지막에 "✍️ 직접 해보기" 연습 2개와 접힌 해답(`<details>`)이 있습니다.

## 확정 사항

검토를 거쳐 확정한 내용입니다.

- **초보자 기준 코드 원칙**: 대상은 파이썬을 처음 쓰는 분석가다. 한 셀에는 한 가지 개념만 두고, 코드는 짧고 바로 읽히게 쓴다.
  - 쓰지 않는 것: 비동기 처리, `pathlib`/`Path`, `os`·`sys` 경로 조작, 타입 힌트, 예외 처리 분기, 헬퍼 함수로 감싸기, 한 줄에 여러 동작을 넣는 메서드 체이닝
  - 파일 경로는 단순 상대 경로 문자열로 쓴다. 노트북이 `notebooks/` 폴더에서 실행되므로 `"../data/orders.csv"`, `"../output/sales.parquet"` 형태다.
- **02의 `for` / 함수(`def`) 맛보기 (5분)**: 03에서 `.py` 파일 속 클래스를 읽는 데 필요한 것만 다룬다 (`for` 반복, `def`, `return`).
- **03**: `notebooks/sales_report.py` (클래스 `MonthlySales`, 메서드 2개)를 import 해서 쓰기만 하고, 노트북 안에서는 클래스를 정의하지 않는다. 순서는 파일 내용 보기 → import → 객체 만들기 → `.` 으로 메서드 호출 → pandas 연결.
- **05**: 실제 API를 한 번 호출하고, pandas 내장 기능만으로 DataFrame → 정리 → parquet 저장 → 다시 불러오기 → 시각화한다. 여러 날 반복 수집이나 실패 시 대체 경로 같은 분기는 두지 않는다.
- **그래프**: 제목·축 이름·범례·눈금은 영어로 쓰고, 한글 데이터 값(카테고리, 지역, 역 이름)은 `.map()` 으로 영어 컬럼을 만들어 그린다.
- **노트북 출력**: `notebooks/` 는 출력 없는 상태로 저장한다. 수강생이 직접 실행하며 결과를 본다.
- **연습 해답 위치**: 각 문제 바로 아래의 **접힌 마크다운 셀(`<details>`)**. JupyterLab, VS Code, GitHub 모두에서 클릭하면 펼쳐진다.
- **버전**: Python 3.12, pandas 3.1 기준. `pyproject.toml` 에 `requires-python = ">=3.12,<3.13"`, `pandas>=3.1.2,<3.2` 로 범위를 명시했다. 코드는 pandas 3의 기본 동작(문자열 컬럼이 `str` 타입, Copy-on-Write)에 맞췄다.

## 가정

명시되지 않은 부분은 아래처럼 가정했습니다. 수강생이나 환경이 다르면 이 부분부터 조정하세요.

**수강생**
- SQL `SELECT / WHERE / GROUP BY / JOIN` 과 엑셀 피벗·VLOOKUP을 쓸 줄 안다. 그래서 pandas 설명은 SQL·엑셀 대응표를 중심으로 한다.
- 파이썬은 처음이거나 문법을 조금 본 정도. 터미널에서 `cd` 와 명령 실행 정도는 할 수 있다.
- **강의 전에 uv 설치와 `uv sync` 를 끝내고 온다** (현장 네트워크로 패키지를 내려받는 시간을 줄이기 위해). 01의 uv 파트는 "설치 방법"보다 "각 명령과 파일의 의미"에 시간을 쓴다.
- 강의장에서 인터넷을 쓸 수 있다 (05의 API 호출).

**범위**
- 01의 DB 연동(SQLAlchemy)은 코드만 보여주고 패키지는 설치하지 않았다 (실습 DB가 없으므로). 엑셀 자동화(openpyxl)는 실제로 실행한다.
- ARIMA는 05 마지막에 개념과 코드 모양만 예고하고 실행하지 않는다.

**API 선택**
- 서울 열린데이터광장의 **`CardSubwayStatsNew` (서울시 지하철 호선별 역별 승하차 인원 정보)** 를 골랐다.
  - 키 발급이 즉시 되고, 공개 샘플 키(`sample`)로도 실제 데이터가 와서 키 없는 수강생도 실제 호출을 해 볼 수 있다.
  - "일자 × 지점 × 실적" 모양이라 분석가에게 익숙하고, 04의 pandas 기능을 그대로 쓸 수 있다.
- 공개 샘플 키는 요청당 5건까지만 준다 (1호선 도심 5개 역). 본인 키가 있으면 노트북의 `end_row` 를 1000 으로 바꿔도 되지만, 분석은 같은 5개 역만 본다.
- 이 API는 최근 약 1년치 데이터만 제공하는 것으로 보인다. 그래서 날짜를 고정하지 않고 "실행일 − 5일"로 계산한다.

**데이터**
- 04의 쇼핑몰 데이터(`orders` 등)는 시드를 고정한 **가상 데이터**다. 결측 4건, 중복 3건, 1:N 조인 함정(`promotions` 의 `P01`)을 일부러 넣었다.
- `AirPassengers.csv` 는 Box & Jenkins 교재의 공개 데이터(144개월)다.

# 15층 기말 프로젝트 — 교수자용 상세판 프롬프트 (한국어)

웹 페이지: https://adminmrobo.github.io/python_machine_learning_lab/weeks/w15_final_showcase.html · Colab: https://colab.research.google.com/github/adminmrobo/python_machine_learning_lab/blob/main/final_project_kit/w15_final_kit_ko.ipynb

## 쓰는 법

1. `fish_market.csv`를 내려받습니다 (이 폴더).
2. Colab에서 새 노트북을 열고, 생성형 AI(ChatGPT · Gemini · Claude 무엇이든) 대화창을 엽니다.
3. **A. 한 번에 전체** 또는 **B. 단계별** 중 하나를 고릅니다. 처음이면 B를 권합니다.
4. 받은 코드를 Colab 셀에 붙여 실행하고, 각 단계의 **확인할 것** 숫자와 맞춰 봅니다.
5. 노트북 마지막에 내려받은 `app_data.json`으로 **C. 독립 HTML 앱**을 만듭니다. 앱 맨 위 `MAKER`에 만든 사람 정보를 적습니다.

| 단계 | 실제로 나온 값 |
|---|---|
| 데이터 | 158마리 · 7품종 (무게 0g 1줄 제외), 공부용 118 / 시험용 40 |
| 분류 | 정확도 0.775 → 모양 비율 3개 더함 1.000 · 다섯 번 시험 평균 0.766 → 0.974 |
| 회귀 | R² 선형 0.896 · 랜덤 포레스트 0.953 · 부피 공식 0.937 / 평균 오차 92.0 · 50.2 · 63.9 g |
| 앱 | 품종 규칙 정확도 0.925 · 무게 ≈ 0.2519 × (길이 × 높이 × 두께) + 13.5 |

> 모든 “확인할 것”은 이 키트의 노트북(`w15_final_kit_ko.ipynb`)을 실제로 실행한 값입니다 (scikit-learn, random_state=42). Colab의 라이브러리 버전에 따라 소수점 끝자리가 조금 다를 수 있습니다.

## A. 한 번에 전체 — 셀 18개짜리 노트북

답이 길어 중간에 끊기면 “셀 n부터 이어서 써 줘”라고 보냅니다.

```text
[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야. 나는 코드를 거의 모르고, 네가 준 코드를 Google Colab에 셀마다 붙여 넣어 실행할 거야.

[데이터] Colab의 파일 올리기 모듈(from google.colab import files → files.upload())로 올릴 fish_market.csv. 열은 Species(품종 7가지: Bream, Parkki, Perch, Pike, Roach, Smelt, Whitefish), Weight(무게 g), Length1 · Length2 · Length3(몸길이 cm, 1 = 꼬리 시작 · 2 = 꼬리 갈라진 곳 · 3 = 꼬리 끝까지), Height(몸 높이 cm), Width(몸 두께 cm). 159줄이고 무게가 0인 잘못된 줄이 1개 있다.

[요청] 기말 프로젝트용 Colab 노트북을 “셀 1, 셀 2, …” 순서로 만들어 줘. 셀마다 먼저 마크다운으로 “이 셀에서 하는 일”을 두세 문장으로 쉽게 설명하고, 그다음 코드를 줘.
 셀 1. 도구 불러오기: pandas, matplotlib, seaborn, google.colab의 files.
 셀 2. CSV 올리기: uploaded = files.upload() → 올린 파일 이름을 list(uploaded.keys())[0]으로 꺼내 pd.read_csv로 읽기 → 파일 이름, 행·열 수 출력 → df.head().
 셀 3. 둘러보기: 품종별 마리 수(value_counts)와 숫자 열 요약(describe, 소수 첫째 자리).
 셀 4. 정리하기: Weight가 0인 줄 수를 출력하고 그 줄을 빼기 → 정리 뒤 행·열 수 출력.
 셀 5. 데이터 그림: 한 장에 그림 두 개 — 왼쪽 품종별 마리 수 막대그래프, 오른쪽 Length2와 Weight 산점도(품종별 색, seaborn).
 셀 6. 분류 ①: X = Length1, Length2, Length3, Height, Width / y = Species. train_test_split(test_size=0.25, random_state=42, stratify=y). RandomForestClassifier(random_state=42)로 학습하고 시험용 정확도 출력. 공부용 · 시험용 마리 수도 출력.
 셀 7. 혼동 행렬: ConfusionMatrixDisplay.from_predictions(cmap="Blues", xticks_rotation=45).
 셀 8. 분류 ②: 모양 비율 세 열을 새로 만든다 — HeightRatio = Height / Length2, WidthRatio = Width / Length2, TailRatio = Length3 / Length2. 숫자 5개 + 비율 3개로 셀 6과 똑같이 나눠 다시 학습하고 정확도 출력.
 셀 9. 교차 검증: StratifiedKFold(n_splits=5, shuffle=True, random_state=42)로 숫자 5개 모델과 비율을 더한 모델을 각각 다섯 번 시험해 점수 다섯 개와 평균 출력.
 셀 10. 특성 중요도: 셀 8 모델의 feature_importances_를 가로 막대그래프로.
 셀 11. 회귀 ①: X = Length2, Height, Width / y = Weight. train_test_split(test_size=0.25, random_state=42). LinearRegression으로 R²와 평균 오차(MAE, g) 출력.
 셀 12. 회귀 ②: RandomForestRegressor(random_state=42)로 같은 데이터를 학습하고, 선형 회귀와 R² · MAE를 비교표(DataFrame)로 보여 주기.
 셀 13. 실제 vs 예측 그림: 두 모델을 나란히, 대각선 점선(0~1700) 포함. 선형 회귀가 0g보다 작게 예측한 물고기 수도 출력.
 셀 14. 앱용 한 줄 공식: Volume = Length2 × Height × Width 열을 만들고, Volume 하나로 LinearRegression(셀 11과 같은 나누기). “무게 ≈ 기울기 × (길이 × 높이 × 두께) + 절편”을 숫자로 출력하고 R² · MAE 출력.
 셀 15. 분석 결과 대시보드: 2×2 한 장 — ① 품종별 마리 수 ② 셀 8 모델의 혼동 행렬(제목에 정확도) ③ 실제 vs 예측(랜덤 포레스트와 부피 공식을 색으로 구분, 대각선 점선) ④ 특성 중요도. dashboard.png로 저장(dpi=150)하고 files.download로 내려받기.
 셀 16. 새 물고기 예측: Length1=24, Length2=26, Length3=31, Height=12, Width=4.2인 물고기의 품종(셀 8 모델)과 무게(랜덤 포레스트 회귀, 부피 공식)를 출력. 숫자를 바꿔 보라고 주석으로 안내.
 셀 17. 앱 재료: HeightRatio · WidthRatio · TailRatio를 StandardScaler로 표준화하고 NearestCentroid로 “가장 닮은 품종 평균” 규칙을 공부용으로 학습해 시험용 정확도 출력. 그리고 app_data = {"weight_formula": {k, b, r2, mae_g}, "shape_rule": {features, mean, scale, species, centers, accuracy}, "input_range_cm": {Length2, Height, Width, Length3의 [최소, 최대]}, "data": {rows, source}}를 만들어 보기 좋게 출력하고 app_data.json으로 저장 · 내려받기.
 셀 18. 마무리: 보고서에 옮길 숫자(데이터 마리 수 · 품종 수, 분류 정확도 두 개, 교차 검증 평균 두 개, 회귀 R² 세 개, MAE 세 개)를 한 번에 출력.

[조건] 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y, clf, rf처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어로(한글 글꼴 깨짐 방지). 모든 무작위에 random_state=42. 셀 사이에서 변수를 이어 쓰니 셀 순서를 바꾸지 말 것. 외부 인터넷 주소에서 데이터를 읽지 말고 반드시 files.upload()로 올린 파일만 쓸 것. 마지막에 “내가 확인할 숫자” 목록을 셀 번호와 함께 정리해 줘.
```

## B. 단계별 프롬프트

모든 단계는 [역할] · [데이터] · [요청] · [조건] 네 부분입니다. 같은 대화창에서 이어 물으면 AI가 앞의 변수(df, X, y …)를 기억합니다.

### 1. CSV 파일 올리고 읽기 — 파일 올리기 모듈

```text
[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야.
[데이터] Colab의 파일 올리기 모듈(from google.colab import files → files.upload())로 올린 fish_market.csv. 열은 Species(품종 7가지), Weight(무게 g), Length1 · Length2 · Length3(몸길이 cm, 1 = 꼬리 시작 · 2 = 꼬리 갈라진 곳 · 3 = 꼬리 끝까지), Height(몸 높이 cm), Width(몸 두께 cm). 159줄이고 무게가 0인 줄이 1개 있다.
[요청] Colab의 파일 올리기 모듈로 CSV를 올리는 코드를 줘. ① 필요한 도구(pandas, matplotlib, seaborn, google.colab의 files) 불러오기 ② uploaded = files.upload()로 파일 고르기 ③ 올린 파일 이름을 list(uploaded.keys())[0]으로 꺼내기 ④ pd.read_csv로 읽기 ⑤ 파일 이름, 행 · 열 수 출력 ⑥ df.head()로 앞 다섯 줄 보기. 파일 고르는 버튼이 나오는 것과, 런타임이 끊기면 파일이 사라져 다시 올려야 한다는 것도 설명해 줘.
[조건] Google Colab에서 바로 실행되는 파이썬 코드. 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어. random_state=42. 결과는 print로 “무엇을 출력하는지” 한국어 설명을 붙여 출력. 코드 뒤에 결과를 읽는 법을 세 줄로 설명.
```

**확인할 것**

- [파일 선택] 버튼이 나오고, 고른 뒤 “Saving fish_market.csv to fish_market.csv”가 보임
- 행, 열 = (159, 7)
- 앞 다섯 줄이 모두 Bream(도미)

**도움말** 버튼이 안 보이면 브라우저의 팝업 · 서드파티 쿠키 차단 때문일 수 있습니다. 크롬에서 다시 실행하거나, 왼쪽 📁 파일 탭에 끌어다 놓은 뒤 pd.read_csv("fish_market.csv")로 읽어도 됩니다.

### 2. 둘러보고 정리하기

```text
[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야.
[데이터] Colab의 파일 올리기 모듈(from google.colab import files → files.upload())로 올린 fish_market.csv. 열은 Species(품종 7가지), Weight(무게 g), Length1 · Length2 · Length3(몸길이 cm, 1 = 꼬리 시작 · 2 = 꼬리 갈라진 곳 · 3 = 꼬리 끝까지), Height(몸 높이 cm), Width(몸 두께 cm). 159줄이고 무게가 0인 줄이 1개 있다.
[요청] 방금 읽은 df로 ① 품종별 마리 수(value_counts) ② 숫자 열 요약(describe, 소수 첫째 자리) ③ Weight가 0인 줄이 몇 개인지 출력하고 그 줄을 빼기 ④ 정리한 뒤 행 · 열 수 출력. 요약표의 mean · min · max가 무슨 뜻인지 한 줄씩 설명해 줘.
[조건] Google Colab에서 바로 실행되는 파이썬 코드. 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어. random_state=42. 결과는 print로 “무엇을 출력하는지” 한국어 설명을 붙여 출력. 코드 뒤에 결과를 읽는 법을 세 줄로 설명.
```

**확인할 것**

- Perch 56 · Bream 35 · Roach 20 · Pike 17 · Smelt 14 · Parkki 11 · Whitefish 6
- Weight의 min이 0.0
- 무게가 0인 기록 1줄 → 정리 뒤 (158, 7)

**도움말** 정리한 df를 다음 셀들이 계속 씁니다. 이 셀을 건너뛰면 뒤의 숫자가 모두 달라집니다.

### 3. 데이터를 그림으로 보기

```text
[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야.
[데이터] Colab의 파일 올리기 모듈(from google.colab import files → files.upload())로 올린 fish_market.csv. 열은 Species(품종 7가지), Weight(무게 g), Length1 · Length2 · Length3(몸길이 cm, 1 = 꼬리 시작 · 2 = 꼬리 갈라진 곳 · 3 = 꼬리 끝까지), Height(몸 높이 cm), Width(몸 두께 cm). 159줄이고 무게가 0인 줄이 1개 있다.
[요청] 그림 한 장에 그림 두 개를 나란히 넣어 줘. 왼쪽은 품종별 마리 수 막대그래프, 오른쪽은 x = Length2, y = Weight 산점도(seaborn scatterplot, hue="Species"). 제목 · 축 이름은 영어로. 그림을 보고 “길이가 길수록 무게가 어떻게 늘어나는지” 내가 설명할 수 있게 해석 포인트 두 개를 알려 줘.
[조건] Google Colab에서 바로 실행되는 파이썬 코드. 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어. random_state=42. 결과는 print로 “무엇을 출력하는지” 한국어 설명을 붙여 출력. 코드 뒤에 결과를 읽는 법을 세 줄로 설명.
```

**확인할 것**

- 막대 7개, 가장 높은 막대는 Perch(56)
- 산점도가 직선이 아니라 위로 휘어짐 — 길이가 두 배면 무게는 두 배보다 훨씬 커짐

**도움말** 그림 안 한글은 Colab에서 □□로 깨집니다. 그림 글자는 영어로, 설명은 마크다운 셀에 한국어로 씁니다.

### 4. 분류 ① — 잰 숫자 다섯 개로 품종 맞히기

```text
[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야.
[데이터] Colab의 파일 올리기 모듈(from google.colab import files → files.upload())로 올린 fish_market.csv. 열은 Species(품종 7가지), Weight(무게 g), Length1 · Length2 · Length3(몸길이 cm, 1 = 꼬리 시작 · 2 = 꼬리 갈라진 곳 · 3 = 꼬리 끝까지), Height(몸 높이 cm), Width(몸 두께 cm). 159줄이고 무게가 0인 줄이 1개 있다.
[요청] 분류 모델을 만들어 줘. X = Length1, Length2, Length3, Height, Width, y = Species. train_test_split(test_size=0.25, random_state=42, stratify=y)로 공부용 · 시험용을 나누고, 각각 몇 마리인지 출력. RandomForestClassifier(random_state=42)로 학습하고 시험용 정확도 출력. 이어서 ConfusionMatrixDisplay.from_predictions(cmap="Blues", xticks_rotation=45)로 혼동 행렬을 그려 줘. 분류 · 공부용과 시험용 · stratify · 정확도 · 혼동 행렬을 각각 한 문장으로 설명해 줘.
[조건] Google Colab에서 바로 실행되는 파이썬 코드. 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어. random_state=42. 결과는 print로 “무엇을 출력하는지” 한국어 설명을 붙여 출력. 코드 뒤에 결과를 읽는 법을 세 줄로 설명.
```

**확인할 것**

- 공부용 118마리 / 시험용 40마리
- 정확도 0.775 (40마리 중 31마리)
- 혼동 행렬에서 Perch · Roach · Whitefish끼리 헷갈림

**도움말** stratify=y를 빼면 시험용에 Whitefish(6마리)가 한 마리도 안 들어갈 수 있습니다. 숫자가 다르면 이 옵션부터 확인하세요.

### 5. 분류 ② — 몸 모양 비율 세 개를 더하고, 다섯 번 시험 보기

```text
[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야.
[데이터] Colab의 파일 올리기 모듈(from google.colab import files → files.upload())로 올린 fish_market.csv. 열은 Species(품종 7가지), Weight(무게 g), Length1 · Length2 · Length3(몸길이 cm, 1 = 꼬리 시작 · 2 = 꼬리 갈라진 곳 · 3 = 꼬리 끝까지), Height(몸 높이 cm), Width(몸 두께 cm). 159줄이고 무게가 0인 줄이 1개 있다.
[요청] 크기를 지운 모양 숫자 세 열을 만들어 줘: HeightRatio = Height / Length2(몸이 높은가), WidthRatio = Width / Length2(몸이 두툼한가), TailRatio = Length3 / Length2(꼬리가 깊게 갈라졌나). 숫자 5개 + 비율 3개로 앞 단계와 똑같이 나눠(test_size=0.25, random_state=42, stratify=y) RandomForestClassifier를 다시 학습하고 정확도를 출력. 그다음 StratifiedKFold(n_splits=5, shuffle=True, random_state=42)로 두 모델(숫자 5개 / 비율 더함)을 각각 다섯 번 시험해 점수와 평균을 출력하고, 비율을 더한 모델의 feature_importances_를 가로 막대그래프로 그려 줘. 왜 shuffle=True가 필요한지도 설명해 줘.
[조건] Google Colab에서 바로 실행되는 파이썬 코드. 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어. random_state=42. 결과는 print로 “무엇을 출력하는지” 한국어 설명을 붙여 출력. 코드 뒤에 결과를 읽는 법을 세 줄로 설명.
```

**확인할 것**

- 비율을 더한 정확도 1.0 (40마리 모두)
- 다섯 번 시험 평균: 숫자 5개 0.766 → 비율 더함 0.974
- 중요도 1 · 2위: HeightRatio, TailRatio

**도움말** 시험용 40마리에서 100%라도 “완벽한 모델”은 아닙니다. 다섯 번 시험 평균(0.974)을 함께 보고합니다. CSV는 품종 · 크기 순으로 정렬돼 있어 shuffle 없이 나누면 점수가 크게 떨어집니다.

### 6. 회귀 ① ② — 무게 맞히기: 선형 회귀 vs 랜덤 포레스트

```text
[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야.
[데이터] Colab의 파일 올리기 모듈(from google.colab import files → files.upload())로 올린 fish_market.csv. 열은 Species(품종 7가지), Weight(무게 g), Length1 · Length2 · Length3(몸길이 cm, 1 = 꼬리 시작 · 2 = 꼬리 갈라진 곳 · 3 = 꼬리 끝까지), Height(몸 높이 cm), Width(몸 두께 cm). 159줄이고 무게가 0인 줄이 1개 있다.
[요청] 회귀 모델 두 개를 비교해 줘. X = Length2, Height, Width, y = Weight. train_test_split(test_size=0.25, random_state=42). ① LinearRegression ② RandomForestRegressor(random_state=42)를 각각 학습하고, R²와 평균 오차(MAE, g)를 비교표(DataFrame, 소수 셋째 자리)로 보여 줘. 그다음 두 모델의 “실제 무게 vs 예측 무게” 산점도를 나란히 그리고(대각선 점선 0~1700), 선형 회귀가 0g보다 작게 예측한 물고기 수를 출력. R²와 MAE를 중학생도 알 수 있게 설명해 줘.
[조건] Google Colab에서 바로 실행되는 파이썬 코드. 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어. random_state=42. 결과는 print로 “무엇을 출력하는지” 한국어 설명을 붙여 출력. 코드 뒤에 결과를 읽는 법을 세 줄로 설명.
```

**확인할 것**

- 선형 회귀 R² 0.896 · MAE 92.0g
- 랜덤 포레스트 R² 0.953 · MAE 50.2g
- 선형 회귀가 0g보다 작게 예측한 물고기 5마리

**도움말** 회귀는 stratify를 쓰지 않습니다(정답이 숫자라서). 표의 숫자만 보지 말고 그림에서 “마이너스 무게” 같은 이상한 예측을 찾으세요.

### 7. 회귀 ③ — 앱에 넣을 한 줄 공식 (부피로 무게 어림)

```text
[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야.
[데이터] Colab의 파일 올리기 모듈(from google.colab import files → files.upload())로 올린 fish_market.csv. 열은 Species(품종 7가지), Weight(무게 g), Length1 · Length2 · Length3(몸길이 cm, 1 = 꼬리 시작 · 2 = 꼬리 갈라진 곳 · 3 = 꼬리 끝까지), Height(몸 높이 cm), Width(몸 두께 cm). 159줄이고 무게가 0인 줄이 1개 있다.
[요청] 앱에 넣을 수 있는 간단한 공식을 만들고 싶어. Volume = Length2 × Height × Width 열을 만들고, Volume 하나만으로 LinearRegression을 학습해 줘(앞 단계와 같은 test_size=0.25, random_state=42). “무게 ≈ 기울기 × (길이 × 높이 × 두께) + 절편”을 실제 숫자로 출력하고, R²와 MAE도 출력. 랜덤 포레스트 대신 이 공식을 앱에 쓰는 이유를 설명해 줘.
[조건] Google Colab에서 바로 실행되는 파이썬 코드. 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어. random_state=42. 결과는 print로 “무엇을 출력하는지” 한국어 설명을 붙여 출력. 코드 뒤에 결과를 읽는 법을 세 줄로 설명.
```

**확인할 것**

- 무게 ≈ 0.2519 × (길이 × 높이 × 두께) + 13.5
- R² 0.937 · MAE 63.9g — 선형 회귀(0.896)보다 좋고 랜덤 포레스트(0.953)에 가까움

**도움말** 무게는 부피에 비례한다는 상식 하나(길이 × 높이 × 두께)로 직선 모델이 크게 좋아졌습니다. “새 열 만들기”가 모델 바꾸기만큼 힘이 셉니다.

### 8. 분석 결과 대시보드 — 네 그림을 한 장에

```text
[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야.
[데이터] Colab의 파일 올리기 모듈(from google.colab import files → files.upload())로 올린 fish_market.csv. 열은 Species(품종 7가지), Weight(무게 g), Length1 · Length2 · Length3(몸길이 cm, 1 = 꼬리 시작 · 2 = 꼬리 갈라진 곳 · 3 = 꼬리 끝까지), Height(몸 높이 cm), Width(몸 두께 cm). 159줄이고 무게가 0인 줄이 1개 있다.
[요청] 지금까지의 결과로 2×2 대시보드 한 장을 그려 줘(figsize=(13, 10)). ① 품종별 마리 수 막대 ② 비율을 더한 분류 모델의 혼동 행렬(제목에 정확도, colorbar 없이) ③ 실제 vs 예측 무게 — 랜덤 포레스트(초록)와 부피 공식(주황)을 한 그림에, 대각선 점선 ④ 특성 중요도 가로 막대. 제목마다 번호 1~4. plt.savefig("dashboard.png", dpi=150)로 저장하고 files.download("dashboard.png")로 내려받기.
[조건] Google Colab에서 바로 실행되는 파이썬 코드. 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어. random_state=42. 결과는 print로 “무엇을 출력하는지” 한국어 설명을 붙여 출력. 코드 뒤에 결과를 읽는 법을 세 줄로 설명.
```

**확인할 것**

- 네 그림이 겹치지 않음(plt.tight_layout)
- 2번 제목 “accuracy 1.000”, 3번 제목 “R2 forest 0.953”
- dashboard.png가 내 컴퓨터로 내려받아짐

**도움말** 내려받기가 안 되면 왼쪽 📁 파일 탭에서 dashboard.png를 오른쪽 클릭 → 다운로드.

### 9. 새 물고기 예측해 보기

```text
[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야.
[데이터] Colab의 파일 올리기 모듈(from google.colab import files → files.upload())로 올린 fish_market.csv. 열은 Species(품종 7가지), Weight(무게 g), Length1 · Length2 · Length3(몸길이 cm, 1 = 꼬리 시작 · 2 = 꼬리 갈라진 곳 · 3 = 꼬리 끝까지), Height(몸 높이 cm), Width(몸 두께 cm). 159줄이고 무게가 0인 줄이 1개 있다.
[요청] 새 물고기 한 마리를 예측하는 셀을 만들어 줘. Length1=24, Length2=26, Length3=31, Height=12, Width=4.2를 DataFrame 한 줄로 만들고, 비율 세 열을 같은 방법으로 계산. 품종(비율을 더한 분류 모델), 무게(랜덤 포레스트 회귀), 무게(부피 공식)를 각각 출력. 숫자를 바꿔 다시 실행해 보라는 주석을 달아 줘.
[조건] Google Colab에서 바로 실행되는 파이썬 코드. 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어. random_state=42. 결과는 print로 “무엇을 출력하는지” 한국어 설명을 붙여 출력. 코드 뒤에 결과를 읽는 법을 세 줄로 설명.
```

**확인할 것**

- 품종 Bream(도미)
- 무게 — 랜덤 포레스트 290g · 부피 공식 344g (두 모델이 다르게 말할 수 있음)

**도움말** 열 이름과 순서가 학습 때와 똑같아야 합니다. “feature names should match” 오류가 나면 X2.columns 순서로 다시 골라 넣습니다.

### 10. 앱 재료 만들기 — app_data.json

```text
[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야.
[데이터] Colab의 파일 올리기 모듈(from google.colab import files → files.upload())로 올린 fish_market.csv. 열은 Species(품종 7가지), Weight(무게 g), Length1 · Length2 · Length3(몸길이 cm, 1 = 꼬리 시작 · 2 = 꼬리 갈라진 곳 · 3 = 꼬리 끝까지), Height(몸 높이 cm), Width(몸 두께 cm). 159줄이고 무게가 0인 줄이 1개 있다.
[요청] 독립 HTML 앱에 넣을 숫자를 JSON으로 만들어 줘. ① HeightRatio · WidthRatio · TailRatio 세 열을 공부용 데이터로 StandardScaler 학습 ② NearestCentroid로 “표준화한 비율이 가장 가까운 품종 평균” 규칙을 학습하고 시험용 정확도 출력 ③ app_data 딕셔너리: "weight_formula"(k = 부피 공식 기울기, b = 절편, r2, mae_g), "shape_rule"(features, mean = scaler.mean_, scale = scaler.scale_, species = 규칙의 classes_, centers = centroids_, accuracy), "input_range_cm"(Length2 · Height · Width · Length3의 [최소, 최대]), "data"(rows, source). 숫자는 float로 바꾸고 소수 4~5자리로 반올림 ④ json.dumps(indent=2)로 출력 ⑤ app_data.json으로 저장하고 files.download.
[조건] Google Colab에서 바로 실행되는 파이썬 코드. 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어. random_state=42. 결과는 print로 “무엇을 출력하는지” 한국어 설명을 붙여 출력. 코드 뒤에 결과를 읽는 법을 세 줄로 설명.
```

**확인할 것**

- 앱 규칙 정확도 0.925 (40마리 중 37마리)
- "k": 0.25187, "b": 13.48
- "species"에 7개 품종, "centers"에 7줄 × 숫자 3개

**도움말** 랜덤 포레스트(100%)보다 낮은 92.5%지만, 숫자 몇 개만으로 브라우저에서 돌아갑니다. 보고서에 “앱은 단순 규칙을 썼다”고 밝힙니다.

## C. 독립 HTML 앱 — 만든 사람 표시

노트북이 내려 준 `app_data.json` 내용을 [자료] 자리에, 내 정보를 [만든 사람] 자리에 넣어 보냅니다. 받은 코드를 메모장에 붙여 `fish_app.html`로 저장하고 더블클릭하면 열립니다. 예시: `w15_app_example_ko.html`.

```text
[역할] 너는 HTML · CSS · JavaScript로 작은 웹 앱을 만드는 친절한 개발 조교야. 나는 코드를 잘 모르니, 내가 파일 하나만 저장해서 더블클릭하면 바로 열리게 만들어 줘.

[자료] 아래는 내가 Colab에서 만든 app_data.json 내용이야. 이 숫자를 고치지 말고 그대로 써.
(여기에 app_data.json 내용 전체를 붙여 넣기)

[만든 사람] 앱에 표시할 제작자 정보야.
 이름: (내 이름) / 학번: (내 학번) / 학과: (내 학과) / 과목: 파이썬 머신러닝 (기말 프로젝트) / 만든 날: (날짜) / 연락처: (선택, 비워도 됨) / AI 도움: 생성형 AI(앱 코드 초안) · 숫자는 Colab에서 직접 계산

[요청] “물고기 판별기” 독립 HTML 앱을 만들어 줘.
 1. 파일 구조: HTML 파일 하나에 <style>과 <script>를 모두 넣기. 외부 라이브러리 · CDN · 웹 글꼴 · 이미지 파일 · 인터넷 연결 없이 돌아가야 함.
 2. 설정 자리: <script> 맨 위에 두 상수를 둔다.
    const MAKER = { name, id, dept, course, date, contact, aiHelp };  ← 위 [만든 사람] 내용, 바로 위에 “만든 사람 — 이 부분만 고치세요” 주석
    const APP_DATA = { … };  ← app_data.json을 그대로
 3. 만든 사람 표시(다섯 곳 모두):
    ① 머리글 오른쪽에 “만든 사람 · 이름 (학번)” 둥근 배지
    ② “제작자 카드” 상자에 MAKER의 모든 항목을 이름표와 함께 표로 표시(비어 있는 항목은 숨김)
    ③ 바닥글에 “© 연도 이름 · 과목”
    ④ 브라우저 탭 제목을 “물고기 판별기 — 이름”으로, <meta name="author">에도 이름
    ⑤ 인쇄할 때도 배지 · 제작자 카드 · 바닥글이 보이게
    MAKER.name이 비어 있으면 배지를 빨간색으로 “이름을 적어 주세요 — 파일 맨 위 MAKER 자리”이라고 표시. 제작자 정보는 화면에 넣을 때 HTML 특수문자(&, <, >, ")를 바꿔 안전하게 넣기.
 4. 입력: Length2(꼬리 갈라진 곳까지), Length3(꼬리 끝까지), Height, Width — 각각 슬라이더와 숫자 입력란을 짝지어 서로 따라 움직이게. 슬라이더 범위는 APP_DATA.input_range_cm. 예시 물고기 버튼 네 개(도미 33/38.5/14.94/5.2, 강꼬치고기 43/45.8/7.79/5.13, 빙어 11.8/13.1/2.21/1.17, 농어 25.6/27/6.56/4.24). 처음 열면 도미 예시가 들어가 있게.
 5. 품종 예측(“가장 닮은 품종 평균” 규칙):
    ratio = [Height ÷ Length2, Width ÷ Length2, Length3 ÷ Length2]
    z[i] = (ratio[i] − shape_rule.mean[i]) ÷ shape_rule.scale[i]
    품종마다 거리 = √Σ (z[i] − centers[품종][i])², 가장 가까운 품종이 답.
    닮은 정도(%) = exp(−거리²/2)를 모두 더한 값으로 나눈 비율 — 일곱 품종을 큰 순서로 색 막대와 %로 보여 주기.
    품종 이름은 한국어와 영어를 같이: 도미(Bream) · 파르키(Parkki) · 농어(Perch) · 강꼬치고기(Pike) · 로치(Roach) · 빙어(Smelt) · 백어(Whitefish).
 6. 무게 예측: 무게 = k × (Length2 × Height × Width) + b, 0보다 작으면 0. 큰 글씨로 “000 g”, 그 아래 실제 숫자를 넣은 계산식과 “± 평균 오차 g”.
 7. 경고: 입력이 input_range_cm 밖이면 “학습한 물고기의 범위 밖이라 예측을 믿기 어렵습니다”, Length3 ≤ Length2이면 “Length3는 Length2보다 길어야 합니다”를 노란 상자로.
 8. 그림: <canvas>에 “모양 지도” — x축 몸 높이 비율(0.10~0.50), y축 꼬리 비율(1.00~1.20), 일곱 품종의 평균 위치(center × scale + mean으로 되돌린 값)를 색 점 + 이름으로, 내 물고기는 검은 별로. 축 눈금과 축 이름 포함.
 9. “이 앱의 모델” 상자: 품종 규칙의 시험 정확도(shape_rule.accuracy), 무게 공식과 R² · 평균 오차, 데이터 마리 수와 출처, “수업용 예측 도구입니다. 실제 거래 · 판정에 쓰지 마세요.” 문장, [인쇄 · PDF로 저장] 버튼(window.print()).
 10. 디자인: 흰 배경, 파랑 · 청록 강조색, 둥근 카드, 큰 글씨 결과, 휴대폰(폭 760px 이하)에서는 한 줄로 쌓이게. 글꼴은 system-ui. 입력란마다 <label>.

[조건] 파일 이름은 fish_app.html. 코드 전체를 한 덩어리로 끝까지 빠짐없이 줘(“…생략” 금지). 함수 이름은 update, draw처럼 쉬운 영어로, 중요한 줄에는 한국어 주석. 계산은 APP_DATA 숫자만 쓰고 새 숫자를 지어내지 말 것. 마지막에 “내가 확인할 것” 다섯 줄 — 도미 예시를 넣으면 품종 도미, 무게 약 659g이 나오는지 포함.
```

### 앱을 고칠 때 · 막혔을 때

**앱에 내 이름이 안 보일 때**

```text
이 fish_app.html에서 만든 사람 정보가 머리글 배지 · 제작자 카드 · 바닥글 · 탭 제목 · 인쇄 화면 다섯 곳에 모두 나오는지 확인하고, 빠진 곳을 고친 전체 코드를 다시 줘. MAKER 상수만 고치면 다섯 곳이 모두 바뀌게 해 줘.
```

**앱 숫자가 노트북과 다를 때**

```text
도미 예시(33 / 38.5 / 14.94 / 5.2)를 넣으면 노트북에서는 무게 약 659g, 품종 도미가 나와. 앱이 다른 값을 낸다면 계산식을 한 줄씩 점검해서 원인을 쉬운 말로 설명하고, 고친 전체 코드를 다시 줘. APP_DATA 숫자는 바꾸지 마.
```

**Colab 오류가 날 때**

```text
이 오류가 났어. 원인을 쉬운 말로 두세 문장으로 설명하고, 고친 셀 코드를 처음부터 끝까지 다시 줘. 다른 셀은 바꾸지 말고, 바꾼 줄에는 “# 고침” 주석을 달아 줘. (오류 메시지 전체를 붙여 넣기)
```

**숫자가 이 페이지와 다를 때**

```text
내 결과가 기준값과 달라. 기준: 정확도 0.775 → 1.0, 선형 회귀 R² 0.896, 랜덤 포레스트 R² 0.953. 내 코드에서 random_state=42, test_size=0.25, stratify=y(분류만), Weight 0 줄 제거가 모두 들어 있는지 하나씩 확인해 줘. (내 코드와 출력 붙여 넣기)
```

## D. 보고서 · 발표 문장 다듬기

```text
[역할] 너는 대학 기말 프로젝트 보고서를 함께 다듬는 조교야.
[자료] 아래는 내가 Colab에서 직접 실행해 얻은 숫자야. (노트북 마지막 셀의 출력을 그대로 붙여 넣기)
[요청] 이 숫자만 써서 보고서 “분석 결과” 부분을 써 줘. ① 데이터 한 문단(마리 수 · 품종 수 · 정리한 내용) ② 분류 결과 한 문단(숫자 5개 vs 모양 비율 더함, 시험 정확도와 다섯 번 시험 평균을 함께) ③ 회귀 결과 한 문단(선형 · 랜덤 포레스트 · 부피 공식의 R²와 평균 오차, 마이너스 예측 문제) ④ 한계 세 가지(물고기 158마리 · 시험용 40마리, 한 시장의 데이터, 앱은 단순 규칙) ⑤ 발표용 세 줄 요약.
[조건] 내가 준 숫자 말고는 새 숫자를 만들지 말 것. 모르는 내용은 “확인 필요”라고 표시. 문장은 쉬운 한국어로, 한 문장에 한 가지 내용.
```

## E. 제출 전 점검표

- [ ] CSV는 files.upload()로 올려서 읽었다 (인터넷 주소가 아님)
- [ ] Weight 0g 줄을 빼고 158마리로 분석했다
- [ ] 분류: 정확도와 혼동 행렬, 다섯 번 시험 평균을 함께 적었다
- [ ] 회귀: R²와 평균 오차(g)를 모두 적고, 실제 vs 예측 그림을 넣었다
- [ ] 대시보드 그림(dashboard.png)을 보고서에 넣었다
- [ ] 앱 맨 위 MAKER 자리에 이름 · 학번을 적었고, 배지 · 제작자 카드 · 바닥글에 보인다
- [ ] 앱에 도미 예시를 넣으면 노트북과 같은 숫자(도미, 약 659g)가 나온다
- [ ] AI가 쓴 부분과 내가 고친 부분을 보고서에 밝혔다

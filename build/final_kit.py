#!/usr/bin/env python3
# 15층 기말 프로젝트 실습 키트 — Colab 노트북(한국어 · 中文)을 만들고 실제로 실행해 결과를 담는다.
#   python3 build/final_kit.py
# 결과: final_project_kit/w15_final_kit_ko.ipynb · w15_final_kit_zh.ipynb · app_data.json · kit_numbers.json
# Colab의 파일 올리기(google.colab.files.upload)는 여기서는 흉내 모듈로 바꿔 fish_market.csv를 올린 것처럼 실행한다.
import ast, base64, contextlib, io, json, os, shutil, sys, tempfile, types
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KIT = os.path.join(ROOT, 'final_project_kit')
CSV = os.path.join(KIT, 'fish_market.csv')

# ───────────────────────── 셀 (한국어 원본) ─────────────────────────
CELLS = [
('md', '''# 🐟 15층 기말 프로젝트 실습 키트 — Fish Market 분류 · 회귀 · 시각화

**파이썬 머신러닝 연구소 15층 · 기말 점검실**

이 노트북 하나로 기말 프로젝트의 뼈대를 끝까지 따라갑니다. 위에서부터 셀을 하나씩 실행(▶ 또는 Shift + Enter)하세요.

| 순서 | 하는 일 | 쓰는 것 |
|---|---|---|
| 1 | CSV 파일 올리기 | Colab 파일 올리기 모듈 `files.upload()` |
| 2 | 데이터 둘러보기 · 정리하기 | pandas |
| 3 | 데이터를 그림으로 보기 | matplotlib · seaborn |
| 4 | **분류** — 잰 숫자로 품종 맞히기 | 랜덤 포레스트 분류 |
| 5 | **회귀** — 잰 숫자로 무게 맞히기 | 선형 회귀 · 랜덤 포레스트 회귀 |
| 6 | 분석 결과 대시보드 | 그림 4개를 한 장에 |
| 7 | 앱 재료 만들기 | 독립 HTML 앱에 넣을 숫자(app_data.json) |

**준비물:** `fish_market.csv` 파일 하나 (15층 페이지의 키트 표에서 내려받기). 그림 안의 글자는 글꼴 깨짐을 막으려고 영어로 씁니다.'''),
('md', '''## 0. 도구 꺼내기
파이썬에서 쓸 도구(라이브러리)를 불러옵니다. 공구함에서 공구를 꺼내 책상에 올려놓는 단계예요.'''),
('code', '''import pandas as pd                  # 표(데이터프레임)를 다루는 도구
import matplotlib.pyplot as plt      # 그림을 그리는 도구
import seaborn as sns                # 그림을 더 쉽게 그리는 도구
from google.colab import files       # Colab에 파일을 올리고 내려받는 도구

print("도구 준비 완료!")'''),
('md', '''## 1. CSV 파일 올리기 — Colab 파일 올리기 모듈
아래 셀을 실행하면 **[파일 선택]** 버튼이 나타납니다. 내려받아 둔 `fish_market.csv`를 고르세요.
- 올린 파일은 Colab의 임시 폴더에 저장됩니다. 런타임이 끊기면 사라지니, 다시 접속하면 이 셀부터 다시 실행합니다.
- 파일 이름이 달라도 괜찮습니다. 올린 파일 이름을 코드가 알아서 기억합니다.'''),
('code', '''uploaded = files.upload()               # ① 버튼이 나오면 CSV 파일을 고릅니다
file_name = list(uploaded.keys())[0]    # ② 올린 파일의 이름을 기억합니다
df = pd.read_csv(file_name)             # ③ CSV를 표로 읽습니다

print("올린 파일:", file_name)
print("행(물고기 수), 열(항목 수):", df.shape)
df.head()                               # ④ 앞의 다섯 줄만 보기'''),
('md', '''**열 이름 읽는 법** — `Species` 품종 · `Weight` 무게(g) · `Length1` 머리~꼬리 시작(cm) · `Length2` 머리~꼬리 갈라진 곳(cm) · `Length3` 머리~꼬리 끝(cm) · `Height` 몸 높이(cm) · `Width` 몸 두께(cm)

## 2. 데이터 둘러보기
품종마다 몇 마리인지, 숫자 열의 평균·최소·최대가 얼마인지 봅니다.'''),
('code', '''print(df["Species"].value_counts())    # 품종별 마리 수
df.describe().round(1)                 # 숫자 열 요약 (평균 mean, 최소 min, 최대 max …)'''),
('md', '''## 3. 데이터 정리하기
요약표에서 `Weight`의 최솟값(min)이 **0**입니다. 무게가 0g인 물고기는 없으니 잘못 적힌 기록이에요. 이 줄을 뺍니다.'''),
('code', '''print("무게가 0인 기록:", (df["Weight"] == 0).sum(), "줄")
df = df[df["Weight"] > 0]              # 무게가 0보다 큰 줄만 남기기
print("정리한 뒤 행, 열:", df.shape)'''),
('md', '''## 4. 데이터를 그림으로 보기
왼쪽은 품종별 마리 수, 오른쪽은 길이와 무게의 관계입니다. 오른쪽 그림이 곧게 뻗지 않고 **위로 휘는** 것을 기억해 두세요 (회귀에서 다시 나옵니다).'''),
('code', '''fig, ax = plt.subplots(1, 2, figsize=(12, 4))          # 그림 두 개짜리 판

df["Species"].value_counts().plot(kind="bar", ax=ax[0], color="#1e55c8")
ax[0].set_title("Number of fish per species")
ax[0].set_ylabel("count")

sns.scatterplot(data=df, x="Length2", y="Weight", hue="Species", ax=ax[1], s=25)
ax[1].set_title("Longer fish are heavier (and the line bends up)")
ax[1].set_xlabel("Length2 (cm)")
ax[1].set_ylabel("Weight (g)")

plt.tight_layout()
plt.show()'''),
('md', '''## 5. 분류 ① — 잰 숫자 다섯 개로 품종 맞히기
- **분류**는 정답이 **이름(범주)** 인 문제입니다. 여기서는 품종 7가지 중 하나를 맞힙니다.
- 물고기를 **공부용 75%**와 **시험용 25%**로 나눕니다. 모델은 공부용만 보고 배우고, 시험용으로 실력을 잽니다.
- `stratify=y`는 시험용에도 품종이 골고루 들어가게 하는 옵션, `random_state=42`는 누가 돌려도 같은 결과가 나오게 하는 번호입니다.
- 모델은 **랜덤 포레스트** — 질문으로 나누는 나무 여러 그루가 투표하는 모델입니다 (11층).'''),
('code', '''from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

X = df[["Length1", "Length2", "Length3", "Height", "Width"]]   # 문제: 잰 숫자 5개
y = df["Species"]                                               # 정답: 품종

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)          # 공부용 75% / 시험용 25%
print("공부용:", len(X_train), "마리 / 시험용:", len(X_test), "마리")

clf = RandomForestClassifier(random_state=42)   # 나무 100그루짜리 숲
clf.fit(X_train, y_train)                       # 공부하기
pred = clf.predict(X_test)                      # 시험 보기

print("정확도:", accuracy_score(y_test, pred))   # 시험용 중 맞힌 비율'''),
('md', '''### 무엇을 틀렸을까 — 혼동 행렬
행은 **진짜 품종**, 열은 **모델이 말한 품종**입니다. 대각선(왼쪽 위 → 오른쪽 아래)에 숫자가 모일수록 잘 맞힌 거예요. 대각선 밖의 숫자가 틀린 물고기입니다.'''),
('code', '''from sklearn.metrics import ConfusionMatrixDisplay

ConfusionMatrixDisplay.from_predictions(y_test, pred, cmap="Blues", xticks_rotation=45)
plt.title("Rows = real species, columns = predicted")
plt.show()'''),
('md', '''## 6. 분류 ② — 몸 모양 비율 세 개를 더하기
농어 · 로치 · 화이트피시처럼 **크기는 비슷하고 생김새가 다른** 물고기를 헷갈립니다. 12층에서 배운 것처럼 크기를 지운 **모양 숫자**를 만들어 더해 봅니다.
- `HeightRatio` = 몸 높이 ÷ 몸길이 (몸이 높은가, 날씬한가)
- `WidthRatio` = 두께 ÷ 몸길이 (몸이 두툼한가, 납작한가)
- `TailRatio` = 꼬리 끝까지 길이 ÷ 꼬리 갈라진 곳까지 길이 (꼬리가 얼마나 깊게 갈라졌나)'''),
('code', '''df["HeightRatio"] = df["Height"] / df["Length2"]     # 몸 높이 ÷ 몸길이
df["WidthRatio"] = df["Width"] / df["Length2"]       # 두께 ÷ 몸길이
df["TailRatio"] = df["Length3"] / df["Length2"]      # 꼬리 끝 길이 ÷ 갈라진 곳 길이

X2 = df[["Length1", "Length2", "Length3", "Height", "Width",
         "HeightRatio", "WidthRatio", "TailRatio"]]   # 숫자 5개 + 모양 비율 3개
X2_train, X2_test, y_train, y_test = train_test_split(
    X2, y, test_size=0.25, random_state=42, stratify=y)   # 앞과 똑같이 나누기

clf2 = RandomForestClassifier(random_state=42)
clf2.fit(X2_train, y_train)
pred2 = clf2.predict(X2_test)
print("모양 비율을 더한 정확도:", accuracy_score(y_test, pred2))'''),
('md', '''### 한 번 시험으로 믿어도 될까 — 다섯 번 나눠 시험 보기
시험용은 40마리뿐이라, 어떤 물고기가 시험에 걸리느냐에 따라 점수가 흔들립니다. 물고기를 잘 섞어 다섯 묶음으로 나누고, **돌아가며 다섯 번** 시험을 본 뒤 평균을 냅니다 (교차 검증). CSV는 품종 · 크기 순서로 정렬돼 있어서, 섞지 않으면 작은 물고기만으로 시험을 보는 묶음이 생깁니다.'''),
('code', '''from sklearn.model_selection import cross_val_score, StratifiedKFold

five = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)   # 섞은 뒤 다섯 묶음으로 나누기
score5 = cross_val_score(RandomForestClassifier(random_state=42), X, y, cv=five)
score8 = cross_val_score(RandomForestClassifier(random_state=42), X2, y, cv=five)
print("숫자 5개만      — 다섯 번 점수:", score5.round(2), "평균", round(score5.mean(), 3))
print("모양 비율 더함 — 다섯 번 점수:", score8.round(2), "평균", round(score8.mean(), 3))'''),
('md', '''### 모델은 어떤 숫자를 중요하게 봤을까 — 특성 중요도'''),
('code', '''importance = pd.Series(clf2.feature_importances_, index=X2.columns).sort_values()
importance.plot(kind="barh", color="#0f9d8a", figsize=(7, 4))
plt.title("Which numbers helped the forest most?")
plt.xlabel("importance")
plt.show()'''),
('md', '''## 7. 회귀 ① — 길이 · 높이 · 두께로 무게 맞히기 (선형 회귀)
- **회귀**는 정답이 **숫자**인 문제입니다. 여기서는 무게(g)를 맞힙니다.
- 채점은 두 가지: **R²**(1에 가까울수록 잘 맞힘)와 **평균 오차 MAE**(평균 몇 g 틀리나, 작을수록 좋음).'''),
('code', '''from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error

Xr = df[["Length2", "Height", "Width"]]    # 문제: 길이, 높이, 두께
yr = df["Weight"]                          # 정답: 무게(g)

Xr_train, Xr_test, yr_train, yr_test = train_test_split(
    Xr, yr, test_size=0.25, random_state=42)

lin = LinearRegression()
lin.fit(Xr_train, yr_train)
pred_lin = lin.predict(Xr_test)

print("선형 회귀 R²:", round(r2_score(yr_test, pred_lin), 3))
print("선형 회귀 평균 오차(g):", round(mean_absolute_error(yr_test, pred_lin), 1))'''),
('md', '''## 8. 회귀 ② — 랜덤 포레스트 회귀와 비교하기
4단계 그림에서 무게가 길이에 따라 **휘어져** 올라갔지요. 직선만 그리는 선형 회귀는 이 휨을 따라가기 어렵습니다. 나무 숲은 구간마다 다르게 답할 수 있습니다.'''),
('code', '''from sklearn.ensemble import RandomForestRegressor

rf = RandomForestRegressor(random_state=42)
rf.fit(Xr_train, yr_train)
pred_rf = rf.predict(Xr_test)

result = pd.DataFrame({
    "model": ["Linear regression", "Random forest"],
    "R2": [r2_score(yr_test, pred_lin), r2_score(yr_test, pred_rf)],
    "MAE(g)": [mean_absolute_error(yr_test, pred_lin), mean_absolute_error(yr_test, pred_rf)],
}).round(3)
result'''),
('md', '''### 실제 무게 vs 예측 무게
점이 **대각선 점선** 위에 있을수록 잘 맞힌 거예요. 선형 회귀는 작은 물고기를 **마이너스 무게**로 예측하기도 합니다 — 표의 숫자만 보면 놓치는 문제입니다.'''),
('code', '''fig, ax = plt.subplots(1, 2, figsize=(11, 4.5), sharex=True, sharey=True)
for a, p, name in [(ax[0], pred_lin, "Linear regression"), (ax[1], pred_rf, "Random forest")]:
    a.scatter(yr_test, p, color="#1e55c8", s=25)
    a.plot([0, 1700], [0, 1700], "--", color="gray")          # 완벽하게 맞히면 이 선 위
    a.set_title(name)
    a.set_xlabel("real weight (g)")
ax[0].set_ylabel("predicted weight (g)")
plt.tight_layout()
plt.show()

print("선형 회귀가 0g보다 작게 예측한 물고기:", (pred_lin < 0).sum(), "마리")'''),
('md', '''## 9. 회귀 ③ — 앱에 넣을 한 줄 공식: “부피로 무게 어림하기”
랜덤 포레스트는 나무 100그루라 HTML 앱 안에 옮기기 어렵습니다. 그래서 앱에는 **한 줄 공식**을 넣습니다.
물고기를 상자라고 생각하면 무게는 대략 **길이 × 높이 × 두께(부피)**에 비례하겠지요. 이 부피 하나로 직선을 그립니다.'''),
('code', '''df["Volume"] = df["Length2"] * df["Height"] * df["Width"]   # 상자 부피 어림(cm³)

Xv_train, Xv_test, yv_train, yv_test = train_test_split(
    df[["Volume"]], df["Weight"], test_size=0.25, random_state=42)   # 7단계와 같은 물고기로 나뉨

vol = LinearRegression()
vol.fit(Xv_train, yv_train)
pred_vol = vol.predict(Xv_test)

k = vol.coef_[0]          # 기울기
b = vol.intercept_        # 절편
print(f"무게 ≈ {k:.4f} × (길이 × 높이 × 두께) + {b:.1f}")
print("부피 공식 R²:", round(r2_score(yv_test, pred_vol), 3))
print("부피 공식 평균 오차(g):", round(mean_absolute_error(yv_test, pred_vol), 1))'''),
('md', '''## 10. 분석 결과 대시보드 — 그림 네 개를 한 장에
보고서와 발표에 그대로 쓸 한 장짜리 그림입니다. `files.download`로 PNG 파일도 내려받습니다.'''),
('code', '''fig, ax = plt.subplots(2, 2, figsize=(13, 10))

df["Species"].value_counts().plot(kind="bar", ax=ax[0, 0], color="#1e55c8")
ax[0, 0].set_title("1. Data: fish per species")

ConfusionMatrixDisplay.from_predictions(y_test, pred2, cmap="Blues", ax=ax[0, 1],
                                        colorbar=False, xticks_rotation=45)
ax[0, 1].set_title(f"2. Classification: accuracy {accuracy_score(y_test, pred2):.3f}")

ax[1, 0].scatter(yr_test, pred_rf, color="#0f9d8a", s=25, label="Random forest")
ax[1, 0].scatter(yr_test, pred_vol, color="#e8833a", s=25, label="Volume formula")
ax[1, 0].plot([0, 1700], [0, 1700], "--", color="gray")
ax[1, 0].set_xlabel("real weight (g)")
ax[1, 0].set_ylabel("predicted weight (g)")
ax[1, 0].legend()
ax[1, 0].set_title(f"3. Regression: R2 forest {r2_score(yr_test, pred_rf):.3f}")

importance.plot(kind="barh", ax=ax[1, 1], color="#0f9d8a")
ax[1, 1].set_title("4. What the classifier looked at")

plt.tight_layout()
plt.savefig("dashboard.png", dpi=150)      # 그림 파일로 저장
plt.show()
files.download("dashboard.png")             # 내 컴퓨터로 내려받기'''),
('md', '''## 11. 새 물고기 예측해 보기
시장에 새로 들어온 물고기 한 마리를 쟀다고 해 봅시다. 숫자를 바꿔 가며 실행해 보세요.'''),
('code', '''new = pd.DataFrame({"Length1": [24.0], "Length2": [26.0], "Length3": [31.0],
                    "Height": [12.0], "Width": [4.2]})                  # ← 숫자를 바꿔 보세요
new["HeightRatio"] = new["Height"] / new["Length2"]
new["WidthRatio"] = new["Width"] / new["Length2"]
new["TailRatio"] = new["Length3"] / new["Length2"]

print("품종 예측(분류):", clf2.predict(new[X2.columns])[0])
print("무게 예측(랜덤 포레스트 회귀):", round(rf.predict(new[["Length2", "Height", "Width"]])[0]), "g")
volume = new["Length2"][0] * new["Height"][0] * new["Width"][0]
print("무게 예측(부피 공식):", round(k * volume + b), "g")'''),
('md', '''## 12. 앱 재료 만들기 — `app_data.json`
독립 HTML 앱은 파이썬 없이 브라우저만으로 돌아가야 합니다. 그래서 모델 대신 **숫자 몇 개**를 앱에 넣습니다.
- 무게: 9단계의 부피 공식 (기울기 k, 절편 b)
- 품종: “모양 비율 세 개가 가장 닮은 품종 평균”을 고르는 규칙 — 비율을 같은 잣대로 맞추는(표준화) 숫자와, 품종별 평균 위치를 넣습니다.

먼저 이 간단한 규칙이 시험용 물고기를 얼마나 맞히는지 확인하고, 재료를 JSON 파일로 내려받습니다.'''),
('code', '''from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestCentroid
import json

ratios = ["HeightRatio", "WidthRatio", "TailRatio"]
scaler = StandardScaler().fit(X2_train[ratios])                       # 비율 세 개의 잣대 맞추기
rule = NearestCentroid().fit(scaler.transform(X2_train[ratios]), y_train)   # 품종별 평균 위치
rule_pred = rule.predict(scaler.transform(X2_test[ratios]))
print("앱 규칙(가장 닮은 품종 평균) 정확도:", accuracy_score(y_test, rule_pred))

app_data = {
    "weight_formula": {"k": round(float(k), 5), "b": round(float(b), 2),
                       "r2": round(float(r2_score(yv_test, pred_vol)), 3),
                       "mae_g": round(float(mean_absolute_error(yv_test, pred_vol)), 1)},
    "shape_rule": {"features": ratios,
                   "mean": [round(float(v), 5) for v in scaler.mean_],
                   "scale": [round(float(v), 5) for v in scaler.scale_],
                   "species": list(rule.classes_),
                   "centers": [[round(float(v), 4) for v in row] for row in rule.centroids_],
                   "accuracy": round(float(accuracy_score(y_test, rule_pred)), 3)},
    "input_range_cm": {c: [float(df[c].min()), float(df[c].max())] for c in ["Length2", "Height", "Width", "Length3"]},
    "data": {"rows": int(len(df)), "source": "Fish Market (Kaggle), weight 0 g row removed"},
}
print(json.dumps(app_data, indent=2, ensure_ascii=False))
with open("app_data.json", "w", encoding="utf-8") as f:
    json.dump(app_data, f, indent=2, ensure_ascii=False)
files.download("app_data.json")'''),
('md', '''## 13. 마무리 — 보고서에 옮길 숫자 한 번에 보기'''),
('code', '''print("데이터:", len(df), "마리 ·", df["Species"].nunique(), "품종")
print("분류 정확도 — 숫자 5개:", accuracy_score(y_test, pred), "→ 모양 비율 더함:", accuracy_score(y_test, pred2))
print("분류 다섯 번 시험 평균 — 숫자 5개:", round(score5.mean(), 3), "→ 모양 비율 더함:", round(score8.mean(), 3))
print("회귀 R² — 선형:", round(r2_score(yr_test, pred_lin), 3),
      "· 랜덤 포레스트:", round(r2_score(yr_test, pred_rf), 3),
      "· 부피 공식:", round(r2_score(yv_test, pred_vol), 3))
print("회귀 평균 오차(g) — 선형:", round(mean_absolute_error(yr_test, pred_lin), 1),
      "· 랜덤 포레스트:", round(mean_absolute_error(yr_test, pred_rf), 1),
      "· 부피 공식:", round(mean_absolute_error(yv_test, pred_vol), 1))'''),
('md', '''### 다음 할 일
1. 내려받은 `dashboard.png`는 보고서·발표 자료에 넣습니다.
2. 내려받은 `app_data.json`을 열어 내용을 복사하고, 15층 페이지의 **앱 만들기 프롬프트**에 붙여 생성형 AI에게 독립 HTML 앱을 만들어 달라고 합니다. 앱 맨 위 설정 자리에 **만든 사람 정보**를 적어 넣으세요.
3. AI가 쓴 코드라도 **실행해서 나온 숫자만** 믿습니다. 숫자가 이 노트북과 다르면 프롬프트의 조건(random_state=42, test_size=0.25, stratify)을 다시 확인하세요.'''),
]

# ───────────────────────── 중국어판 ─────────────────────────
ZH_MD = [
'''# 🐟 15楼期末项目实践工具包 — Fish Market 分类 · 回归 · 可视化

**Python机器学习研究所 15楼 · 期末检查室**

用这一个笔记本，把期末项目的骨架从头走到尾。请从上往下逐个运行单元格（▶ 或 Shift + Enter）。

| 顺序 | 做什么 | 用什么 |
|---|---|---|
| 1 | 上传 CSV 文件 | Colab 文件上传模块 `files.upload()` |
| 2 | 浏览 · 整理数据 | pandas |
| 3 | 用图看数据 | matplotlib · seaborn |
| 4 | **分类** — 用测量的数字猜品种 | 随机森林分类 |
| 5 | **回归** — 用测量的数字猜重量 | 线性回归 · 随机森林回归 |
| 6 | 分析结果仪表盘 | 四张图放在一页 |
| 7 | 制作应用材料 | 放进独立 HTML 应用的数字（app_data.json） |

**准备物：** 一个 `fish_market.csv` 文件（在15楼页面的工具包表格中下载）。为防止字体乱码，图中的文字用英文。''',
'''## 0. 拿出工具
调用 Python 要用的工具（库）。就像从工具箱里拿出工具放到桌上。''',
'''## 1. 上传 CSV 文件 — Colab 文件上传模块
运行下面的单元格，会出现 **[选择文件]** 按钮。请选择下载好的 `fish_market.csv`。
- 上传的文件保存在 Colab 的临时文件夹里。运行时断开就会消失，重新连接后从这个单元格开始重新运行。
- 文件名不同也没关系。代码会自动记住上传的文件名。''',
'''**列名的读法** — `Species` 品种 · `Weight` 重量(g) · `Length1` 头~尾鳍起点(cm) · `Length2` 头~尾鳍分叉处(cm) · `Length3` 头~尾鳍末端(cm) · `Height` 身体高度(cm) · `Width` 身体厚度(cm)

## 2. 浏览数据
看看每个品种有几条，数字列的平均·最小·最大是多少。''',
'''## 3. 整理数据
在汇总表中，`Weight` 的最小值（min）是 **0**。没有 0g 的鱼，所以是写错的记录。把这一行去掉。''',
'''## 4. 用图看数据
左边是每个品种的条数，右边是长度和重量的关系。请记住右图不是直线，而是**向上弯**（回归部分还会提到）。''',
'''## 5. 分类 ① — 用五个测量数字猜品种
- **分类**是答案为**名字（类别）**的问题。这里从 7 个品种中猜一个。
- 把鱼分成**学习用 75%**和**考试用 25%**。模型只看学习用的来学，用考试用的测实力。
- `stratify=y` 让考试用的鱼里各品种也分布均匀，`random_state=42` 是让谁运行都得到同样结果的编号。
- 模型是**随机森林** — 用问题划分的很多棵树来投票的模型（11楼）。''',
'''### 错在哪里 — 混淆矩阵
行是**真正的品种**，列是**模型说的品种**。数字越集中在对角线（左上 → 右下）越好。对角线以外的数字就是猜错的鱼。''',
'''## 6. 分类 ② — 加上三个体型比例
模型会把鲈鱼 · 拟鲤 · 白鲑这种**大小相近、样子不同**的鱼搞混。像12楼学的那样，做出去掉大小的**形状数字**加进去。
- `HeightRatio` = 身体高度 ÷ 体长（身体高还是细长）
- `WidthRatio` = 厚度 ÷ 体长（身体厚还是扁）
- `TailRatio` = 到尾鳍末端的长度 ÷ 到尾鳍分叉处的长度（尾巴分叉有多深）''',
'''### 考一次就能相信吗 — 分五次考试
考试用的鱼只有 40 条，哪些鱼被抽到考试里，分数就会摇摆。把鱼充分打乱后分成五份，**轮流考五次**再求平均（交叉验证）。CSV 是按品种 · 大小顺序排好的，不打乱的话，会出现只用小鱼考试的那一份。''',
'''### 模型看重哪些数字 — 特征重要性''',
'''## 7. 回归 ① — 用长度 · 高度 · 厚度猜重量（线性回归）
- **回归**是答案为**数字**的问题。这里猜重量（g）。
- 评分有两种：**R²**（越接近 1 越准）和**平均误差 MAE**（平均错多少 g，越小越好）。''',
'''## 8. 回归 ② — 和随机森林回归比较
在第4步的图里，重量随长度**弯着**往上走。只会画直线的线性回归很难跟上这个弯。树林可以在每个区间给出不同的答案。''',
'''### 实际重量 vs 预测重量
点越靠近**对角虚线**越准。线性回归有时会把小鱼预测成**负的重量** — 只看表中数字会漏掉这个问题。''',
'''## 9. 回归 ③ — 放进应用的一行公式：“用体积估算重量”
随机森林有 100 棵树，很难搬进 HTML 应用。所以应用里放**一行公式**。
把鱼想成一个盒子，重量大概与**长度 × 高度 × 厚度（体积）**成正比。用这一个体积画一条直线。''',
'''## 10. 分析结果仪表盘 — 四张图放在一页
可以直接用于报告和发表的一页图。也用 `files.download` 下载 PNG 文件。''',
'''## 11. 预测一条新鱼
假设量了一条新进市场的鱼。改改数字再运行看看。''',
'''## 12. 制作应用材料 — `app_data.json`
独立 HTML 应用必须不用 Python、只靠浏览器运行。所以不放模型，而是放**几个数字**。
- 重量：第9步的体积公式（斜率 k、截距 b）
- 品种：选出“三个形状比例最像的品种平均”的规则 — 放入把比例调到同一把尺子（标准化）的数字和各品种的平均位置。

先确认这个简单规则能猜中多少考试用的鱼，再把材料下载成 JSON 文件。''',
'''## 13. 收尾 — 一次看齐要写进报告的数字''',
'''### 下一步
1. 下载的 `dashboard.png` 放进报告和发表资料。
2. 打开下载的 `app_data.json` 复制内容，贴到15楼页面的**应用制作提示词**里，请生成式 AI 做出独立 HTML 应用。在应用最上面的设置栏里填写**制作者信息**。
3. 即使是 AI 写的代码，也**只相信运行出来的数字**。数字和这个笔记本不同时，请再检查提示词的条件（random_state=42、test_size=0.25、stratify）。''',
]
ZH_CODE = [  # 코드 안 한국어 → 중국어 (긴 것부터)
('# 표(데이터프레임)를 다루는 도구', '# 处理表格（数据框）的工具'), ('# 그림을 그리는 도구', '# 画图的工具'),
('# 그림을 더 쉽게 그리는 도구', '# 更方便画图的工具'), ('# Colab에 파일을 올리고 내려받는 도구', '# 在 Colab 上传和下载文件的工具'),
('"도구 준비 완료!"', '"工具准备完毕！"'),
('# ① 버튼이 나오면 CSV 파일을 고릅니다', '# ① 出现按钮后选择 CSV 文件'), ('# ② 올린 파일의 이름을 기억합니다', '# ② 记住上传的文件名'),
('# ③ CSV를 표로 읽습니다', '# ③ 把 CSV 读成表格'), ('"올린 파일:"', '"上传的文件:"'), ('"행(물고기 수), 열(항목 수):"', '"行（鱼的条数）, 列（项目数）:"'),
('# ④ 앞의 다섯 줄만 보기', '# ④ 只看前五行'), ('# 품종별 마리 수', '# 每个品种的条数'),
('# 숫자 열 요약 (평균 mean, 최소 min, 최대 max …)', '# 数字列汇总（平均 mean、最小 min、最大 max …）'),
('"무게가 0인 기록:"', '"重量为 0 的记录:"'), ('"줄"', '"行"'), ('# 무게가 0보다 큰 줄만 남기기', '# 只留下重量大于 0 的行'), ('"정리한 뒤 행, 열:"', '"整理后 行, 列:"'),
('# 그림 두 개짜리 판', '# 两个子图的画板'),
('# 문제: 잰 숫자 5개', '# 问题：测量的 5 个数字'), ('# 정답: 품종', '# 答案：品种'), ('# 공부용 75% / 시험용 25%', '# 学习用 75% / 考试用 25%'),
('"공부용:"', '"学习用:"'), ('"마리 / 시험용:"', '"条 / 考试用:"'), ('"마리"', '"条"'),
('# 나무 100그루짜리 숲', '# 100 棵树的森林'), ('# 공부하기', '# 学习'), ('# 시험 보기', '# 考试'), ('"정확도:"', '"准确率:"'), ('# 시험용 중 맞힌 비율', '# 考试用中猜对的比例'),
('# 몸 높이 ÷ 몸길이', '# 身体高度 ÷ 体长'), ('# 두께 ÷ 몸길이', '# 厚度 ÷ 体长'), ('# 꼬리 끝 길이 ÷ 갈라진 곳 길이', '# 尾鳍末端长度 ÷ 分叉处长度'),
('# 숫자 5개 + 모양 비율 3개', '# 5 个数字 + 3 个形状比例'), ('# 앞과 똑같이 나누기', '# 和前面一样划分'), ('"모양 비율을 더한 정확도:"', '"加上形状比例后的准确率:"'),
('"숫자 5개만      — 다섯 번 점수:"', '"只用 5 个数字   — 五次分数:"'), ('"모양 비율 더함 — 다섯 번 점수:"', '"加上形状比例 — 五次分数:"'), ('"평균"', '"平均"'),
('# 섞은 뒤 다섯 묶음으로 나누기', '# 打乱后分成五份'), ('# 문제: 길이, 높이, 두께', '# 问题：长度、高度、厚度'), ('# 정답: 무게(g)', '# 答案：重量(g)'),
('"선형 회귀 R²:"', '"线性回归 R²:"'), ('"선형 회귀 평균 오차(g):"', '"线性回归平均误差(g):"'),
('# 완벽하게 맞히면 이 선 위', '# 完全猜对就在这条线上'), ('"선형 회귀가 0g보다 작게 예측한 물고기:"', '"线性回归预测小于 0g 的鱼:"'),
('# 상자 부피 어림(cm³)', '# 盒子体积估算(cm³)'), ('# 7단계와 같은 물고기로 나뉨', '# 与第7步分到同样的鱼'), ('# 기울기', '# 斜率'), ('# 절편', '# 截距'),
('f"무게 ≈ {k:.4f} × (길이 × 높이 × 두께) + {b:.1f}"', 'f"重量 ≈ {k:.4f} × (长度 × 高度 × 厚度) + {b:.1f}"'),
('"부피 공식 R²:"', '"体积公式 R²:"'), ('"부피 공식 평균 오차(g):"', '"体积公式平均误差(g):"'),
('# 그림 파일로 저장', '# 保存成图片文件'), ('# 내 컴퓨터로 내려받기', '# 下载到我的电脑'),
('# ← 숫자를 바꿔 보세요', '# ← 改改数字看看'), ('"품종 예측(분류):"', '"品种预测（分类）:"'), ('"무게 예측(랜덤 포레스트 회귀):"', '"重量预测（随机森林回归）:"'), ('"무게 예측(부피 공식):"', '"重量预测（体积公式）:"'),
('# 비율 세 개의 잣대 맞추기', '# 统一三个比例的尺子'), ('# 품종별 평균 위치', '# 各品种的平均位置'), ('"앱 규칙(가장 닮은 품종 평균) 정확도:"', '"应用规则（最像的品种平均）准确率:"'),
('"데이터:"', '"数据:"'), ('"마리 ·"', '"条 ·"'), ('"품종"', '"个品种"'),
('"분류 정확도 — 숫자 5개:"', '"分类准确率 — 5 个数字:"'), ('"→ 모양 비율 더함:"', '"→ 加上形状比例:"'),
('"분류 다섯 번 시험 평균 — 숫자 5개:"', '"分类五次考试平均 — 5 个数字:"'),
('"회귀 R² — 선형:"', '"回归 R² — 线性:"'), ('"· 랜덤 포레스트:"', '"· 随机森林:"'), ('"· 부피 공식:"', '"· 体积公式:"'),
('"회귀 평균 오차(g) — 선형:"', '"回归平均误差(g) — 线性:"'),
]


def zh_cells():
    out, mi = [], 0
    for kind, src in CELLS:
        if kind == 'md':
            out.append(('md', ZH_MD[mi])); mi += 1
        else:
            for a, b in sorted(ZH_CODE, key=lambda p: -len(p[0])): src = src.replace(a, b)
            out.append(('code', src))
    assert mi == len(ZH_MD), (mi, len(ZH_MD))
    return out


# ───────────────────────── 실행기 ─────────────────────────
def fake_colab(workdir, log):
    m = types.ModuleType('google.colab'); f = types.ModuleType('google.colab.files')
    def upload():
        shutil.copy(CSV, os.path.join(workdir, 'fish_market.csv'))
        size = os.path.getsize(CSV) / 1024
        print('fish_market.csv(text/csv) - %d bytes, last modified: 2026-12-10 - 100%% done' % os.path.getsize(CSV))
        print('Saving fish_market.csv to fish_market.csv')
        return {'fish_market.csv': open(CSV, 'rb').read()}
    def download(name):
        log.append(name)
    f.upload, f.download = upload, download
    m.files = f; g = types.ModuleType('google'); g.colab = m
    sys.modules['google'] = g; sys.modules['google.colab'] = m; sys.modules['google.colab.files'] = f


def run(cells):
    work = tempfile.mkdtemp(); old = os.getcwd(); os.chdir(work)
    dl = []; fake_colab(work, dl)
    ns = {}; nb_cells = []; n = 0; figs = []
    real_show = plt.show
    for kind, src in cells:
        if kind == 'md':
            nb_cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': src.splitlines(True)}); continue
        n += 1; outs = []; shown = []
        def show(*a, **k):
            for num in plt.get_fignums():
                fig = plt.figure(num); b = io.BytesIO(); fig.savefig(b, format='png', dpi=80, bbox_inches='tight'); shown.append(b.getvalue())
            plt.close('all')
        plt.show = show
        tree = ast.parse(src); last = None
        if tree.body and isinstance(tree.body[-1], ast.Expr):
            last = ast.Expression(tree.body.pop().value)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            exec(compile(tree, '<cell>', 'exec'), ns)
            val = eval(compile(last, '<cell>', 'eval'), ns) if last else None
        if plt.get_fignums(): show()
        text = buf.getvalue()
        if text: outs.append({'output_type': 'stream', 'name': 'stdout', 'text': text.splitlines(True)})
        for png in shown:
            outs.append({'output_type': 'display_data', 'metadata': {}, 'data': {'image/png': base64.b64encode(png).decode(), 'text/plain': ['<Figure>']}})
            figs.append(png)
        if val is not None:
            data = {'text/plain': repr(val).splitlines(True)}
            if hasattr(val, 'to_html'): data['text/html'] = val.to_html().splitlines(True)
            outs.append({'output_type': 'execute_result', 'execution_count': n, 'metadata': {}, 'data': data})
        nb_cells.append({'cell_type': 'code', 'execution_count': n, 'metadata': {}, 'outputs': outs, 'source': src.splitlines(True)})
    plt.show = real_show
    app = json.load(open('app_data.json', encoding='utf-8')) if os.path.exists('app_data.json') else None
    dash = open('dashboard.png', 'rb').read() if os.path.exists('dashboard.png') else None
    os.chdir(old)
    return nb_cells, ns, app, dash, figs


def save_nb(cells, path):
    nb = {'cells': cells, 'metadata': {'colab': {'provenance': []}, 'kernelspec': {'display_name': 'Python 3', 'name': 'python3'},
          'language_info': {'name': 'python'}}, 'nbformat': 4, 'nbformat_minor': 0}
    json.dump(nb, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def main():
    os.makedirs(KIT, exist_ok=True)
    if not os.path.exists(CSV): shutil.copy(os.path.join(ROOT, 'data', 'fishmarket_practice.csv'), CSV)
    ko, ns, app, dash, figs = run(CELLS)
    save_nb(ko, os.path.join(KIT, 'w15_final_kit_ko.ipynb'))
    zh, _, _, _, _ = run(zh_cells())
    save_nb(zh, os.path.join(KIT, 'w15_final_kit_zh.ipynb'))
    json.dump(app, open(os.path.join(KIT, 'app_data.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    os.makedirs(os.path.join(ROOT, 'assets', 'img', 'kit'), exist_ok=True)
    from PIL import Image
    Image.open(io.BytesIO(dash)).convert('RGB').save(os.path.join(ROOT, 'assets', 'img', 'kit', 'w15_dashboard.webp'), 'WEBP', quality=85)
    from sklearn.metrics import accuracy_score, r2_score, mean_absolute_error
    num = {
        'rows': int(len(ns['df'])), 'species': int(ns['df']['Species'].nunique()),
        'train': int(len(ns['X_train'])), 'test': int(len(ns['X_test'])),
        'acc5': float(accuracy_score(ns['y_test'], ns['pred'])), 'acc8': float(accuracy_score(ns['y_test'], ns['pred2'])),
        'cv5': [round(float(v), 2) for v in ns['score5']], 'cv5_mean': round(float(ns['score5'].mean()), 3),
        'cv8': [round(float(v), 2) for v in ns['score8']], 'cv8_mean': round(float(ns['score8'].mean()), 3),
        'r2_lin': round(float(r2_score(ns['yr_test'], ns['pred_lin'])), 3), 'mae_lin': round(float(mean_absolute_error(ns['yr_test'], ns['pred_lin'])), 1),
        'r2_rf': round(float(r2_score(ns['yr_test'], ns['pred_rf'])), 3), 'mae_rf': round(float(mean_absolute_error(ns['yr_test'], ns['pred_rf'])), 1),
        'neg_lin': int((ns['pred_lin'] < 0).sum()),
        'k': round(float(ns['k']), 4), 'b': round(float(ns['b']), 1),
        'r2_vol': app['weight_formula']['r2'], 'mae_vol': app['weight_formula']['mae_g'], 'rule_acc': app['shape_rule']['accuracy'],
        'new_species': str(ns['clf2'].predict(ns['new'][ns['X2'].columns])[0]),
        'new_rf': int(round(ns['rf'].predict(ns['new'][['Length2', 'Height', 'Width']])[0])),
        'new_vol': int(round(ns['k'] * ns['volume'] + ns['b'])),
        'top_feat': list(ns['importance'].sort_values(ascending=False).index[:3]),
    }
    json.dump(num, open(os.path.join(KIT, 'kit_numbers.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(num, ensure_ascii=False))


if __name__ == '__main__':
    main()

# 15층 키트 — 교수자용 상세판 프롬프트 (한국어 · 中文). 학생용은 kit_prompts.py
# w15.py(페이지) · build/final_kit_docs.py(프롬프트북 .md)가 함께 쓴다. 숫자는 final_project_kit/kit_numbers.json(실제 실행값).

COND = {
'ko': '[조건] Google Colab에서 바로 실행되는 파이썬 코드. 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어. random_state=42. 결과는 print로 “무엇을 출력하는지” 한국어 설명을 붙여 출력. 코드 뒤에 결과를 읽는 법을 세 줄로 설명.',
'zh': '[条件] 能在 Google Colab 中直接运行的 Python 代码。面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文。random_state=42。用 print 输出结果时加上“输出的是什么”的中文说明。代码后面用三行说明怎么读结果。',
}
ROLE = {'ko': '[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야.',
        'zh': '[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。'}
DATA = {'ko': '[데이터] Colab의 파일 올리기 모듈(from google.colab import files → files.upload())로 올린 fish_market.csv. 열은 Species(품종 7가지), Weight(무게 g), Length1 · Length2 · Length3(몸길이 cm, 1 = 꼬리 시작 · 2 = 꼬리 갈라진 곳 · 3 = 꼬리 끝까지), Height(몸 높이 cm), Width(몸 두께 cm). 159줄이고 무게가 0인 줄이 1개 있다.',
        'zh': '[数据] 用 Colab 的文件上传模块（from google.colab import files → files.upload()）上传的 fish_market.csv。列为 Species（7 个品种）、Weight（重量 g）、Length1 · Length2 · Length3（体长 cm，1 = 尾鳍起点 · 2 = 尾鳍分叉处 · 3 = 尾鳍末端）、Height（身体高度 cm）、Width（身体厚度 cm）。共 159 行，其中有 1 行重量为 0。'}

# 한 번에 전체 — 풀 버전
FULL = {
'ko': '''[역할] 너는 파이썬을 처음 배우는 대학생을 돕는 친절한 데이터 분석 조교야. 나는 코드를 거의 모르고, 네가 준 코드를 Google Colab에 셀마다 붙여 넣어 실행할 거야.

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

[조건] 초보자용: def · class · lambda를 쓰지 말고 위에서 아래로 한 줄씩 읽히게, 한 줄에 한 가지 일만, 모든 줄 끝에 쉬운 한국어 주석. 변수 이름은 df, X, y, clf, rf처럼 짧은 영어. 그림 안 글자(제목 · 축 · 범례)는 영어로(한글 글꼴 깨짐 방지). 모든 무작위에 random_state=42. 셀 사이에서 변수를 이어 쓰니 셀 순서를 바꾸지 말 것. 외부 인터넷 주소에서 데이터를 읽지 말고 반드시 files.upload()로 올린 파일만 쓸 것. 마지막에 “내가 확인할 숫자” 목록을 셀 번호와 함께 정리해 줘.''',
'zh': '''[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。我几乎不懂代码，会把你给的代码逐个单元格粘贴到 Google Colab 中运行。

[数据] 用 Colab 的文件上传模块（from google.colab import files → files.upload()）上传的 fish_market.csv。列为 Species（7 个品种：Bream, Parkki, Perch, Pike, Roach, Smelt, Whitefish）、Weight（重量 g）、Length1 · Length2 · Length3（体长 cm，1 = 尾鳍起点 · 2 = 尾鳍分叉处 · 3 = 尾鳍末端）、Height（身体高度 cm）、Width（身体厚度 cm）。共 159 行，其中有 1 行重量为 0 的错误记录。

[请求] 请按“单元格 1、单元格 2、…”的顺序做出期末项目用的 Colab 笔记本。每个单元格先用 Markdown 以两三句话简单说明“这个单元格做什么”，再给代码。
 单元格 1. 调用工具：pandas、matplotlib、seaborn、google.colab 的 files。
 单元格 2. 上传 CSV：uploaded = files.upload() → 用 list(uploaded.keys())[0] 取出上传的文件名，用 pd.read_csv 读取 → 输出文件名和行·列数 → df.head()。
 单元格 3. 浏览：每个品种的条数（value_counts）和数字列汇总（describe，保留一位小数）。
 单元格 4. 整理：输出 Weight 为 0 的行数并去掉这些行 → 输出整理后的行·列数。
 单元格 5. 数据图：一张图两个子图 — 左边每个品种条数的柱状图，右边 Length2 和 Weight 的散点图（按品种着色，seaborn）。
 单元格 6. 分类 ①：X = Length1, Length2, Length3, Height, Width / y = Species。train_test_split(test_size=0.25, random_state=42, stratify=y)。用 RandomForestClassifier(random_state=42) 学习，输出考试用准确率。也输出学习用 · 考试用的条数。
 单元格 7. 混淆矩阵：ConfusionMatrixDisplay.from_predictions(cmap="Blues", xticks_rotation=45)。
 单元格 8. 分类 ②：新建三个形状比例列 — HeightRatio = Height / Length2，WidthRatio = Width / Length2，TailRatio = Length3 / Length2。用 5 个数字 + 3 个比例，和单元格 6 同样划分后重新学习并输出准确率。
 单元格 9. 交叉验证：用 StratifiedKFold(n_splits=5, shuffle=True, random_state=42) 分别对 5 个数字的模型和加上比例的模型考五次，输出五个分数和平均。
 单元格 10. 特征重要性：把单元格 8 模型的 feature_importances_ 画成横向柱状图。
 单元格 11. 回归 ①：X = Length2, Height, Width / y = Weight。train_test_split(test_size=0.25, random_state=42)。用 LinearRegression 输出 R² 和平均误差（MAE，g）。
 单元格 12. 回归 ②：用 RandomForestRegressor(random_state=42) 学习同样的数据，把它和线性回归的 R² · MAE 做成对比表（DataFrame）显示。
 单元格 13. 实际 vs 预测图：两个模型并排，包含对角虚线（0~1700）。也输出线性回归预测小于 0g 的鱼的条数。
 单元格 14. 应用用的一行公式：新建 Volume = Length2 × Height × Width 列，只用 Volume 做 LinearRegression（与单元格 11 同样划分）。用数字输出“重量 ≈ 斜率 × (长度 × 高度 × 厚度) + 截距”，并输出 R² · MAE。
 单元格 15. 分析结果仪表盘：2×2 一张图 — ① 每个品种的条数 ② 单元格 8 模型的混淆矩阵（标题写准确率）③ 实际 vs 预测（用颜色区分随机森林和体积公式，含对角虚线）④ 特征重要性。保存为 dashboard.png（dpi=150）并用 files.download 下载。
 单元格 16. 预测新鱼：输出 Length1=24、Length2=26、Length3=31、Height=12、Width=4.2 的鱼的品种（单元格 8 模型）和重量（随机森林回归、体积公式）。用注释提示可以改数字试试。
 单元格 17. 应用材料：用 StandardScaler 把 HeightRatio · WidthRatio · TailRatio 标准化，用 NearestCentroid 在学习用数据上学习“最像的品种平均”规则，输出考试用准确率。然后做出 app_data = {"weight_formula": {k, b, r2, mae_g}, "shape_rule": {features, mean, scale, species, centers, accuracy}, "input_range_cm": {Length2, Height, Width, Length3 的 [最小, 最大]}, "data": {rows, source}}，整齐地输出，并保存 · 下载为 app_data.json。
 单元格 18. 收尾：一次输出要写进报告的数字（数据条数 · 品种数、两个分类准确率、两个交叉验证平均、三个回归 R²、三个 MAE）。

[条件] 面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y、clf、rf 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文（防止中文字体乱码）。所有随机的地方都用 random_state=42。单元格之间会接着使用变量，所以不要改变单元格顺序。不要从外部网址读取数据，必须只用 files.upload() 上传的文件。最后把“我要确认的数字”连同单元格编号整理成清单。''',
}

# 단계별 프롬프트 — (id, 단계, 제목, 이번 [요청], 확인할 것, 도움말)
STEPS = [
dict(id='p1', stage={'ko': '준비', 'zh': '准备'},
 title={'ko': '1. CSV 파일 올리고 읽기 — 파일 올리기 모듈', 'zh': '1. 上传并读取 CSV 文件 — 文件上传模块'},
 req={'ko': '[요청] Colab의 파일 올리기 모듈로 CSV를 올리는 코드를 줘. ① 필요한 도구(pandas, matplotlib, seaborn, google.colab의 files) 불러오기 ② uploaded = files.upload()로 파일 고르기 ③ 올린 파일 이름을 list(uploaded.keys())[0]으로 꺼내기 ④ pd.read_csv로 읽기 ⑤ 파일 이름, 행 · 열 수 출력 ⑥ df.head()로 앞 다섯 줄 보기. 파일 고르는 버튼이 나오는 것과, 런타임이 끊기면 파일이 사라져 다시 올려야 한다는 것도 설명해 줘.',
      'zh': '[请求] 给我用 Colab 文件上传模块上传 CSV 的代码。① 调用需要的工具（pandas、matplotlib、seaborn、google.colab 的 files）② 用 uploaded = files.upload() 选择文件 ③ 用 list(uploaded.keys())[0] 取出上传的文件名 ④ 用 pd.read_csv 读取 ⑤ 输出文件名和行 · 列数 ⑥ 用 df.head() 看前五行。也请说明会出现选择文件的按钮，以及运行时断开后文件会消失、需要重新上传。'},
 check={'ko': ['[파일 선택] 버튼이 나오고, 고른 뒤 “Saving fish_market.csv to fish_market.csv”가 보임', '행, 열 = (159, 7)', '앞 다섯 줄이 모두 Bream(도미)'],
        'zh': ['出现 [选择文件] 按钮，选择后看到 “Saving fish_market.csv to fish_market.csv”', '行, 列 = (159, 7)', '前五行都是 Bream（鲷鱼）']},
 tip={'ko': '버튼이 안 보이면 브라우저의 팝업 · 서드파티 쿠키 차단 때문일 수 있습니다. 크롬에서 다시 실행하거나, 왼쪽 📁 파일 탭에 끌어다 놓은 뒤 pd.read_csv("fish_market.csv")로 읽어도 됩니다.',
      'zh': '看不到按钮时，可能是浏览器屏蔽了弹窗 · 第三方 Cookie。请在 Chrome 中重新运行，或把文件拖到左边 📁 文件栏后用 pd.read_csv("fish_market.csv") 读取。'}),
dict(id='p2', stage={'ko': '준비', 'zh': '准备'},
 title={'ko': '2. 둘러보고 정리하기', 'zh': '2. 浏览并整理'},
 req={'ko': '[요청] 방금 읽은 df로 ① 품종별 마리 수(value_counts) ② 숫자 열 요약(describe, 소수 첫째 자리) ③ Weight가 0인 줄이 몇 개인지 출력하고 그 줄을 빼기 ④ 정리한 뒤 행 · 열 수 출력. 요약표의 mean · min · max가 무슨 뜻인지 한 줄씩 설명해 줘.',
      'zh': '[请求] 用刚读取的 df ① 输出每个品种的条数（value_counts）② 数字列汇总（describe，保留一位小数）③ 输出 Weight 为 0 的行有几行并去掉这些行 ④ 输出整理后的行 · 列数。请用一行一句说明汇总表里 mean · min · max 是什么意思。'},
 check={'ko': ['Perch 56 · Bream 35 · Roach 20 · Pike 17 · Smelt 14 · Parkki 11 · Whitefish 6', 'Weight의 min이 0.0', '무게가 0인 기록 1줄 → 정리 뒤 (158, 7)'],
        'zh': ['Perch 56 · Bream 35 · Roach 20 · Pike 17 · Smelt 14 · Parkki 11 · Whitefish 6', 'Weight 的 min 是 0.0', '重量为 0 的记录 1 行 → 整理后 (158, 7)']},
 tip={'ko': '정리한 df를 다음 셀들이 계속 씁니다. 이 셀을 건너뛰면 뒤의 숫자가 모두 달라집니다.',
      'zh': '后面的单元格会一直用整理后的 df。跳过这个单元格，后面的数字都会不同。'}),
dict(id='p3', stage={'ko': '시각화', 'zh': '可视化'},
 title={'ko': '3. 데이터를 그림으로 보기', 'zh': '3. 用图看数据'},
 req={'ko': '[요청] 그림 한 장에 그림 두 개를 나란히 넣어 줘. 왼쪽은 품종별 마리 수 막대그래프, 오른쪽은 x = Length2, y = Weight 산점도(seaborn scatterplot, hue="Species"). 제목 · 축 이름은 영어로. 그림을 보고 “길이가 길수록 무게가 어떻게 늘어나는지” 내가 설명할 수 있게 해석 포인트 두 개를 알려 줘.',
      'zh': '[请求] 请在一张图里做两个子图。左边是每个品种条数的柱状图，右边是 x = Length2、y = Weight 的散点图（seaborn scatterplot，hue="Species"）。标题 · 坐标轴名用英文。请告诉我两个解读要点，让我能说明“长度越长重量怎样增加”。'},
 check={'ko': ['막대 7개, 가장 높은 막대는 Perch(56)', '산점도가 직선이 아니라 위로 휘어짐 — 길이가 두 배면 무게는 두 배보다 훨씬 커짐'],
        'zh': ['7 根柱子，最高的是 Perch（56）', '散点图不是直线而是向上弯 — 长度变成两倍时重量远大于两倍']},
 tip={'ko': '그림 안 한글은 Colab에서 □□로 깨집니다. 그림 글자는 영어로, 설명은 마크다운 셀에 한국어로 씁니다.',
      'zh': '图中的中文在 Colab 里会显示成 □□。图中文字用英文，说明写在 Markdown 单元格里。'}),
dict(id='p4', stage={'ko': '분류', 'zh': '分类'},
 title={'ko': '4. 분류 ① — 잰 숫자 다섯 개로 품종 맞히기', 'zh': '4. 分类 ① — 用五个测量数字猜品种'},
 req={'ko': '[요청] 분류 모델을 만들어 줘. X = Length1, Length2, Length3, Height, Width, y = Species. train_test_split(test_size=0.25, random_state=42, stratify=y)로 공부용 · 시험용을 나누고, 각각 몇 마리인지 출력. RandomForestClassifier(random_state=42)로 학습하고 시험용 정확도 출력. 이어서 ConfusionMatrixDisplay.from_predictions(cmap="Blues", xticks_rotation=45)로 혼동 행렬을 그려 줘. 분류 · 공부용과 시험용 · stratify · 정확도 · 혼동 행렬을 각각 한 문장으로 설명해 줘.',
      'zh': '[请求] 请做分类模型。X = Length1, Length2, Length3, Height, Width，y = Species。用 train_test_split(test_size=0.25, random_state=42, stratify=y) 分成学习用 · 考试用，并输出各有几条。用 RandomForestClassifier(random_state=42) 学习，输出考试用准确率。接着用 ConfusionMatrixDisplay.from_predictions(cmap="Blues", xticks_rotation=45) 画混淆矩阵。请分别用一句话说明分类 · 学习用与考试用 · stratify · 准确率 · 混淆矩阵。'},
 check={'ko': ['공부용 118마리 / 시험용 40마리', '정확도 0.775 (40마리 중 31마리)', '혼동 행렬에서 Perch · Roach · Whitefish끼리 헷갈림'],
        'zh': ['学习用 118 条 / 考试用 40 条', '准确率 0.775（40 条中 31 条）', '混淆矩阵中 Perch · Roach · Whitefish 互相混淆']},
 tip={'ko': 'stratify=y를 빼면 시험용에 Whitefish(6마리)가 한 마리도 안 들어갈 수 있습니다. 숫자가 다르면 이 옵션부터 확인하세요.',
      'zh': '去掉 stratify=y，考试用里可能一条 Whitefish（6 条）都没有。数字不同时先检查这个选项。'}),
dict(id='p5', stage={'ko': '분류', 'zh': '分类'},
 title={'ko': '5. 분류 ② — 몸 모양 비율 세 개를 더하고, 다섯 번 시험 보기', 'zh': '5. 分类 ② — 加上三个体型比例，并考五次'},
 req={'ko': '[요청] 크기를 지운 모양 숫자 세 열을 만들어 줘: HeightRatio = Height / Length2(몸이 높은가), WidthRatio = Width / Length2(몸이 두툼한가), TailRatio = Length3 / Length2(꼬리가 깊게 갈라졌나). 숫자 5개 + 비율 3개로 앞 단계와 똑같이 나눠(test_size=0.25, random_state=42, stratify=y) RandomForestClassifier를 다시 학습하고 정확도를 출력. 그다음 StratifiedKFold(n_splits=5, shuffle=True, random_state=42)로 두 모델(숫자 5개 / 비율 더함)을 각각 다섯 번 시험해 점수와 평균을 출력하고, 비율을 더한 모델의 feature_importances_를 가로 막대그래프로 그려 줘. 왜 shuffle=True가 필요한지도 설명해 줘.',
      'zh': '[请求] 请做出去掉大小的三个形状数字列：HeightRatio = Height / Length2（身体高不高），WidthRatio = Width / Length2（身体厚不厚），TailRatio = Length3 / Length2（尾巴分叉深不深）。用 5 个数字 + 3 个比例，和上一步同样划分（test_size=0.25, random_state=42, stratify=y）后重新学习 RandomForestClassifier 并输出准确率。然后用 StratifiedKFold(n_splits=5, shuffle=True, random_state=42) 对两个模型（5 个数字 / 加上比例）各考五次，输出分数和平均，并把加上比例的模型的 feature_importances_ 画成横向柱状图。也请说明为什么需要 shuffle=True。'},
 check={'ko': ['비율을 더한 정확도 1.0 (40마리 모두)', '다섯 번 시험 평균: 숫자 5개 0.766 → 비율 더함 0.974', '중요도 1 · 2위: HeightRatio, TailRatio'],
        'zh': ['加上比例后的准确率 1.0（40 条全对）', '五次考试平均：5 个数字 0.766 → 加上比例 0.974', '重要性第 1 · 2 名：HeightRatio、TailRatio']},
 tip={'ko': '시험용 40마리에서 100%라도 “완벽한 모델”은 아닙니다. 다섯 번 시험 평균(0.974)을 함께 보고합니다. CSV는 품종 · 크기 순으로 정렬돼 있어 shuffle 없이 나누면 점수가 크게 떨어집니다.',
      'zh': '考试用 40 条得到 100%，也不等于“完美的模型”。要和五次考试平均（0.974）一起报告。CSV 是按品种 · 大小排好序的，不打乱就划分，分数会大幅下降。'}),
dict(id='p6', stage={'ko': '회귀', 'zh': '回归'},
 title={'ko': '6. 회귀 ① ② — 무게 맞히기: 선형 회귀 vs 랜덤 포레스트', 'zh': '6. 回归 ① ② — 猜重量：线性回归 vs 随机森林'},
 req={'ko': '[요청] 회귀 모델 두 개를 비교해 줘. X = Length2, Height, Width, y = Weight. train_test_split(test_size=0.25, random_state=42). ① LinearRegression ② RandomForestRegressor(random_state=42)를 각각 학습하고, R²와 평균 오차(MAE, g)를 비교표(DataFrame, 소수 셋째 자리)로 보여 줘. 그다음 두 모델의 “실제 무게 vs 예측 무게” 산점도를 나란히 그리고(대각선 점선 0~1700), 선형 회귀가 0g보다 작게 예측한 물고기 수를 출력. R²와 MAE를 중학생도 알 수 있게 설명해 줘.',
      'zh': '[请求] 请比较两个回归模型。X = Length2, Height, Width，y = Weight。train_test_split(test_size=0.25, random_state=42)。分别学习 ① LinearRegression ② RandomForestRegressor(random_state=42)，把 R² 和平均误差（MAE，g）做成对比表（DataFrame，保留三位小数）显示。然后把两个模型的“实际重量 vs 预测重量”散点图并排画出（对角虚线 0~1700），输出线性回归预测小于 0g 的鱼的条数。请把 R² 和 MAE 解释得初中生也能懂。'},
 check={'ko': ['선형 회귀 R² 0.896 · MAE 92.0g', '랜덤 포레스트 R² 0.953 · MAE 50.2g', '선형 회귀가 0g보다 작게 예측한 물고기 5마리'],
        'zh': ['线性回归 R² 0.896 · MAE 92.0g', '随机森林 R² 0.953 · MAE 50.2g', '线性回归预测小于 0g 的鱼 5 条']},
 tip={'ko': '회귀는 stratify를 쓰지 않습니다(정답이 숫자라서). 표의 숫자만 보지 말고 그림에서 “마이너스 무게” 같은 이상한 예측을 찾으세요.',
      'zh': '回归不用 stratify（因为答案是数字）。不要只看表中数字，要在图中找出“负重量”这样奇怪的预测。'}),
dict(id='p7', stage={'ko': '회귀', 'zh': '回归'},
 title={'ko': '7. 회귀 ③ — 앱에 넣을 한 줄 공식 (부피로 무게 어림)', 'zh': '7. 回归 ③ — 放进应用的一行公式（用体积估算重量）'},
 req={'ko': '[요청] 앱에 넣을 수 있는 간단한 공식을 만들고 싶어. Volume = Length2 × Height × Width 열을 만들고, Volume 하나만으로 LinearRegression을 학습해 줘(앞 단계와 같은 test_size=0.25, random_state=42). “무게 ≈ 기울기 × (길이 × 높이 × 두께) + 절편”을 실제 숫자로 출력하고, R²와 MAE도 출력. 랜덤 포레스트 대신 이 공식을 앱에 쓰는 이유를 설명해 줘.',
      'zh': '[请求] 我想做一个能放进应用的简单公式。新建 Volume = Length2 × Height × Width 列，只用 Volume 学习 LinearRegression（和上一步同样 test_size=0.25, random_state=42）。用实际数字输出“重量 ≈ 斜率 × (长度 × 高度 × 厚度) + 截距”，也输出 R² 和 MAE。请说明为什么应用里用这个公式而不用随机森林。'},
 check={'ko': ['무게 ≈ 0.2519 × (길이 × 높이 × 두께) + 13.5', 'R² 0.937 · MAE 63.9g — 선형 회귀(0.896)보다 좋고 랜덤 포레스트(0.953)에 가까움'],
        'zh': ['重量 ≈ 0.2519 × (长度 × 高度 × 厚度) + 13.5', 'R² 0.937 · MAE 63.9g — 比线性回归（0.896）好，接近随机森林（0.953）']},
 tip={'ko': '무게는 부피에 비례한다는 상식 하나(길이 × 높이 × 두께)로 직선 모델이 크게 좋아졌습니다. “새 열 만들기”가 모델 바꾸기만큼 힘이 셉니다.',
      'zh': '只凭“重量与体积成正比”这一个常识（长度 × 高度 × 厚度），直线模型就好了很多。“新建列”和换模型一样有力。'}),
dict(id='p8', stage={'ko': '시각화', 'zh': '可视化'},
 title={'ko': '8. 분석 결과 대시보드 — 네 그림을 한 장에', 'zh': '8. 分析结果仪表盘 — 四张图放在一页'},
 req={'ko': '[요청] 지금까지의 결과로 2×2 대시보드 한 장을 그려 줘(figsize=(13, 10)). ① 품종별 마리 수 막대 ② 비율을 더한 분류 모델의 혼동 행렬(제목에 정확도, colorbar 없이) ③ 실제 vs 예측 무게 — 랜덤 포레스트(초록)와 부피 공식(주황)을 한 그림에, 대각선 점선 ④ 특성 중요도 가로 막대. 제목마다 번호 1~4. plt.savefig("dashboard.png", dpi=150)로 저장하고 files.download("dashboard.png")로 내려받기.',
      'zh': '[请求] 用到目前为止的结果画一张 2×2 仪表盘（figsize=(13, 10)）。① 每个品种条数的柱状图 ② 加上比例的分类模型的混淆矩阵（标题写准确率，不要 colorbar）③ 实际 vs 预测重量 — 随机森林（绿色）和体积公式（橙色）画在一张图里，加对角虚线 ④ 特征重要性横向柱状图。每个标题加编号 1~4。用 plt.savefig("dashboard.png", dpi=150) 保存，并用 files.download("dashboard.png") 下载。'},
 check={'ko': ['네 그림이 겹치지 않음(plt.tight_layout)', '2번 제목 “accuracy 1.000”, 3번 제목 “R2 forest 0.953”', 'dashboard.png가 내 컴퓨터로 내려받아짐'],
        'zh': ['四个子图不重叠（plt.tight_layout）', '第 2 张标题 “accuracy 1.000”，第 3 张标题 “R2 forest 0.953”', 'dashboard.png 下载到我的电脑']},
 tip={'ko': '내려받기가 안 되면 왼쪽 📁 파일 탭에서 dashboard.png를 오른쪽 클릭 → 다운로드.',
      'zh': '下载不了时，在左边 📁 文件栏右键点击 dashboard.png → 下载。'}),
dict(id='p9', stage={'ko': '예측', 'zh': '预测'},
 title={'ko': '9. 새 물고기 예측해 보기', 'zh': '9. 预测一条新鱼'},
 req={'ko': '[요청] 새 물고기 한 마리를 예측하는 셀을 만들어 줘. Length1=24, Length2=26, Length3=31, Height=12, Width=4.2를 DataFrame 한 줄로 만들고, 비율 세 열을 같은 방법으로 계산. 품종(비율을 더한 분류 모델), 무게(랜덤 포레스트 회귀), 무게(부피 공식)를 각각 출력. 숫자를 바꿔 다시 실행해 보라는 주석을 달아 줘.',
      'zh': '[请求] 请做一个预测一条新鱼的单元格。把 Length1=24、Length2=26、Length3=31、Height=12、Width=4.2 做成一行 DataFrame，用同样方法计算三个比例列。分别输出品种（加上比例的分类模型）、重量（随机森林回归）、重量（体积公式）。请加上注释，提示可以改数字再运行。'},
 check={'ko': ['품종 Bream(도미)', '무게 — 랜덤 포레스트 290g · 부피 공식 344g (두 모델이 다르게 말할 수 있음)'],
        'zh': ['品种 Bream（鲷鱼）', '重量 — 随机森林 290g · 体积公式 344g（两个模型说法可能不同）']},
 tip={'ko': '열 이름과 순서가 학습 때와 똑같아야 합니다. “feature names should match” 오류가 나면 X2.columns 순서로 다시 골라 넣습니다.',
      'zh': '列名和顺序必须和学习时完全一样。出现 “feature names should match” 错误时，按 X2.columns 的顺序重新选列。'}),
dict(id='p10', stage={'ko': '앱 재료', 'zh': '应用材料'},
 title={'ko': '10. 앱 재료 만들기 — app_data.json', 'zh': '10. 制作应用材料 — app_data.json'},
 req={'ko': '[요청] 독립 HTML 앱에 넣을 숫자를 JSON으로 만들어 줘. ① HeightRatio · WidthRatio · TailRatio 세 열을 공부용 데이터로 StandardScaler 학습 ② NearestCentroid로 “표준화한 비율이 가장 가까운 품종 평균” 규칙을 학습하고 시험용 정확도 출력 ③ app_data 딕셔너리: "weight_formula"(k = 부피 공식 기울기, b = 절편, r2, mae_g), "shape_rule"(features, mean = scaler.mean_, scale = scaler.scale_, species = 규칙의 classes_, centers = centroids_, accuracy), "input_range_cm"(Length2 · Height · Width · Length3의 [최소, 최대]), "data"(rows, source). 숫자는 float로 바꾸고 소수 4~5자리로 반올림 ④ json.dumps(indent=2)로 출력 ⑤ app_data.json으로 저장하고 files.download.',
      'zh': '[请求] 请把放进独立 HTML 应用的数字做成 JSON。① 用学习用数据对 HeightRatio · WidthRatio · TailRatio 三列学习 StandardScaler ② 用 NearestCentroid 学习“标准化后的比例最接近的品种平均”规则，输出考试用准确率 ③ app_data 字典："weight_formula"（k = 体积公式斜率，b = 截距，r2，mae_g），"shape_rule"（features，mean = scaler.mean_，scale = scaler.scale_，species = 规则的 classes_，centers = centroids_，accuracy），"input_range_cm"（Length2 · Height · Width · Length3 的 [最小, 最大]），"data"（rows，source）。数字转成 float 并四舍五入到 4~5 位小数 ④ 用 json.dumps(indent=2) 输出 ⑤ 保存为 app_data.json 并 files.download。'},
 check={'ko': ['앱 규칙 정확도 0.925 (40마리 중 37마리)', '"k": 0.25187, "b": 13.48', '"species"에 7개 품종, "centers"에 7줄 × 숫자 3개'],
        'zh': ['应用规则准确率 0.925（40 条中 37 条）', '"k": 0.25187, "b": 13.48', '"species" 有 7 个品种，"centers" 有 7 行 × 3 个数']},
 tip={'ko': '랜덤 포레스트(100%)보다 낮은 92.5%지만, 숫자 몇 개만으로 브라우저에서 돌아갑니다. 보고서에 “앱은 단순 규칙을 썼다”고 밝힙니다.',
      'zh': '比随机森林（100%）低，只有 92.5%，但只靠几个数字就能在浏览器中运行。要在报告中写明“应用用的是简单规则”。'}),
]

# 보고서 · 발표
REPORT = {
'ko': '''[역할] 너는 대학 기말 프로젝트 보고서를 함께 다듬는 조교야.
[자료] 아래는 내가 Colab에서 직접 실행해 얻은 숫자야. (노트북 마지막 셀의 출력을 그대로 붙여 넣기)
[요청] 이 숫자만 써서 보고서 “분석 결과” 부분을 써 줘. ① 데이터 한 문단(마리 수 · 품종 수 · 정리한 내용) ② 분류 결과 한 문단(숫자 5개 vs 모양 비율 더함, 시험 정확도와 다섯 번 시험 평균을 함께) ③ 회귀 결과 한 문단(선형 · 랜덤 포레스트 · 부피 공식의 R²와 평균 오차, 마이너스 예측 문제) ④ 한계 세 가지(물고기 158마리 · 시험용 40마리, 한 시장의 데이터, 앱은 단순 규칙) ⑤ 발표용 세 줄 요약.
[조건] 내가 준 숫자 말고는 새 숫자를 만들지 말 것. 모르는 내용은 “확인 필요”라고 표시. 문장은 쉬운 한국어로, 한 문장에 한 가지 내용.''',
'zh': '''[角色] 你是和我一起修改大学期末项目报告的助教。
[资料] 下面是我在 Colab 中亲自运行得到的数字。（原样粘贴笔记本最后一个单元格的输出）
[请求] 只用这些数字写报告的“分析结果”部分。① 数据一段（条数 · 品种数 · 整理了什么）② 分类结果一段（5 个数字 vs 加上形状比例，考试准确率和五次考试平均一起写）③ 回归结果一段（线性 · 随机森林 · 体积公式的 R² 和平均误差，负数预测的问题）④ 三个局限（鱼 158 条 · 考试用 40 条，一个市场的数据，应用用的是简单规则）⑤ 发表用三行总结。
[条件] 除了我给的数字，不要编造新数字。不知道的内容标注“需要确认”。句子用简单的中文，一句只写一件事。''',
}

# 독립 HTML 앱 — 만든 사람 표시 포함
APP = {
'ko': '''[역할] 너는 HTML · CSS · JavaScript로 작은 웹 앱을 만드는 친절한 개발 조교야. 나는 코드를 잘 모르니, 내가 파일 하나만 저장해서 더블클릭하면 바로 열리게 만들어 줘.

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

[조건] 파일 이름은 fish_app.html. 코드 전체를 한 덩어리로 끝까지 빠짐없이 줘(“…생략” 금지). 함수 이름은 update, draw처럼 쉬운 영어로, 중요한 줄에는 한국어 주석. 계산은 APP_DATA 숫자만 쓰고 새 숫자를 지어내지 말 것. 마지막에 “내가 확인할 것” 다섯 줄 — 도미 예시를 넣으면 품종 도미, 무게 약 659g이 나오는지 포함.''',
'zh': '''[角色] 你是用 HTML · CSS · JavaScript 做小型网页应用的亲切开发助教。我不太懂代码，请做成我只保存一个文件、双击就能直接打开的样子。

[资料] 下面是我在 Colab 中做的 app_data.json 内容。不要修改这些数字，原样使用。
（在这里粘贴 app_data.json 的全部内容）

[制作者] 要在应用中显示的制作者信息。
 姓名：（我的姓名）/ 学号：（我的学号）/ 专业：（我的专业）/ 课程：Python 机器学习（期末项目）/ 制作日期：（日期）/ 联系方式：（可选，可以留空）/ AI 协助：生成式 AI（应用代码草稿）· 数字在 Colab 中亲自计算

[请求] 请做一个“鱼类识别器”独立 HTML 应用。
 1. 文件结构：一个 HTML 文件里放入全部 <style> 和 <script>。不用外部库 · CDN · 网络字体 · 图片文件 · 网络连接也能运行。
 2. 设置栏：在 <script> 最上面放两个常量。
    const MAKER = { name, id, dept, course, date, contact, aiHelp };  ← 上面 [制作者] 的内容，正上方加“制作者 — 只改这一栏”的注释
    const APP_DATA = { … };  ← 原样放入 app_data.json
 3. 显示制作者（五处全部）：
    ① 页眉右侧“制作者 · 姓名（学号）”圆角徽章
    ② 在“制作者卡片”框里把 MAKER 的所有栏连同标签做成表格显示（空栏隐藏）
    ③ 页脚“© 年份 姓名 · 课程”
    ④ 浏览器标签标题改成“鱼类识别器 — 姓名”，<meta name="author"> 也写姓名
    ⑤ 打印时徽章 · 制作者卡片 · 页脚也要显示
    MAKER.name 为空时，徽章用红色显示“请填写姓名 — 文件最上面的 MAKER 栏”。把制作者信息放进页面时，要替换 HTML 特殊字符（&、<、>、"）安全地放入。
 4. 输入：Length2（到尾鳍分叉处）、Length3（到尾鳍末端）、Height、Width — 每项都把滑块和数字框配对，互相联动。滑块范围用 APP_DATA.input_range_cm。四个示例鱼按钮（鲷鱼 33/38.5/14.94/5.2，白斑狗鱼 43/45.8/7.79/5.13，胡瓜鱼 11.8/13.1/2.21/1.17，鲈鱼 25.6/27/6.56/4.24）。第一次打开时填入鲷鱼示例。
 5. 品种预测（“最像的品种平均”规则）：
    ratio = [Height ÷ Length2, Width ÷ Length2, Length3 ÷ Length2]
    z[i] = (ratio[i] − shape_rule.mean[i]) ÷ shape_rule.scale[i]
    每个品种的距离 = √Σ (z[i] − centers[品种][i])²，最近的品种就是答案。
    相似程度（%）= exp(−距离²/2) 除以全部之和的比例 — 把七个品种从大到小用彩色柱和 % 显示。
    品种名中英并列：鲷鱼(Bream) · 帕尔基鱼(Parkki) · 鲈鱼(Perch) · 白斑狗鱼(Pike) · 拟鲤(Roach) · 胡瓜鱼(Smelt) · 白鲑(Whitefish)。
 6. 重量预测：重量 = k × (Length2 × Height × Width) + b，小于 0 则为 0。用大字显示“000 g”，下面显示代入实际数字的计算式和“± 平均误差 g”。
 7. 警告：输入超出 input_range_cm 时显示“超出了学习过的鱼的范围，预测难以相信”，Length3 ≤ Length2 时显示“Length3 应该比 Length2 长”，用黄色框。
 8. 图：在 <canvas> 上画“形状地图” — x 轴身体高度比例（0.10~0.50），y 轴尾巴比例（1.00~1.20），七个品种的平均位置（用 center × scale + mean 还原的值）画成彩色点 + 名字，我的鱼画成黑色星星。包含坐标刻度和坐标轴名。
 9. “这个应用的模型”框：品种规则的考试准确率（shape_rule.accuracy），重量公式和 R² · 平均误差，数据条数和来源，“这是课堂用的预测工具。请不要用于实际交易或判定。”一句，[打印 · 保存为 PDF] 按钮（window.print()）。
 10. 设计：白色背景，蓝 · 青绿强调色，圆角卡片，结果用大字，手机（宽度 760px 以下）上叠成一列。字体用 system-ui。每个输入框都有 <label>。

[条件] 文件名 fish_app.html。把全部代码一次完整给出（禁止“…省略”）。函数名用 update、draw 这样简单的英文，重要的行加中文注释。计算只用 APP_DATA 的数字，不要编造新数字。最后给出“我要确认的事”五行 — 包括放入鲷鱼示例时品种是否为鲷鱼、重量是否约 659g。''',
}

# 앱을 고칠 때 · 막혔을 때
FIX = [
 ({'ko': '앱에 내 이름이 안 보일 때', 'zh': '应用里看不到我的名字时'},
  {'ko': '이 fish_app.html에서 만든 사람 정보가 머리글 배지 · 제작자 카드 · 바닥글 · 탭 제목 · 인쇄 화면 다섯 곳에 모두 나오는지 확인하고, 빠진 곳을 고친 전체 코드를 다시 줘. MAKER 상수만 고치면 다섯 곳이 모두 바뀌게 해 줘.',
   'zh': '请检查这个 fish_app.html 里制作者信息是否在页眉徽章 · 制作者卡片 · 页脚 · 标签标题 · 打印画面五处都显示，把漏掉的地方改好后重新给出完整代码。让我只改 MAKER 常量，五处就都会改变。'}),
 ({'ko': '앱 숫자가 노트북과 다를 때', 'zh': '应用的数字和笔记本不同时'},
  {'ko': '도미 예시(33 / 38.5 / 14.94 / 5.2)를 넣으면 노트북에서는 무게 약 659g, 품종 도미가 나와. 앱이 다른 값을 낸다면 계산식을 한 줄씩 점검해서 원인을 쉬운 말로 설명하고, 고친 전체 코드를 다시 줘. APP_DATA 숫자는 바꾸지 마.',
   'zh': '放入鲷鱼示例（33 / 38.5 / 14.94 / 5.2）时，笔记本里重量约 659g，品种是鲷鱼。如果应用给出不同的值，请逐行检查计算式，用简单的话说明原因，并重新给出改好的完整代码。不要改 APP_DATA 的数字。'}),
 ({'ko': 'Colab 오류가 날 때', 'zh': 'Colab 出错时'},
  {'ko': '이 오류가 났어. 원인을 쉬운 말로 두세 문장으로 설명하고, 고친 셀 코드를 처음부터 끝까지 다시 줘. 다른 셀은 바꾸지 말고, 바꾼 줄에는 “# 고침” 주석을 달아 줘. (오류 메시지 전체를 붙여 넣기)',
   'zh': '出现了这个错误。请用两三句简单的话说明原因，并从头到尾重新给出改好的单元格代码。不要改其他单元格，在改过的行加上“# 修改”注释。（粘贴完整的错误信息）'}),
 ({'ko': '숫자가 이 페이지와 다를 때', 'zh': '数字和这个页面不同时'},
  {'ko': '내 결과가 기준값과 달라. 기준: 정확도 0.775 → 1.0, 선형 회귀 R² 0.896, 랜덤 포레스트 R² 0.953. 내 코드에서 random_state=42, test_size=0.25, stratify=y(분류만), Weight 0 줄 제거가 모두 들어 있는지 하나씩 확인해 줘. (내 코드와 출력 붙여 넣기)',
   'zh': '我的结果和标准值不同。标准：准确率 0.775 → 1.0，线性回归 R² 0.896，随机森林 R² 0.953。请逐一确认我的代码里是否都有 random_state=42、test_size=0.25、stratify=y（仅分类）、去掉 Weight 为 0 的行。（粘贴我的代码和输出）'}),
]

# 제출 전 점검표
CHECK = {
'ko': ['CSV는 files.upload()로 올려서 읽었다 (인터넷 주소가 아님)', 'Weight 0g 줄을 빼고 158마리로 분석했다', '분류: 정확도와 혼동 행렬, 다섯 번 시험 평균을 함께 적었다',
       '회귀: R²와 평균 오차(g)를 모두 적고, 실제 vs 예측 그림을 넣었다', '대시보드 그림(dashboard.png)을 보고서에 넣었다', '앱 맨 위 MAKER 자리에 이름 · 학번을 적었고, 배지 · 제작자 카드 · 바닥글에 보인다',
       '앱에 도미 예시를 넣으면 노트북과 같은 숫자(도미, 약 659g)가 나온다', 'AI가 쓴 부분과 내가 고친 부분을 보고서에 밝혔다'],
'zh': ['CSV 是用 files.upload() 上传后读取的（不是网址）', '去掉 Weight 0g 的行，用 158 条鱼分析', '分类：一起写了准确率、混淆矩阵和五次考试平均',
       '回归：写了 R² 和平均误差（g），并放入实际 vs 预测图', '把仪表盘图（dashboard.png）放进了报告', '在应用最上面的 MAKER 栏写了姓名 · 学号，徽章 · 制作者卡片 · 页脚里都能看到',
       '在应用里放入鲷鱼示例，得到和笔记本一样的数字（鲷鱼，约 659g）', '在报告中写明了 AI 写的部分和我修改的部分'],
}

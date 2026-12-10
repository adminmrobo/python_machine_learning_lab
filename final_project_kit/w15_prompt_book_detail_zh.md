# 15楼期末项目 — 教师用详细版提示词（中文）

网页: https://adminmrobo.github.io/python_machine_learning_lab/weeks/w15_final_showcase.zh.html · Colab: https://colab.research.google.com/github/adminmrobo/python_machine_learning_lab/blob/main/final_project_kit/w15_final_kit_zh.ipynb

## 用法

1. 下载 `fish_market.csv`（本文件夹）。
2. 在 Colab 中打开新笔记本，并打开生成式 AI（ChatGPT · Gemini · Claude 都行）的对话窗口。
3. 在 **A. 一次完成全部** 和 **B. 分步** 中选一个。第一次做建议选 B。
4. 把收到的代码粘贴到 Colab 单元格运行，和每一步的 **要确认的事** 中的数字核对。
5. 用笔记本最后下载的 `app_data.json` 做 **C. 独立 HTML 应用**。在应用最上面的 `MAKER` 里填写制作者信息。

| 步骤 | 实际得到的值 |
|---|---|
| 数据 | 158 条 · 7 个品种（去掉重量 0g 的 1 行），学习用 118 / 考试用 40 |
| 分类 | 准确率 0.775 → 加上 3 个形状比例 1.000 · 五次考试平均 0.766 → 0.974 |
| 回归 | R² 线性 0.896 · 随机森林 0.953 · 体积公式 0.937 / 平均误差 92.0 · 50.2 · 63.9 g |
| 应用 | 品种规则准确率 0.925 · 重量 ≈ 0.2519 × (长度 × 高度 × 厚度) + 13.5 |

> 所有“要确认的事”都是实际运行本工具包笔记本（`w15_final_kit_zh.ipynb`）得到的值（scikit-learn，random_state=42）。根据 Colab 的库版本，小数最后几位可能稍有不同。

## A. 一次完成全部 — 18 个单元格的笔记本

回答太长中途断开时，发送“从单元格 n 接着写”。

```text
[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。我几乎不懂代码，会把你给的代码逐个单元格粘贴到 Google Colab 中运行。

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

[条件] 面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y、clf、rf 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文（防止中文字体乱码）。所有随机的地方都用 random_state=42。单元格之间会接着使用变量，所以不要改变单元格顺序。不要从外部网址读取数据，必须只用 files.upload() 上传的文件。最后把“我要确认的数字”连同单元格编号整理成清单。
```

## B. 分步提示词

每一步都分 [角色] · [数据] · [请求] · [条件] 四部分。在同一个对话窗口接着问，AI 会记住前面的变量（df、X、y …）。

### 1. 上传并读取 CSV 文件 — 文件上传模块

```text
[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。
[数据] 用 Colab 的文件上传模块（from google.colab import files → files.upload()）上传的 fish_market.csv。列为 Species（7 个品种）、Weight（重量 g）、Length1 · Length2 · Length3（体长 cm，1 = 尾鳍起点 · 2 = 尾鳍分叉处 · 3 = 尾鳍末端）、Height（身体高度 cm）、Width（身体厚度 cm）。共 159 行，其中有 1 行重量为 0。
[请求] 给我用 Colab 文件上传模块上传 CSV 的代码。① 调用需要的工具（pandas、matplotlib、seaborn、google.colab 的 files）② 用 uploaded = files.upload() 选择文件 ③ 用 list(uploaded.keys())[0] 取出上传的文件名 ④ 用 pd.read_csv 读取 ⑤ 输出文件名和行 · 列数 ⑥ 用 df.head() 看前五行。也请说明会出现选择文件的按钮，以及运行时断开后文件会消失、需要重新上传。
[条件] 能在 Google Colab 中直接运行的 Python 代码。面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文。random_state=42。用 print 输出结果时加上“输出的是什么”的中文说明。代码后面用三行说明怎么读结果。
```

**要确认的事**

- 出现 [选择文件] 按钮，选择后看到 “Saving fish_market.csv to fish_market.csv”
- 行, 列 = (159, 7)
- 前五行都是 Bream（鲷鱼）

**提示** 看不到按钮时，可能是浏览器屏蔽了弹窗 · 第三方 Cookie。请在 Chrome 中重新运行，或把文件拖到左边 📁 文件栏后用 pd.read_csv("fish_market.csv") 读取。

### 2. 浏览并整理

```text
[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。
[数据] 用 Colab 的文件上传模块（from google.colab import files → files.upload()）上传的 fish_market.csv。列为 Species（7 个品种）、Weight（重量 g）、Length1 · Length2 · Length3（体长 cm，1 = 尾鳍起点 · 2 = 尾鳍分叉处 · 3 = 尾鳍末端）、Height（身体高度 cm）、Width（身体厚度 cm）。共 159 行，其中有 1 行重量为 0。
[请求] 用刚读取的 df ① 输出每个品种的条数（value_counts）② 数字列汇总（describe，保留一位小数）③ 输出 Weight 为 0 的行有几行并去掉这些行 ④ 输出整理后的行 · 列数。请用一行一句说明汇总表里 mean · min · max 是什么意思。
[条件] 能在 Google Colab 中直接运行的 Python 代码。面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文。random_state=42。用 print 输出结果时加上“输出的是什么”的中文说明。代码后面用三行说明怎么读结果。
```

**要确认的事**

- Perch 56 · Bream 35 · Roach 20 · Pike 17 · Smelt 14 · Parkki 11 · Whitefish 6
- Weight 的 min 是 0.0
- 重量为 0 的记录 1 行 → 整理后 (158, 7)

**提示** 后面的单元格会一直用整理后的 df。跳过这个单元格，后面的数字都会不同。

### 3. 用图看数据

```text
[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。
[数据] 用 Colab 的文件上传模块（from google.colab import files → files.upload()）上传的 fish_market.csv。列为 Species（7 个品种）、Weight（重量 g）、Length1 · Length2 · Length3（体长 cm，1 = 尾鳍起点 · 2 = 尾鳍分叉处 · 3 = 尾鳍末端）、Height（身体高度 cm）、Width（身体厚度 cm）。共 159 行，其中有 1 行重量为 0。
[请求] 请在一张图里做两个子图。左边是每个品种条数的柱状图，右边是 x = Length2、y = Weight 的散点图（seaborn scatterplot，hue="Species"）。标题 · 坐标轴名用英文。请告诉我两个解读要点，让我能说明“长度越长重量怎样增加”。
[条件] 能在 Google Colab 中直接运行的 Python 代码。面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文。random_state=42。用 print 输出结果时加上“输出的是什么”的中文说明。代码后面用三行说明怎么读结果。
```

**要确认的事**

- 7 根柱子，最高的是 Perch（56）
- 散点图不是直线而是向上弯 — 长度变成两倍时重量远大于两倍

**提示** 图中的中文在 Colab 里会显示成 □□。图中文字用英文，说明写在 Markdown 单元格里。

### 4. 分类 ① — 用五个测量数字猜品种

```text
[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。
[数据] 用 Colab 的文件上传模块（from google.colab import files → files.upload()）上传的 fish_market.csv。列为 Species（7 个品种）、Weight（重量 g）、Length1 · Length2 · Length3（体长 cm，1 = 尾鳍起点 · 2 = 尾鳍分叉处 · 3 = 尾鳍末端）、Height（身体高度 cm）、Width（身体厚度 cm）。共 159 行，其中有 1 行重量为 0。
[请求] 请做分类模型。X = Length1, Length2, Length3, Height, Width，y = Species。用 train_test_split(test_size=0.25, random_state=42, stratify=y) 分成学习用 · 考试用，并输出各有几条。用 RandomForestClassifier(random_state=42) 学习，输出考试用准确率。接着用 ConfusionMatrixDisplay.from_predictions(cmap="Blues", xticks_rotation=45) 画混淆矩阵。请分别用一句话说明分类 · 学习用与考试用 · stratify · 准确率 · 混淆矩阵。
[条件] 能在 Google Colab 中直接运行的 Python 代码。面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文。random_state=42。用 print 输出结果时加上“输出的是什么”的中文说明。代码后面用三行说明怎么读结果。
```

**要确认的事**

- 学习用 118 条 / 考试用 40 条
- 准确率 0.775（40 条中 31 条）
- 混淆矩阵中 Perch · Roach · Whitefish 互相混淆

**提示** 去掉 stratify=y，考试用里可能一条 Whitefish（6 条）都没有。数字不同时先检查这个选项。

### 5. 分类 ② — 加上三个体型比例，并考五次

```text
[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。
[数据] 用 Colab 的文件上传模块（from google.colab import files → files.upload()）上传的 fish_market.csv。列为 Species（7 个品种）、Weight（重量 g）、Length1 · Length2 · Length3（体长 cm，1 = 尾鳍起点 · 2 = 尾鳍分叉处 · 3 = 尾鳍末端）、Height（身体高度 cm）、Width（身体厚度 cm）。共 159 行，其中有 1 行重量为 0。
[请求] 请做出去掉大小的三个形状数字列：HeightRatio = Height / Length2（身体高不高），WidthRatio = Width / Length2（身体厚不厚），TailRatio = Length3 / Length2（尾巴分叉深不深）。用 5 个数字 + 3 个比例，和上一步同样划分（test_size=0.25, random_state=42, stratify=y）后重新学习 RandomForestClassifier 并输出准确率。然后用 StratifiedKFold(n_splits=5, shuffle=True, random_state=42) 对两个模型（5 个数字 / 加上比例）各考五次，输出分数和平均，并把加上比例的模型的 feature_importances_ 画成横向柱状图。也请说明为什么需要 shuffle=True。
[条件] 能在 Google Colab 中直接运行的 Python 代码。面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文。random_state=42。用 print 输出结果时加上“输出的是什么”的中文说明。代码后面用三行说明怎么读结果。
```

**要确认的事**

- 加上比例后的准确率 1.0（40 条全对）
- 五次考试平均：5 个数字 0.766 → 加上比例 0.974
- 重要性第 1 · 2 名：HeightRatio、TailRatio

**提示** 考试用 40 条得到 100%，也不等于“完美的模型”。要和五次考试平均（0.974）一起报告。CSV 是按品种 · 大小排好序的，不打乱就划分，分数会大幅下降。

### 6. 回归 ① ② — 猜重量：线性回归 vs 随机森林

```text
[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。
[数据] 用 Colab 的文件上传模块（from google.colab import files → files.upload()）上传的 fish_market.csv。列为 Species（7 个品种）、Weight（重量 g）、Length1 · Length2 · Length3（体长 cm，1 = 尾鳍起点 · 2 = 尾鳍分叉处 · 3 = 尾鳍末端）、Height（身体高度 cm）、Width（身体厚度 cm）。共 159 行，其中有 1 行重量为 0。
[请求] 请比较两个回归模型。X = Length2, Height, Width，y = Weight。train_test_split(test_size=0.25, random_state=42)。分别学习 ① LinearRegression ② RandomForestRegressor(random_state=42)，把 R² 和平均误差（MAE，g）做成对比表（DataFrame，保留三位小数）显示。然后把两个模型的“实际重量 vs 预测重量”散点图并排画出（对角虚线 0~1700），输出线性回归预测小于 0g 的鱼的条数。请把 R² 和 MAE 解释得初中生也能懂。
[条件] 能在 Google Colab 中直接运行的 Python 代码。面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文。random_state=42。用 print 输出结果时加上“输出的是什么”的中文说明。代码后面用三行说明怎么读结果。
```

**要确认的事**

- 线性回归 R² 0.896 · MAE 92.0g
- 随机森林 R² 0.953 · MAE 50.2g
- 线性回归预测小于 0g 的鱼 5 条

**提示** 回归不用 stratify（因为答案是数字）。不要只看表中数字，要在图中找出“负重量”这样奇怪的预测。

### 7. 回归 ③ — 放进应用的一行公式（用体积估算重量）

```text
[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。
[数据] 用 Colab 的文件上传模块（from google.colab import files → files.upload()）上传的 fish_market.csv。列为 Species（7 个品种）、Weight（重量 g）、Length1 · Length2 · Length3（体长 cm，1 = 尾鳍起点 · 2 = 尾鳍分叉处 · 3 = 尾鳍末端）、Height（身体高度 cm）、Width（身体厚度 cm）。共 159 行，其中有 1 行重量为 0。
[请求] 我想做一个能放进应用的简单公式。新建 Volume = Length2 × Height × Width 列，只用 Volume 学习 LinearRegression（和上一步同样 test_size=0.25, random_state=42）。用实际数字输出“重量 ≈ 斜率 × (长度 × 高度 × 厚度) + 截距”，也输出 R² 和 MAE。请说明为什么应用里用这个公式而不用随机森林。
[条件] 能在 Google Colab 中直接运行的 Python 代码。面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文。random_state=42。用 print 输出结果时加上“输出的是什么”的中文说明。代码后面用三行说明怎么读结果。
```

**要确认的事**

- 重量 ≈ 0.2519 × (长度 × 高度 × 厚度) + 13.5
- R² 0.937 · MAE 63.9g — 比线性回归（0.896）好，接近随机森林（0.953）

**提示** 只凭“重量与体积成正比”这一个常识（长度 × 高度 × 厚度），直线模型就好了很多。“新建列”和换模型一样有力。

### 8. 分析结果仪表盘 — 四张图放在一页

```text
[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。
[数据] 用 Colab 的文件上传模块（from google.colab import files → files.upload()）上传的 fish_market.csv。列为 Species（7 个品种）、Weight（重量 g）、Length1 · Length2 · Length3（体长 cm，1 = 尾鳍起点 · 2 = 尾鳍分叉处 · 3 = 尾鳍末端）、Height（身体高度 cm）、Width（身体厚度 cm）。共 159 行，其中有 1 行重量为 0。
[请求] 用到目前为止的结果画一张 2×2 仪表盘（figsize=(13, 10)）。① 每个品种条数的柱状图 ② 加上比例的分类模型的混淆矩阵（标题写准确率，不要 colorbar）③ 实际 vs 预测重量 — 随机森林（绿色）和体积公式（橙色）画在一张图里，加对角虚线 ④ 特征重要性横向柱状图。每个标题加编号 1~4。用 plt.savefig("dashboard.png", dpi=150) 保存，并用 files.download("dashboard.png") 下载。
[条件] 能在 Google Colab 中直接运行的 Python 代码。面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文。random_state=42。用 print 输出结果时加上“输出的是什么”的中文说明。代码后面用三行说明怎么读结果。
```

**要确认的事**

- 四个子图不重叠（plt.tight_layout）
- 第 2 张标题 “accuracy 1.000”，第 3 张标题 “R2 forest 0.953”
- dashboard.png 下载到我的电脑

**提示** 下载不了时，在左边 📁 文件栏右键点击 dashboard.png → 下载。

### 9. 预测一条新鱼

```text
[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。
[数据] 用 Colab 的文件上传模块（from google.colab import files → files.upload()）上传的 fish_market.csv。列为 Species（7 个品种）、Weight（重量 g）、Length1 · Length2 · Length3（体长 cm，1 = 尾鳍起点 · 2 = 尾鳍分叉处 · 3 = 尾鳍末端）、Height（身体高度 cm）、Width（身体厚度 cm）。共 159 行，其中有 1 行重量为 0。
[请求] 请做一个预测一条新鱼的单元格。把 Length1=24、Length2=26、Length3=31、Height=12、Width=4.2 做成一行 DataFrame，用同样方法计算三个比例列。分别输出品种（加上比例的分类模型）、重量（随机森林回归）、重量（体积公式）。请加上注释，提示可以改数字再运行。
[条件] 能在 Google Colab 中直接运行的 Python 代码。面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文。random_state=42。用 print 输出结果时加上“输出的是什么”的中文说明。代码后面用三行说明怎么读结果。
```

**要确认的事**

- 品种 Bream（鲷鱼）
- 重量 — 随机森林 290g · 体积公式 344g（两个模型说法可能不同）

**提示** 列名和顺序必须和学习时完全一样。出现 “feature names should match” 错误时，按 X2.columns 的顺序重新选列。

### 10. 制作应用材料 — app_data.json

```text
[角色] 你是帮助第一次学 Python 的大学生的亲切的数据分析助教。
[数据] 用 Colab 的文件上传模块（from google.colab import files → files.upload()）上传的 fish_market.csv。列为 Species（7 个品种）、Weight（重量 g）、Length1 · Length2 · Length3（体长 cm，1 = 尾鳍起点 · 2 = 尾鳍分叉处 · 3 = 尾鳍末端）、Height（身体高度 cm）、Width（身体厚度 cm）。共 159 行，其中有 1 行重量为 0。
[请求] 请把放进独立 HTML 应用的数字做成 JSON。① 用学习用数据对 HeightRatio · WidthRatio · TailRatio 三列学习 StandardScaler ② 用 NearestCentroid 学习“标准化后的比例最接近的品种平均”规则，输出考试用准确率 ③ app_data 字典："weight_formula"（k = 体积公式斜率，b = 截距，r2，mae_g），"shape_rule"（features，mean = scaler.mean_，scale = scaler.scale_，species = 规则的 classes_，centers = centroids_，accuracy），"input_range_cm"（Length2 · Height · Width · Length3 的 [最小, 最大]），"data"（rows，source）。数字转成 float 并四舍五入到 4~5 位小数 ④ 用 json.dumps(indent=2) 输出 ⑤ 保存为 app_data.json 并 files.download。
[条件] 能在 Google Colab 中直接运行的 Python 代码。面向初学者：不要用 def · class · lambda，让代码从上到下一行一行读得懂，一行只做一件事，每行末尾加简单的中文注释。变量名用 df、X、y 这样的简短英文。图中文字（标题 · 坐标轴 · 图例）用英文。random_state=42。用 print 输出结果时加上“输出的是什么”的中文说明。代码后面用三行说明怎么读结果。
```

**要确认的事**

- 应用规则准确率 0.925（40 条中 37 条）
- "k": 0.25187, "b": 13.48
- "species" 有 7 个品种，"centers" 有 7 行 × 3 个数

**提示** 比随机森林（100%）低，只有 92.5%，但只靠几个数字就能在浏览器中运行。要在报告中写明“应用用的是简单规则”。

## C. 独立 HTML 应用 — 显示制作者

把笔记本下载的 `app_data.json` 内容放到 [资料] 处，把我的信息放到 [制作者] 处再发送。把收到的代码粘贴到记事本，保存为 `fish_app.html`，双击就能打开。示例：`w15_app_example_zh.html`。

```text
[角色] 你是用 HTML · CSS · JavaScript 做小型网页应用的亲切开发助教。我不太懂代码，请做成我只保存一个文件、双击就能直接打开的样子。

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

[条件] 文件名 fish_app.html。把全部代码一次完整给出（禁止“…省略”）。函数名用 update、draw 这样简单的英文，重要的行加中文注释。计算只用 APP_DATA 的数字，不要编造新数字。最后给出“我要确认的事”五行 — 包括放入鲷鱼示例时品种是否为鲷鱼、重量是否约 659g。
```

### 修改应用时 · 卡住时

**应用里看不到我的名字时**

```text
请检查这个 fish_app.html 里制作者信息是否在页眉徽章 · 制作者卡片 · 页脚 · 标签标题 · 打印画面五处都显示，把漏掉的地方改好后重新给出完整代码。让我只改 MAKER 常量，五处就都会改变。
```

**应用的数字和笔记本不同时**

```text
放入鲷鱼示例（33 / 38.5 / 14.94 / 5.2）时，笔记本里重量约 659g，品种是鲷鱼。如果应用给出不同的值，请逐行检查计算式，用简单的话说明原因，并重新给出改好的完整代码。不要改 APP_DATA 的数字。
```

**Colab 出错时**

```text
出现了这个错误。请用两三句简单的话说明原因，并从头到尾重新给出改好的单元格代码。不要改其他单元格，在改过的行加上“# 修改”注释。（粘贴完整的错误信息）
```

**数字和这个页面不同时**

```text
我的结果和标准值不同。标准：准确率 0.775 → 1.0，线性回归 R² 0.896，随机森林 R² 0.953。请逐一确认我的代码里是否都有 random_state=42、test_size=0.25、stratify=y（仅分类）、去掉 Weight 为 0 的行。（粘贴我的代码和输出）
```

## D. 修改报告 · 发表文字

```text
[角色] 你是和我一起修改大学期末项目报告的助教。
[资料] 下面是我在 Colab 中亲自运行得到的数字。（原样粘贴笔记本最后一个单元格的输出）
[请求] 只用这些数字写报告的“分析结果”部分。① 数据一段（条数 · 品种数 · 整理了什么）② 分类结果一段（5 个数字 vs 加上形状比例，考试准确率和五次考试平均一起写）③ 回归结果一段（线性 · 随机森林 · 体积公式的 R² 和平均误差，负数预测的问题）④ 三个局限（鱼 158 条 · 考试用 40 条，一个市场的数据，应用用的是简单规则）⑤ 发表用三行总结。
[条件] 除了我给的数字，不要编造新数字。不知道的内容标注“需要确认”。句子用简单的中文，一句只写一件事。
```

## E. 提交前检查表

- [ ] CSV 是用 files.upload() 上传后读取的（不是网址）
- [ ] 去掉 Weight 0g 的行，用 158 条鱼分析
- [ ] 分类：一起写了准确率、混淆矩阵和五次考试平均
- [ ] 回归：写了 R² 和平均误差（g），并放入实际 vs 预测图
- [ ] 把仪表盘图（dashboard.png）放进了报告
- [ ] 在应用最上面的 MAKER 栏写了姓名 · 学号，徽章 · 制作者卡片 · 页脚里都能看到
- [ ] 在应用里放入鲷鱼示例，得到和笔记本一样的数字（鲷鱼，约 659g）
- [ ] 在报告中写明了 AI 写的部分和我修改的部分

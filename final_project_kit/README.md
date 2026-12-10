# 15층 기말 프로젝트 실습 키트 · 15楼期末项目实践工具包

Fish Market CSV를 **Colab 파일 올리기 모듈**(`files.upload()`)로 읽어 분류 · 회귀 · 시각화를 하고, 마지막에 **만든 사람이 표시되는 독립 HTML 앱**을 만듭니다.
用 **Colab 文件上传模块**（`files.upload()`）读取 Fish Market CSV，做分类 · 回归 · 可视化，最后做出 **显示制作者的独立 HTML 应用**。

웹 페이지 · 网页: [한국어](https://adminmrobo.github.io/python_machine_learning_lab/weeks/w15_final_showcase.html) · [中文](https://adminmrobo.github.io/python_machine_learning_lab/weeks/w15_final_showcase.zh.html)

| 파일 · 文件 | 내용 · 内容 |
|---|---|
| `fish_market.csv` | Fish Market 159줄 (무게 0g 1줄 포함) · 159 行（含重量 0g 的 1 行） |
| `w15_final_kit_ko.ipynb` · `w15_final_kit_zh.ipynb` | 정답 노트북, 실행 결과(기준값) 포함 · 答案笔记本，含运行结果（标准值） — [Colab 한국어](https://colab.research.google.com/github/adminmrobo/python_machine_learning_lab/blob/main/final_project_kit/w15_final_kit_ko.ipynb) · [Colab 中文](https://colab.research.google.com/github/adminmrobo/python_machine_learning_lab/blob/main/final_project_kit/w15_final_kit_zh.ipynb) |
| `w15_prompt_book_ko.md` · `w15_prompt_book_zh.md` | 학생용 프롬프트 — 첫 메시지 · 여섯 단계(짧은 질문 + 이어서 묻기) · 앱 · 점검표 · 学生用提示词 |
| `w15_prompt_book_detail_ko.md` · `_zh.md` | 교수자용 상세판 — 정답 노트북과 같은 결과가 나오도록 설정을 모두 적은 긴 프롬프트 · 教师用详细版 |
| `w15_app_example_ko.html` · `w15_app_example_zh.html` | 앱 프롬프트대로 만든 독립 HTML 앱 예시 (맨 위 `MAKER`에 만든 사람) · 应用示例（最上面的 `MAKER` 填制作者） |
| `app_data.json` | 노트북 12번 셀이 만드는 앱 재료 · 笔记本第 12 个单元格生成的应用材料 |
| `kit_numbers.json` | 노트북을 실제로 실행한 기준값 · 实际运行笔记本得到的标准值 |

| 단계 | 실제로 나온 값 |
|---|---|
| 데이터 | 158마리 · 7품종 (무게 0g 1줄 제외), 공부용 118 / 시험용 40 |
| 분류 | 정확도 0.775 → 모양 비율 3개 더함 1.000 · 다섯 번 시험 평균 0.766 → 0.974 |
| 회귀 | R² 선형 0.896 · 랜덤 포레스트 0.953 · 부피 공식 0.937 / 평균 오차 92.0 · 50.2 · 63.9 g |
| 앱 | 품종 규칙 정확도 0.925 · 무게 ≈ 0.2519 × (길이 × 높이 × 두께) + 13.5 |

다시 만들기 · 重新生成: `python3 build/final_kit.py` → `python3 build/final_app.py` → `python3 build/final_kit_docs.py` → `python3 build/build.py`

#!/usr/bin/env python3
# 15층 키트 — 프롬프트북(.md, 한국어 · 中文)과 키트 README를 kit_prompts.py에서 만든다.
#   python3 build/final_kit_docs.py
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); KIT = os.path.join(ROOT, 'final_project_kit')
G = {}; exec(open(os.path.join(HERE, 'kit_prompts_detail.py'), encoding='utf-8').read(), G)   # 교수자용 상세판
S = {}; exec(open(os.path.join(HERE, 'kit_prompts.py'), encoding='utf-8').read(), S)          # 학생용
N = json.load(open(os.path.join(KIT, 'kit_numbers.json'), encoding='utf-8'))
SITE = 'https://adminmrobo.github.io/python_machine_learning_lab/'
COLAB = 'https://colab.research.google.com/github/adminmrobo/python_machine_learning_lab/blob/main/final_project_kit/'

T = {
'ko': dict(title='15층 기말 프로젝트 — 교수자용 상세판 프롬프트 (한국어)', page='웹 페이지', how='쓰는 법',
  howto=['`fish_market.csv`를 내려받습니다 (이 폴더).', 'Colab에서 새 노트북을 열고, 생성형 AI(ChatGPT · Gemini · Claude 무엇이든) 대화창을 엽니다.',
         '**A. 한 번에 전체** 또는 **B. 단계별** 중 하나를 고릅니다. 처음이면 B를 권합니다.', '받은 코드를 Colab 셀에 붙여 실행하고, 각 단계의 **확인할 것** 숫자와 맞춰 봅니다.',
         '노트북 마지막에 내려받은 `app_data.json`으로 **C. 독립 HTML 앱**을 만듭니다. 앱 맨 위 `MAKER`에 만든 사람 정보를 적습니다.'],
  ref='모든 “확인할 것”은 이 키트의 노트북(`w15_final_kit_ko.ipynb`)을 실제로 실행한 값입니다 (scikit-learn, random_state=42). Colab의 라이브러리 버전에 따라 소수점 끝자리가 조금 다를 수 있습니다.',
  A='A. 한 번에 전체 — 셀 18개짜리 노트북', Anote='답이 길어 중간에 끊기면 “셀 n부터 이어서 써 줘”라고 보냅니다.',
  B='B. 단계별 프롬프트', Bnote='모든 단계는 [역할] · [데이터] · [요청] · [조건] 네 부분입니다. 같은 대화창에서 이어 물으면 AI가 앞의 변수(df, X, y …)를 기억합니다.',
  chk='확인할 것', tip='도움말', C='C. 독립 HTML 앱 — 만든 사람 표시', Cnote='노트북이 내려 준 `app_data.json` 내용을 [자료] 자리에, 내 정보를 [만든 사람] 자리에 넣어 보냅니다. 받은 코드를 메모장에 붙여 `fish_app.html`로 저장하고 더블클릭하면 열립니다. 예시: `w15_app_example_ko.html`.',
  fix='앱을 고칠 때 · 막혔을 때', D='D. 보고서 · 발표 문장 다듬기', E='E. 제출 전 점검표',
  sum='| 단계 | 실제로 나온 값 |\n|---|---|\n| 데이터 | {rows}마리 · {species}품종 (무게 0g 1줄 제외), 공부용 {train} / 시험용 {test} |\n| 분류 | 정확도 {acc5:.3f} → 모양 비율 3개 더함 {acc8:.3f} · 다섯 번 시험 평균 {cv5_mean:.3f} → {cv8_mean:.3f} |\n| 회귀 | R² 선형 {r2_lin} · 랜덤 포레스트 {r2_rf} · 부피 공식 {r2_vol} / 평균 오차 {mae_lin} · {mae_rf} · {mae_vol} g |\n| 앱 | 품종 규칙 정확도 {rule_acc} · 무게 ≈ {k} × (길이 × 높이 × 두께) + {b} |'),
'zh': dict(title='15楼期末项目 — 教师用详细版提示词（中文）', page='网页', how='用法',
  howto=['下载 `fish_market.csv`（本文件夹）。', '在 Colab 中打开新笔记本，并打开生成式 AI（ChatGPT · Gemini · Claude 都行）的对话窗口。',
         '在 **A. 一次完成全部** 和 **B. 分步** 中选一个。第一次做建议选 B。', '把收到的代码粘贴到 Colab 单元格运行，和每一步的 **要确认的事** 中的数字核对。',
         '用笔记本最后下载的 `app_data.json` 做 **C. 独立 HTML 应用**。在应用最上面的 `MAKER` 里填写制作者信息。'],
  ref='所有“要确认的事”都是实际运行本工具包笔记本（`w15_final_kit_zh.ipynb`）得到的值（scikit-learn，random_state=42）。根据 Colab 的库版本，小数最后几位可能稍有不同。',
  A='A. 一次完成全部 — 18 个单元格的笔记本', Anote='回答太长中途断开时，发送“从单元格 n 接着写”。',
  B='B. 分步提示词', Bnote='每一步都分 [角色] · [数据] · [请求] · [条件] 四部分。在同一个对话窗口接着问，AI 会记住前面的变量（df、X、y …）。',
  chk='要确认的事', tip='提示', C='C. 独立 HTML 应用 — 显示制作者', Cnote='把笔记本下载的 `app_data.json` 内容放到 [资料] 处，把我的信息放到 [制作者] 处再发送。把收到的代码粘贴到记事本，保存为 `fish_app.html`，双击就能打开。示例：`w15_app_example_zh.html`。',
  fix='修改应用时 · 卡住时', D='D. 修改报告 · 发表文字', E='E. 提交前检查表',
  sum='| 步骤 | 实际得到的值 |\n|---|---|\n| 数据 | {rows} 条 · {species} 个品种（去掉重量 0g 的 1 行），学习用 {train} / 考试用 {test} |\n| 分类 | 准确率 {acc5:.3f} → 加上 3 个形状比例 {acc8:.3f} · 五次考试平均 {cv5_mean:.3f} → {cv8_mean:.3f} |\n| 回归 | R² 线性 {r2_lin} · 随机森林 {r2_rf} · 体积公式 {r2_vol} / 平均误差 {mae_lin} · {mae_rf} · {mae_vol} g |\n| 应用 | 品种规则准确率 {rule_acc} · 重量 ≈ {k} × (长度 × 高度 × 厚度) + {b} |'),
}


def block(txt):
    return '```text\n' + txt + '\n```\n'


def book(lg):
    t = T[lg]; out = ['# ' + t['title'], '',
        '%s: %sweeks/w15_final_showcase%s.html · Colab: %sw15_final_kit_%s.ipynb' % (t['page'], SITE, '' if lg == 'ko' else '.zh', COLAB, lg), '',
        '## ' + t['how'], ''] + ['%d. %s' % (i + 1, s) for i, s in enumerate(t['howto'])] + ['', t['sum'].format(**N), '', '> ' + t['ref'], '',
        '## ' + t['A'], '', t['Anote'], '', block(G['FULL'][lg]), '## ' + t['B'], '', t['Bnote'], '']
    for s in G['STEPS']:
        out += ['### ' + s['title'][lg], '', block('\n'.join([G['ROLE'][lg], G['DATA'][lg], s['req'][lg], G['COND'][lg]])),
                '**%s**' % t['chk'], ''] + ['- ' + c for c in s['check'][lg]] + ['', '**%s** %s' % (t['tip'], s['tip'][lg]), '']
    out += ['## ' + t['C'], '', t['Cnote'], '', block(G['APP'][lg]), '### ' + t['fix'], '']
    for ti, p in G['FIX']:
        out += ['**%s**' % ti[lg], '', block(p[lg])]
    out += ['## ' + t['D'], '', block(G['REPORT'][lg]), '## ' + t['E'], ''] + ['- [ ] ' + c for c in G['CHECK'][lg]] + ['']
    return '\n'.join(out)


ST = {
'ko': dict(title='15층 기말 프로젝트 — 학생용 프롬프트 (한국어)', page='웹 페이지',
  intro=['생성형 AI(ChatGPT · Gemini · Claude 무엇이든)와 **같은 대화창**에서 처음부터 끝까지 이어 갑니다.', '① 처음 한 번 보내는 말 → ② 여섯 단계마다 짧은 질문 → 실행 → 필요한 것만 **이어서 물어보기** → ③ 앱 만들기.',
         '숫자는 AI가 고른 모델에 따라 달라집니다. **확인할 것**의 범위 안에 들면 됩니다. 괄호 속 값은 정답 노트북(`w15_final_kit_ko.ipynb`)의 기준값입니다.', '설정을 모두 적은 긴 프롬프트는 교수자용 상세판(`w15_prompt_book_detail_ko.md`)에 있습니다.'],
  start='① 처음 한 번 — 대화를 시작하는 말', steps='② 여섯 단계', more='이어서 물어보기', chk='확인할 것', tip='도움말',
  app='③ 독립 HTML 앱 — 만든 사람 표시', appnote='6단계에서 내려받은 JSON 내용을 맨 끝에 붙이고, ○○○ 자리에 내 이름과 학번을 적어 보냅니다. 받은 코드를 메모장에 붙여 `fish_app.html`로 저장하고 더블클릭하면 열립니다. 예시: `w15_app_example_ko.html`.',
  fix='막혔을 때', rep='보고서 문장 다듬기', chk2='제출 전 점검표'),
'zh': dict(title='15楼期末项目 — 学生用提示词（中文）', page='网页',
  intro=['和生成式 AI（ChatGPT · Gemini · Claude 都行）在**同一个对话窗口**里从头做到尾。', '① 先发一次开场白 → ② 六个步骤各发一个简短的问题 → 运行 → 只挑需要的**接着问** → ③ 做应用。',
         '数字因 AI 选的模型而不同。落在**要确认的事**的范围内就行。括号里的值是答案笔记本（`w15_final_kit_zh.ipynb`）的标准值。', '把设置全部写出来的长提示词在教师用详细版（`w15_prompt_book_detail_zh.md`）里。'],
  start='① 先发一次 — 开始对话的话', steps='② 六个步骤', more='接着问', chk='要确认的事', tip='提示',
  app='③ 独立 HTML 应用 — 显示制作者', appnote='把第 6 步下载的 JSON 内容贴在最后，在 ○○○ 处写上我的姓名和学号再发送。把收到的代码粘贴到记事本，保存为 `fish_app.html`，双击就能打开。示例：`w15_app_example_zh.html`。',
  fix='卡住时', rep='修改报告文字', chk2='提交前检查表'),
}

def student(lg):
    t = ST[lg]; out = ['# ' + t['title'], '', '%s: %sweeks/w15_final_showcase%s.html' % (t['page'], SITE, '' if lg == 'ko' else '.zh'), '']
    out += ['- ' + x for x in t['intro']] + ['', '## ' + t['start'], '', block(S['START'][lg]), '## ' + t['steps'], '']
    for s in S['STEPS']:
        out += ['### ' + s['title'][lg], '', block(s['ask'][lg]), '**%s**' % t['more'], ''] + ['%d. %s' % (i + 1, x) for i, x in enumerate(s['more'][lg])]
        out += ['', '**%s**' % t['chk'], ''] + ['- ' + c for c in s['check'][lg]] + ['', '**%s** %s' % (t['tip'], s['tip'][lg]), '']
    out += ['## ' + t['app'], '', t['appnote'], '', block(S['APP'][lg]), '**%s**' % t['more'], ''] + ['%d. %s' % (i + 1, x) for i, x in enumerate(S['APP_MORE'][lg])]
    out += ['', '**%s**' % t['chk'], ''] + ['- ' + c for c in S['APP_CHECK'][lg]] + ['', '### ' + t['fix'], '']
    for ti, p in S['FIX']:
        out += ['**%s**' % ti[lg], '', block(p[lg])]
    out += ['## ' + t['rep'], '', block(S['REPORT'][lg]), '## ' + t['chk2'], ''] + ['- [ ] ' + c for c in S['CHECK'][lg]] + ['']
    return '\n'.join(out)


README = '''# 15층 기말 프로젝트 실습 키트 · 15楼期末项目实践工具包

Fish Market CSV를 **Colab 파일 올리기 모듈**(`files.upload()`)로 읽어 분류 · 회귀 · 시각화를 하고, 마지막에 **만든 사람이 표시되는 독립 HTML 앱**을 만듭니다.
用 **Colab 文件上传模块**（`files.upload()`）读取 Fish Market CSV，做分类 · 回归 · 可视化，最后做出 **显示制作者的独立 HTML 应用**。

웹 페이지 · 网页: [한국어](%sweeks/w15_final_showcase.html) · [中文](%sweeks/w15_final_showcase.zh.html)

| 파일 · 文件 | 내용 · 内容 |
|---|---|
| `fish_market.csv` | Fish Market 159줄 (무게 0g 1줄 포함) · 159 行（含重量 0g 的 1 行） |
| `w15_final_kit_ko.ipynb` · `w15_final_kit_zh.ipynb` | 정답 노트북, 실행 결과(기준값) 포함 · 答案笔记本，含运行结果（标准值） — [Colab 한국어](%sw15_final_kit_ko.ipynb) · [Colab 中文](%sw15_final_kit_zh.ipynb) |
| `w15_prompt_book_ko.md` · `w15_prompt_book_zh.md` | 학생용 프롬프트 — 첫 메시지 · 여섯 단계(짧은 질문 + 이어서 묻기) · 앱 · 점검표 · 学生用提示词 |\n| `w15_prompt_book_detail_ko.md` · `_zh.md` | 교수자용 상세판 — 정답 노트북과 같은 결과가 나오도록 설정을 모두 적은 긴 프롬프트 · 教师用详细版 |
| `w15_app_example_ko.html` · `w15_app_example_zh.html` | 앱 프롬프트대로 만든 독립 HTML 앱 예시 (맨 위 `MAKER`에 만든 사람) · 应用示例（最上面的 `MAKER` 填制作者） |
| `app_data.json` | 노트북 12번 셀이 만드는 앱 재료 · 笔记本第 12 个单元格生成的应用材料 |
| `kit_numbers.json` | 노트북을 실제로 실행한 기준값 · 实际运行笔记本得到的标准值 |

%s

다시 만들기 · 重新生成: `python3 build/final_kit.py` → `python3 build/final_app.py` → `python3 build/final_kit_docs.py` → `python3 build/build.py`
''' % (SITE, SITE, COLAB, COLAB, T['ko']['sum'].format(**N))

for lg in ('ko', 'zh'):
    open(os.path.join(KIT, 'w15_prompt_book_%s.md' % lg), 'w', encoding='utf-8').write(student(lg))
    open(os.path.join(KIT, 'w15_prompt_book_detail_%s.md' % lg), 'w', encoding='utf-8').write(book(lg))
open(os.path.join(KIT, 'README.md'), 'w', encoding='utf-8').write(README)
print('ok')

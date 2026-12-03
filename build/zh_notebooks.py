# 중국어판 Colab 노트북 — 생성형 AI 실습 카드를 중국어로 옮겨 실제로 실행하고 notebooks/colab/wNN_ai_practice.zh.ipynb 로 저장한다.
# 제목·프롬프트·박사의 판단은 언어팩 번역 메모리(langpack/work/zh/tm.json)에서, 코드 속 한국어 출력 글은 아래 ZH_CODE 표로 바꾼다.
# 사용: python3 build/zh_notebooks.py 11   (층 번호, 여러 개 가능)
import io, os, sys, json, base64, contextlib, platform, html
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd, sklearn, numpy
sys.path.insert(0, os.path.dirname(__file__))
from aicards import CARDS, DATA

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NB = os.path.join(ROOT, 'notebooks', 'colab')
TM = json.load(open(os.path.join(ROOT, 'langpack', 'work', 'zh', 'tm.json'), encoding='utf-8'))
ZH_CODE = [  # 긴 것부터
    ('# 무게 0g 기록 빼기', '# 去掉重量 0g 的记录'), ('# 단위 맞추기(표준화)', '# 统一单位（标准化）'), ('# 매대 A·B·C에서 손님이 살 확률 (AI는 모른다)', '# 摊位 A·B·C 顾客购买的概率（AI 不知道）'), ('# 탐험 비율: 10%는 아무 매대나 시도', '# 探索比例：10% 随便试一个摊位'), ('# 매대별로 고른 횟수', '# 每个摊位被选的次数'), ('# 매대별 평균 보상(추정)', '# 每个摊位的平均奖励（估计）'), ('# 팔리면 1, 아니면 0', '# 卖出 1，否则 0'), ('# 평균을 조금씩 고치기', '# 一点点修正平均'), ('"추정 확률:"', '"估计概率:"'), ('"고른 횟수:"', '"选择次数:"'), ('"총 판매:"', '"总销量:"'), ('# 15번 위치 = 창고(+1), 5번 위치 = 물웅덩이(−1)', '# 15 号位置 = 仓库（+1），5 号位置 = 水坑（−1）'), ('# 행동 0~3: 위, 아래, 왼쪽, 오른쪽', '# 动作 0~3：上、下、左、右'), ('# Q표: 위치 16곳 × 행동 4가지', '# Q表：16 个位置 × 4 种动作'), ('# 300판 연습', '# 练习 300 局'), ('# ^ 위  v 아래  < 왼쪽  > 오른쪽', '# ^ 上  v 下  < 左  > 右'), ('"처음 20판 평균 걸음:"', '"前 20 局平均步数:"'), ('"/ 마지막 20판:"', '"/ 最后 20 局:"'), ('# 사전 믿음: "반반쯤일 것"', '# 先验信念："大概一半一半"'), ('# 손님 20명: 만족 15, 불만 5', '# 顾客 20 人：满意 15，不满 5'), ('# 사후 = 사전 + 증거', '# 后验 = 先验 + 证据'), ('"사전 평균:"', '"先验平均:"'), ('"사후 평균:"', '"后验平均:"'), ('"95% 구간:"', '"95% 区间:"'), ('# 단어마다 몇 번 나왔는지 센다', '# 数每个单词出现了几次'), 
    ('마리 / 무게 0g 기록:', '条 / 重量0g记录:'), ('전체:', '全部:'), ('평균 무게(g)', '平均重量(g)'), ('마리 수', '条数'), ('"마리"', '"条"'),
    ('시험 평균 오차(g)', '测试平均误差(g)'), ('학습 R2', '训练 R2'), ('시험 R2', '测试 R2'),
    ('나무 깊이 3', '深度3的树'), ('나무 제한 없음', '不限深度的树'), ('숲 300그루', '300棵树的森林')]

def zh(ko):
    v = TM.get(ko)
    if v is None: raise SystemExit('번역 메모리에 없음: ' + ko[:60])
    return v

_read = pd.read_csv
def read_csv(p, *a, **k):
    if isinstance(p, str) and p.startswith(DATA): p = os.path.join(ROOT, 'data', p[len(DATA):])
    return _read(p, *a, **k)
pd.read_csv = read_csv
plt.rcParams.update({'figure.figsize': (6.4, 3.8), 'figure.dpi': 100})

def md(s): return {'cell_type': 'markdown', 'metadata': {}, 'source': s.splitlines(True)}
env = 'Python %s · pandas %s · scikit-learn %s · NumPy %s · matplotlib %s' % (platform.python_version(), pd.__version__, sklearn.__version__, numpy.__version__, matplotlib.__version__)
for num in sys.argv[1:]:
    cells = [md('# %s层 · 生成式 AI 实习\n\n把提示词发给 AI 后得到的 Python 代码。请从上到下依次运行各单元格。\n数据直接从 GitHub 仓库读取。\n\n保存的结果是用 %s 运行的。在 Colab 中，小数点可能因库版本不同而略有差异。' % (int(num), env))]
    for k in (1, 2):
        c = CARDS[(num, k)]
        code = c['code']
        for a, b in ZH_CODE: code = code.replace(a, b)
        shots, buf = [], io.StringIO()
        def show(*a, **kw):
            fig = plt.gcf(); fig.tight_layout(); b = io.BytesIO(); fig.savefig(b, format='png', dpi=100); plt.close(fig); shots.append(base64.b64encode(b.getvalue()).decode())
        plt.show = show
        with contextlib.redirect_stdout(buf): exec(compile(code, 'zh_card_%s_%d' % (num, k), 'exec'), {'__name__': '__main__'})
        prompt = html.unescape(zh(c['prompt'].replace('\n', '<br>'))).replace('<br>', '\n')
        cells.append(md('## 实习 %d · %s\n\n**提示词**\n\n' % (k, zh(c['title'])) + '\n'.join('> ' + l for l in prompt.split('\n'))))
        outs = []
        if buf.getvalue().strip(): outs.append({'output_type': 'stream', 'name': 'stdout', 'text': buf.getvalue().splitlines(True)})
        for s in shots: outs.append({'output_type': 'display_data', 'metadata': {}, 'data': {'image/png': s, 'text/plain': ['<Figure>']}})
        cells.append({'cell_type': 'code', 'execution_count': None, 'metadata': {}, 'outputs': outs, 'source': code.splitlines(True)})
        if c.get('judge'): cells.append(md('**博士的一句话判断** — ' + zh(c['judge'])))
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'name': 'python'}, 'colab': {'provenance': []}}, 'nbformat': 4, 'nbformat_minor': 5}
    out = os.path.join(NB, 'w%s_ai_practice.zh.ipynb' % num)
    json.dump(nb, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(out, len(cells), 'cells')

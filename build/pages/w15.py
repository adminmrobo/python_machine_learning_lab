# 15층 — 기말 점검실: 최종 프로젝트 실습 키트 (kind='kit')
# 원고: build/kit_prompts.py (프롬프트 풀 버전, 한국어 · 中文) · 숫자: final_project_kit/kit_numbers.json (실제 실행값)
import os as _os, json as _json
_B = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_g = {}; exec(open(_os.path.join(_B, 'kit_prompts.py'), encoding='utf-8').read(), _g)
N = _json.load(open(_os.path.join(_os.path.dirname(_B), 'final_project_kit', 'kit_numbers.json'), encoding='utf-8'))
GH = 'https://github.com/adminmrobo/python_machine_learning_lab'
RAW = 'https://raw.githubusercontent.com/adminmrobo/python_machine_learning_lab/main/final_project_kit/'
COLAB = 'https://colab.research.google.com/github/adminmrobo/python_machine_learning_lab/blob/main/final_project_kit/'
PG = 'https://adminmrobo.github.io/python_machine_learning_lab/final_project_kit/'
K = 'ko'

def _pre(txt, pid):
    return ('<div class="kp" id="%s"><div class="kph"><span>프롬프트 — 그대로 복사해 생성형 AI에게</span><button type="button" class="cp" data-for="%s-t">복사</button></div>'
            '<pre class="prm" id="%s-t">%s</pre></div>') % (pid, pid, pid, E(txt))

def _more(items, pid):
    return '<ol class="kmore">%s</ol>' % ''.join('<li><span id="%s%d">%s</span> <button type="button" class="cp sm" data-for="%s%d">복사</button></li>' % (pid, i, E(x), pid, i) for i, x in enumerate(items))

def _step(s):
    return ('<div class="kstep" id="%s"><h3><span class="kst">%s</span>%s</h3>%s'
            '<p class="kml"><b>이어서 물어보기</b> — 답을 받고 실행한 뒤, 궁금한 것부터 하나씩</p>%s'
            '<div class="kchk"><b>확인할 것</b><ul>%s</ul></div><p class="ktip"><b>도움말</b> %s</p></div>') % (
        s['id'], E(s['stage'][K]), E(s['title'][K]), _pre(s['ask'][K], s['id'] + 'p'), _more(s['more'][K], s['id'] + 'm'),
        ''.join('<li>%s</li>' % E(c) for c in s['check'][K]), E(s['tip'][K]))

_files = [
 ('데이터', 'fish_market.csv', 'Fish Market 159줄 (무게 0g 1줄 포함 — 정리 실습용)', '<a class="kbtn" href="../final_project_kit/fish_market.csv" download>CSV 내려받기</a>'),
 ('정답 노트북 · 한국어', 'w15_final_kit_ko.ipynb', '파일 올리기 → 분류 → 회귀 → 대시보드 → 앱 재료, 실행 결과(기준값) 포함', '<a class="kbtn" href="%sw15_final_kit_ko.ipynb" target="_blank" rel="noopener">Colab에서 열기</a>' % COLAB),
 ('정답 노트북 · 中文', 'w15_final_kit_zh.ipynb', '같은 노트북의 중국어판', '<a class="kbtn" href="%sw15_final_kit_zh.ipynb" target="_blank" rel="noopener">Colab에서 열기</a>' % COLAB),
 ('프롬프트북 · 한국어', 'w15_prompt_book_ko.md', '이 페이지의 학생용 프롬프트 전체를 한 파일로', '<a class="kbtn" href="%s/blob/main/final_project_kit/w15_prompt_book_ko.md" target="_blank" rel="noopener">열기</a>' % GH),
 ('프롬프트북 · 中文', 'w15_prompt_book_zh.md', '중국어판 프롬프트 전체', '<a class="kbtn" href="%s/blob/main/final_project_kit/w15_prompt_book_zh.md" target="_blank" rel="noopener">열기</a>' % GH),
 ('교수자용 상세판', 'w15_prompt_book_detail_ko.md · _zh.md', '정답 노트북과 같은 결과가 나오도록 설정을 모두 적은 긴 프롬프트 (수업 준비 · 채점 참고용)', '<a class="kbtn" href="%s/blob/main/final_project_kit/w15_prompt_book_detail_ko.md" target="_blank" rel="noopener">한국어</a> <a class="kbtn" href="%s/blob/main/final_project_kit/w15_prompt_book_detail_zh.md" target="_blank" rel="noopener">中文</a>' % (GH, GH)),
 ('앱 예시 · 한국어', 'w15_app_example_ko.html', '앱 프롬프트대로 만든 독립 HTML 앱 (만든 사람 정보 비어 있음)', '<a class="kbtn" href="../final_project_kit/w15_app_example_ko.html" target="_blank" rel="noopener">앱 열기</a>'),
 ('앱 예시 · 中文', 'w15_app_example_zh.html', '중국어판 앱 예시', '<a class="kbtn" href="../final_project_kit/w15_app_example_zh.html" target="_blank" rel="noopener">앱 열기</a>'),
 ('앱 재료', 'app_data.json', '노트북 12번 셀이 만드는 숫자 (앱 프롬프트에 붙여 넣는 것)', '<a class="kbtn" href="../final_project_kit/app_data.json" download>JSON 내려받기</a>'),
]

_body = (
'<section class="level" id="kit"><div class="wrap"><h2>키트 구성 — 여기서 시작합니다</h2>'
'<p>기말 프로젝트는 <b>Fish Market 데이터 하나로 분류 · 회귀 · 시각화를 하고, 결과를 독립 HTML 앱으로 만드는 것</b>까지입니다. 데이터는 인터넷 주소가 아니라 <b>내려받은 CSV를 Colab의 파일 올리기 모듈로 올려서</b> 읽습니다. 모든 파일은 한국어판과 중국어판이 있습니다.</p>'
'<div class="tbl"><table><thead><tr><th>무엇</th><th>파일</th><th>내용</th><th></th></tr></thead><tbody>%s</tbody></table></div>'
'%s</div></section>'
) % (''.join('<tr><td style="white-space:nowrap"><b>%s</b></td><td><code>%s</code></td><td>%s</td><td style="white-space:nowrap">%s</td></tr>' % (E(a), E(b), E(c), d) for a, b, c, d in _files),
     say('asst', 'smile', '두 가지 길이 있어요. <b>① 노트북 그대로 따라가기</b> — Colab에서 열고 위에서부터 실행하면 끝까지 갑니다. <b>② 생성형 AI와 대화하며 직접 만들기</b> — 아래의 짧은 질문을 보내고, 궁금한 것을 이어서 물어보며 만듭니다. 나온 숫자는 “확인할 것”의 범위와 맞춰 봅니다. 프로젝트로 낼 것은 ② 쪽이고, 정답 노트북은 막혔을 때 보는 기준입니다.'))

_flow = ('<section class="level" id="flow"><div class="wrap"><h2>순서 한눈에</h2>'
 '<div class="flow"><span class="chip">① CSV 올리기</span><span class="arr">→</span><span class="chip">② 둘러보기 · 정리</span><span class="arr">→</span><span class="chip">③ 데이터 그림</span><span class="arr">→</span><span class="chip">④ 분류 — 품종</span><span class="arr">→</span><span class="chip">⑤ 회귀 — 무게</span><span class="arr">→</span><span class="chip">⑥ 결과 대시보드</span><span class="arr">→</span><span class="chip">⑦ 앱 재료 JSON</span><span class="arr">→</span><span class="chip">⑧ 독립 HTML 앱 · 만든 사람 표시</span></div>'
 '<div class="tbl"><table><thead><tr><th>단계</th><th>정답(맞힐 것)</th><th>모델</th><th>짧게 물었을 때 나오는 범위 (정답 노트북 값)</th></tr></thead><tbody>'
 '<tr><td>분류</td><td>품종 7가지 (이름)</td><td>랜덤 포레스트 분류</td><td>정확도 0.65 ~ 0.88 (%.3f) · 몸 모양 숫자를 더하면 대개 올라감 (%.3f, 다섯 번 시험 평균 %.3f → %.3f)</td></tr>'
 '<tr><td>회귀</td><td>무게 (g, 숫자)</td><td>선형 회귀 · 랜덤 포레스트 회귀 · 부피 공식</td><td>R² 선형 0.86 ~ 0.91 · 랜덤 포레스트 0.95 안팎 (%.3f · %.3f · 부피 공식 %.3f / 평균 오차 %.1f · %.1f · %.1f g)</td></tr>'
 '<tr><td>앱</td><td>품종 · 무게</td><td>가장 닮은 품종 평균 + 부피 공식</td><td>AI가 고른 간단한 방식에 따라 다름 (품종 %.3f · 무게 ≈ %.4f × (길이 × 높이 × 두께) + %.1f)</td></tr>'
 '</tbody></table></div><p style="font-size:14px;color:#5b6874">범위는 같은 데이터에 흔히 쓰는 모델(랜덤 포레스트 · 결정 나무 · 최근접 이웃 · 로지스틱 회귀)과 나누는 비율(20 ~ 30%%)을 바꿔 가며 직접 돌려 본 값입니다. 괄호 안은 정답 노트북: 데이터 %d마리(무게 0g 1줄 제외) · 공부용 %d마리 / 시험용 %d마리 · random_state=42.</p></div></section>') % (
 N['acc5'], N['acc8'], N['cv5_mean'], N['cv8_mean'], N['r2_lin'], N['r2_rf'], N['r2_vol'], N['mae_lin'], N['mae_rf'], N['mae_vol'], N['rule_acc'], N['k'], N['b'], N['rows'], N['train'], N['test'])

_upload = ('<section class="level" id="upload"><div class="wrap"><h2>CSV 올리기 — Colab 파일 올리기 모듈</h2>'
 '<p>Colab은 인터넷에 있는 가상 컴퓨터라서, 내 컴퓨터의 파일을 바로 읽지 못합니다. 그래서 <code>files.upload()</code>로 파일을 <b>올려 보내는</b> 단계가 필요합니다.</p>'
 '<div class="kp"><div class="kph"><span>노트북 1번 셀과 같은 코드</span><button type="button" class="cp" data-for="up-t">복사</button></div><pre class="prm" id="up-t">%s</pre></div>'
 '<div class="tbl"><table><thead><tr><th>줄</th><th>하는 일</th></tr></thead><tbody>'
 '<tr><td><code>files.upload()</code></td><td>[파일 선택] 버튼을 띄우고, 고른 파일을 Colab에 올립니다. 올린 파일은 <b>{파일 이름: 내용}</b> 묶음으로 돌아옵니다.</td></tr>'
 '<tr><td><code>list(uploaded.keys())[0]</code></td><td>묶음에서 첫 번째 파일 이름을 꺼냅니다. 파일 이름이 <code>fish_market (1).csv</code>처럼 바뀌어도 그대로 읽힙니다.</td></tr>'
 '<tr><td><code>pd.read_csv(file_name)</code></td><td>올린 CSV를 표(데이터프레임)로 읽습니다.</td></tr></tbody></table></div>'
 '%s%s</div></section>') % (E('from google.colab import files       # Colab에 파일을 올리고 내려받는 도구\nimport pandas as pd                  # 표를 다루는 도구\n\nuploaded = files.upload()               # ① 버튼이 나오면 CSV 파일을 고릅니다\nfile_name = list(uploaded.keys())[0]    # ② 올린 파일의 이름을 기억합니다\ndf = pd.read_csv(file_name)             # ③ CSV를 표로 읽습니다\nprint("올린 파일:", file_name)\nprint("행(물고기 수), 열(항목 수):", df.shape)\ndf.head()                               # ④ 앞의 다섯 줄만 보기'),
 say('robo', 'calc', '런타임이 끊기면 올린 파일이 사라진다고? 그럼 처음부터 다시 해야 해?'),
 say('doc', 'front', '파일 올리는 셀부터 다시 실행하면 됩니다. 셀은 위에서부터 차례로 — 중간부터 실행하면 “df가 없다”는 오류가 납니다.'))

_start = ('<section class="level" id="start"><div class="wrap"><h2>처음 한 번 — 대화를 시작하는 말</h2>'
 '<p>새 대화창을 열고 이 말을 먼저 보냅니다. 내가 누구인지, 무슨 데이터인지, 코드를 어떻게 받고 싶은지를 한 번만 말해 두면, 뒤의 질문은 짧아도 됩니다. 프로젝트가 끝날 때까지 <b>같은 대화창</b>에서 이어 물으세요 — AI가 앞에서 만든 표와 모델을 기억합니다.</p>%s%s</div></section>') % (
 _pre(_g['START'][K], 'startp'), say('asst', 'smile', '말투는 바꿔도 됩니다. 꼭 넣을 것은 네 가지 — <b>초보자라는 것, Colab에 파일을 올린다는 것, 결과가 매번 같게, 그림 글자는 영어로</b>.'))

_steps = ('<section class="level" id="steps"><div class="wrap"><h2>여섯 단계 — 짧게 묻고, 이어서 묻기</h2>'
 '<p>단계마다 짧은 질문 하나를 보내고 → 받은 코드를 Colab에서 실행하고 → 궁금한 것을 <b>이어서 물어보기</b>로 더 묻습니다. 이어 묻기는 전부 할 필요 없고, 내 프로젝트에 필요한 것만 고릅니다. 숫자는 AI가 고른 모델에 따라 달라지니 <b>확인할 것</b>의 범위 안에 들면 됩니다.</p>%s</div></section>') % ''.join(_step(s) for s in _g['STEPS'])

_dash = ('<section class="level" id="dash"><div class="wrap"><h2>분석 결과 대시보드 — 이렇게 나오면 성공</h2>'
 '<figure class="kfig"><img src="../assets/img/kit/w15_dashboard.webp" width="1950" height="1500" loading="lazy" decoding="async" alt="2×2 대시보드: 품종별 마리 수 막대, 정확도 1.000 혼동 행렬, 실제 대 예측 무게 산점도(랜덤 포레스트 R² 0.953과 부피 공식), 특성 중요도(HeightRatio와 TailRatio가 1 · 2위)"><figcaption>노트북 10번 셀의 실제 출력 (dashboard.png)</figcaption></figure>'
 '%s</div></section>') % say('sia', 'think', '왼쪽 아래 그림이 보고서의 핵심이에요. 점이 점선에 붙어 있을수록 무게를 잘 맞힌 거고, 큰 물고기일수록 점이 점선에서 멀어집니다 — 오차가 무게에 따라 커진다는 뜻이죠.')

_app = ('<section class="level" id="app"><div class="wrap"><h2>마지막 — 독립 HTML 앱 만들기 (만든 사람 표시)</h2>'
 '<p>6단계에서 내려받은 JSON 파일을 열어 내용을 복사하고, 아래 질문의 맨 끝에 붙여 보냅니다. ○○○ 자리에 내 이름과 학번을 적으세요. 받은 코드를 메모장에 붙여 <code>fish_app.html</code>로 저장하고 더블클릭하면 브라우저에서 열립니다. 파이썬도 인터넷도 필요 없습니다.</p>%s'
 '<p class="kml"><b>이어서 물어보기</b> — 앱을 열어 보고, 부족한 것부터</p>%s'
 '<div class="kchk"><b>확인할 것</b><ul>%s</ul></div>'
 '<h3>만든 사람이 보이는 곳</h3><div class="tbl"><table><thead><tr><th>곳</th><th>보이는 모습</th></tr></thead><tbody>'
 '<tr><td>① 머리글</td><td>“만든 사람 · 이름 (학번)” — 이름이 비어 있으면 빨간 경고</td></tr>'
 '<tr><td>② 제작자 카드</td><td>이름 · 학번 · 학과 · 과목 · 만든 날 · AI 도움</td></tr>'
 '<tr><td>③ 바닥글</td><td>© 연도 이름 · 과목</td></tr><tr><td>④ 탭 제목</td><td>“물고기 판별기 — 이름”</td></tr><tr><td>⑤ 인쇄 · PDF</td><td>머리글 · 카드 · 바닥글이 함께 인쇄됨</td></tr>'
 '</tbody></table></div><p>첫 질문으로 ①과 ③이 생기고, 이어서 묻기로 ② · ④ · ⑤를 더합니다. 다섯 곳 모두 코드 맨 위 한 곳(예: <code>const MAKER = {…}</code>)에서 나오게 해 달라고 하면, 이름을 고칠 때 그 한 줄만 바꾸면 됩니다.</p>'
 '<div class="kchk"><b>앱 예시 — 이 질문들로 만든 결과</b><ul><li><a href="../final_project_kit/w15_app_example_ko.html" target="_blank" rel="noopener">한국어 앱 예시 열기</a> · <a href="../final_project_kit/w15_app_example_zh.html" target="_blank" rel="noopener">中文 앱 예시 열기</a> — 만든 사람 정보가 비어 있어 빨간 배지가 보입니다.</li>'
 '<li>도미 예시: 품종 도미, 무게 약 659 g · 품종 규칙 시험 정확도 %.1f%% · 무게 공식 R² %.3f</li></ul></div>'
 '<figure class="kfig"><img src="../assets/img/kit/w15_app_example.webp" width="1100" height="1555" loading="lazy" decoding="async" alt="물고기 판별기 앱 예시 화면: 머리글 오른쪽 만든 사람 배지, 입력 슬라이더 네 개, 품종 예측 도미와 닮은 정도 막대, 무게 659 g, 모양 지도, 이 앱의 모델 상자와 제작자 카드"><figcaption>앱 예시 화면 (만든 사람 정보에 예시 이름을 넣은 모습)</figcaption></figure>'
 '<h3>막혔을 때</h3>%s</div></section>') % (
 _pre(_g['APP'][K], 'appp'), _more(_g['APP_MORE'][K], 'appm'), ''.join('<li>%s</li>' % E(c) for c in _g['APP_CHECK'][K]), N['rule_acc'] * 100, N['r2_vol'],
 ''.join('<div class="kstep"><h3><span class="kst">도움</span>%s</h3>%s</div>' % (E(tt[K]), _pre(p[K], 'fix%d' % i)) for i, (tt, p) in enumerate(_g['FIX'])))

_report = ('<section class="level" id="report"><div class="wrap"><h2>보고서 · 발표 문장 다듬기</h2>'
 '<p>내가 얻은 결과 숫자(정확도, R², 평균 오차 등)를 모아 붙여 보내면, 그 숫자만으로 보고서 “분석 결과”의 초안을 받습니다. 초안은 반드시 내 말로 다시 씁니다.</p>%s</div></section>') % _pre(_g['REPORT'][K], 'repp')

_check = ('<section class="level" id="check"><div class="wrap"><h2>제출 전 점검표</h2><ul class="kcheck">%s</ul>%s</div></section>') % (
 ''.join('<li><label><input type="checkbox"> %s</label></li>' % E(c) for c in _g['CHECK'][K]),
 say('doc', 'think', 'AI가 쓴 코드라도 <b>실행해서 나온 숫자만</b> 믿습니다. 그리고 앱에 내 이름을 다는 것은 “이 숫자를 내가 확인했다”는 서명입니다.'))

_js = '''<script>document.addEventListener("click",function(e){var b=e.target.closest(".cp");if(!b)return;var t=document.getElementById(b.dataset.for).innerText;
var done=function(){var o=b.textContent;b.textContent="✓";setTimeout(function(){b.textContent=o},1200)};
if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(done,function(){})}else{var a=document.createElement("textarea");a.value=t;document.body.appendChild(a);a.select();try{document.execCommand("copy");done()}catch(x){}a.remove()}});</script>'''

PAGE = dict(num='15', slug='final_showcase', kind='kit', short='15층',
 title='기말 점검실 — 최종 프로젝트 실습 키트', toc='Fish Market CSV를 올려 분류 · 회귀 · 시각화, 마지막에 만든 사람이 표시되는 독립 HTML 앱까지',
 kicker='파이썬 머신러닝 · 15층 점검실 · 15주차 · 기말 프로젝트',
 desc='파이썬 머신러닝 15주차 기말 프로젝트 실습 키트: Colab 파일 올리기 모듈로 Fish Market CSV를 읽어 분류 · 회귀 · 시각화를 하고, 만든 사람이 표시되는 독립 HTML 앱까지 만드는 프롬프트 풀 버전과 노트북(한국어 · 中文).',
 cover_alt='공사 중인 옥상 15층. 조명이 달린 무대 틀 아래 연구소 식구들이 서 있는 픽셀 그림',
 lead='1층부터 14층까지 배운 것을 한 데이터로 묶습니다. <b>CSV를 올리고 → 품종을 맞히고(분류) → 무게를 맞히고(회귀) → 그림으로 보여 주고 → 내 이름이 달린 앱</b>으로 만듭니다. 코드는 몰라도 됩니다. 짧은 질문을 보내고, 궁금한 것을 이어서 물으며, 나온 숫자를 이 페이지의 범위와 맞춰 보면 됩니다.',
 stats=[('%d마리 · 7품종' % N['rows'], 'Fish Market, 무게 0g 1줄을 빼고'), ('%.3f → %.3f' % (N['acc5'], N['acc8']), '분류 정확도 — 모양 비율 3개를 더하면'), ('R² %.3f' % N['r2_rf'], '회귀 — 랜덤 포레스트로 무게 맞히기'), ('%.1f%%' % (N['rule_acc'] * 100), '앱 안의 품종 규칙 정확도')],
 robo='마지막 층이다! 프롬프트 한 번에 다 해 달라고 하면 끝나는 거지?', doc='긴 프롬프트 하나보다 짧게 묻고 이어서 묻는 편이 낫습니다. 단계마다 숫자를 확인해야 내 프로젝트가 됩니다. “확인할 것”의 범위와 괄호 속 기준값은 페이지를 만들 때 직접 돌려 본 값입니다.',
 nav=[('kit', '키트'), ('flow', '순서'), ('upload', 'CSV 올리기'), ('start', '첫 메시지'), ('steps', '여섯 단계'), ('dash', '대시보드'), ('app', '앱 · 만든 사람'), ('report', '보고서'), ('check', '점검표')],
 body=_body + _flow + _upload + _start + _steps + _dash + _app + _report + _check + _js,
 plan='15주차 기말고사 — 최종 프로젝트 쇼케이스 및 평가 (실험실습실기 · 발표).',
 refs=[dict(id='syllabus', title='강의계획서 — 파이썬머신러닝 (EB24220-02)', by='안상선'),
       dict(id='fish', title='Fish Market dataset', by='Aung Pyae (Kaggle)', URL='https://www.kaggle.com/datasets/aungpyaeap/fish-market')],
 models=['“확인할 것”의 범위는 흔히 쓰는 모델 네 가지와 나누는 비율 세 가지를 바꿔 가며 직접 돌려 본 값이고, 괄호 속 기준값은 정답 노트북(final_project_kit)을 실제로 실행한 값입니다 (scikit-learn, random_state=42).',
         'Colab 실행 화면의 파일 올리기는 이 페이지를 만들 때 같은 CSV를 올린 것으로 바꿔 실행했습니다.',
         '앱 예시는 앱 질문과 이어 묻기의 요구 사항대로 만든 참고용이며, 품종 규칙(가장 닮은 품종 평균)은 랜덤 포레스트보다 단순한 모델입니다.',
         '표지 그림은 아직 공사 중인 15층 모습입니다.'],
 toc_faces=[('doc', 'front'), ('asst', 'smile')])

# 13층 — 해 보고 받은 점수로 배우기: 강화학습 · 다섯 용어 · 탐험과 활용(멀티암드 밴딧) · Q러닝 · 보상 설계와 사례
# 원고: 「12~14층 통합 실습」 강의 슬라이드 PART 2 (2026-12-03). 숫자는 numpy 시뮬레이션(rng = default_rng(0) 등)으로 직접 실행한 값.
import json, os
_D = json.load(open(os.path.join(os.path.dirname(__file__), 'w13_data.json'), encoding='utf-8'))
PAGE = dict(
num='13', slug='reinforcement_learning', kind='lecture', short='13층', prereq=['11', '12'],
title='해 보고 받은 점수로 배우기 — 강화학습', title_en='Learning from rewards: reinforcement learning, exploration and Q-learning',
subtitle='에이전트 · 환경 · 상태 · 행동 · 보상 · 탐험과 활용 · Q러닝 · 보상 설계',
toc='정답 없이 점수(보상)로 배우는 매대 고르기와 배달 로봇, 그리고 강화학습이 쓰인 곳',
kicker='파이썬 머신러닝 · 13층 · 13주차 · 강화학습 모델',
question='“정답을 알려 주는 사람이 없다면, 해 보고 받은 점수만으로 더 나은 선택을 배울 수 있을까?”',
desc='파이썬 머신러닝 13주차: 정답 대신 보상으로 배우는 강화학습. 에이전트·환경·상태·행동·보상 다섯 용어, 매대 세 곳으로 보는 탐험과 활용(ε-greedy), 4×4 창고의 배달 로봇 Q러닝, 보상을 잘못 주면 생기는 일과 실제 사례, 생성형 AI + Colab 실습까지.',
cover_alt='13층 시장 바닥에 그려진 4×4 격자 위를 배달 로봇이 화살표를 따라 창고로 가고, 옆에는 매대 세 곳에 손님이 줄 서 있으며, 연구소 식구들이 점수판을 들고 지켜보는 픽셀 그림',
cover_cast=(('robo', 'wow'), ('asst', 'shock'), ('doc', 'front'), ('moa', 'report'), ('fly', 'magnify')),
intro='<p>12층에서는 정답을 가렸습니다. 오늘은 정답이 <b>처음부터 없습니다</b>. 매대를 어디에 둘지, 로봇이 어느 길로 갈지 정답표는 없지만, <b>해 보면 점수가 나옵니다</b> — 팔렸다, 창고에 닿았다, 웅덩이에 빠졌다. 그 점수(보상)로 다음 선택을 고치는 것이 강화학습입니다. 네 곳을 들릅니다. ① 다섯 용어로 보는 <b>강화학습의 뼈대</b> ② 매대 세 곳으로 보는 <b>탐험과 활용</b> ③ 4×4 창고의 배달 로봇과 <b>Q러닝</b> ④ <b>보상 설계</b>와 실제 사례.</p>',
first3=('정답 대신 <b>해 보고 받은 점수(보상)</b>로 행동을 고쳐 가는 학습을 봅니다. 데이터는 미리 주어지지 않고, 행동할 때마다 새로 생깁니다.',
        '좋아 보이는 것만 계속하면 더 좋은 것을 영영 못 찾습니다(<b>탐험과 활용</b>). 그리고 점수를 잘못 주면 기계는 엉뚱한 요령을 배웁니다(<b>보상 설계</b>).',
        '추천·광고(클릭이 보상), 로봇 팔, 냉방 절약, 대화형 AI의 답변 다듬기가 모두 같은 뼈대입니다.'),
abbr=[('RL','Reinforcement Learning, 강화학습'),('ε (엡실론)','탐험 비율. 0.1이면 열 번에 한 번은 아무거나 시도'),('Q','Quality. “이 자리에서 이 행동을 하면 앞으로 얻을 점수”'),('α (알파)','학습률. Q를 한 번에 얼마나 고칠지'),('γ (감마)','미래 점수를 얼마나 쳐줄지 (0.9 = 한 걸음 뒤 점수는 90%)'),('RLHF','사람이 매긴 점수로 대화형 AI의 답을 다듬는 강화학습')],
kpis=[('3가지 학습','지도 · 비지도 · 강화 — 무엇으로 배우나'),('ε = 0 → 301개','탐험 없이 1,000명 — 평균 판매 꼴찌'),('ε = 0.1 → 660개','열 번에 한 번 탐험 — 평균 판매 1등'),('6걸음','300판 연습 뒤 로봇이 찾은 가장 짧은 길')],
kpi_note='매대 실험은 ε마다 손님 1,000명을 300번 반복한 평균(numpy, 시드 0~299), 배달 로봇은 numpy Q러닝(rng = default_rng(0), 300판)으로 이 페이지를 만들 때 직접 실행한 값입니다.',
hero_talk=[
 ('asst','shock','이번엔 정답도 없고 무리도 아니고… 점수만 주고 배우라고요?'),
 ('robo','wow','해 보고 점수가 높으면 그걸 계속하면 되지! 간단해!'),
 ('fly','magnify','처음 고른 게 운 좋게 괜찮았으면? 더 좋은 걸 영영 못 찾을 수도 있어.'),
 ('doc','front','그게 오늘의 주제, 탐험과 활용입니다. 매대 세 곳과 배달 로봇으로 실험해 봅시다.')],
recap='11층: 손실이 줄어드는 쪽으로 숫자를 조금씩 고쳤다(학습률 = 걸음 크기). 12층: 정답 없이 구조를 찾았다. 13층은 정답 대신 보상으로, 같은 “조금씩 고치기”를 한다.',
links=[('12~14층 통합 실습 슬라이드 (한국어 · 中文)','https://github.com/adminmrobo/python_machine_learning_lab/tree/main/slides','PART 2 강화학습 — 매대 고르기 · 탐험 비율 대시보드 · Q러닝 배달 로봇 (실습 2-1 ~ 2-2)')],
why=[('정답표가 없는 문제','매대 위치, 게임의 다음 수, 로봇의 다음 걸음에는 정답표가 없습니다. 그래도 해 보면 결과(점수)는 나옵니다.'),
     ('데이터를 스스로 만든다','지도 학습은 주어진 표로 배우지만, 강화학습은 행동할 때마다 새 기록이 생깁니다. 무엇을 해 볼지가 곧 무엇을 배울지입니다.'),
     ('점수 주는 법이 결과를 바꾼다','기계는 우리가 준 점수를 최대로 만들 뿐입니다. 점수를 잘못 주면 엉뚱한 요령을 배웁니다.')],
bigpicture='<div class="flow"><span class="chip">① 다섯 용어</span><span class="arr">→</span><span class="chip">② 탐험과 활용 (매대 세 곳)</span><span class="arr">→</span><span class="chip">③ Q러닝 (배달 로봇)</span><span class="arr">→</span><span class="chip">④ 보상 설계 · 사례</span><span class="arr">→</span><span class="chip">실습: 생성 AI + Colab</span></div>',
steps=[
dict(id='lv1', short='다섯 용어', title='강화학습은 다섯 낱말이면 설명된다 — 에이전트 · 환경 · 상태 · 행동 · 보상', concept='강화학습의 구성 요소', en='agent environment state action reward', cid='lab:concept/reinforcement-learning',
 tag='방법: 행동 → 보상 → 고치기의 반복', analogy='처음 해 보는 게임', sim='직접 로봇을 움직여 점수 받기',
 scenes=[('조별발표','초파리팀','발표: 시아')],
 situation='처음 해 보는 게임을 설명서 없이 시작했습니다. 버튼을 눌러 보고, 점수가 오르면 “아, 이건 좋은 거구나”, 캐릭터가 죽으면 “이건 피해야겠다”. 누가 정답을 알려 주지 않아도 점점 잘하게 됩니다. 이 과정을 기계에게 시키려면 무엇을 정해 줘야 할까요?',
 why=dict(problem='정답표 없이, 해 보고 받은 결과만으로 더 나은 행동을 배우게 하고 싶습니다.', limit='11층까지의 지도 학습은 “이 물고기의 정답 무게” 같은 표가 있어야 했습니다. 12층의 비지도 학습은 구조를 찾을 뿐, 행동을 고르지 않습니다.', solution='다섯 가지를 정합니다. <b>에이전트</b>(배우는 주인공) · <b>환경</b>(움직이는 세계) · <b>상태</b>(지금 어디에) · <b>행동</b>(무엇을 할 수 있나) · <b>보상</b>(몇 점인가). 그리고 “상태에서 행동 → 보상과 새 상태 → 고치기”를 수없이 반복합니다.', easy='게임 캐릭터(에이전트)가 맵(환경)의 어느 자리(상태)에서 버튼(행동)을 누르면 점수(보상)가 나옵니다.'),
 math=dict(q='보상은 그냥 숫자 하나예요? 누가 정해요?', school='점수표 만들기. 사람이 미리 정해 둔 규칙대로 행동 뒤에 숫자 하나가 주어집니다.',
   eq='한 판의 점수 = 보상₁ + 보상₂ + … + 보상ₙ (오늘 창고 문제: 창고 +1 · 웅덩이 −1 · 한 걸음마다 −0.01)', rows=[('에이전트','배달 로봇 — 행동을 고르고 배우는 주인공'),('환경','4×4 시장 바닥 — 0번에서 출발, 15번 창고, 5번 웅덩이'),('상태','지금 위치 0 ~ 15'),('행동','위 · 아래 · 왼쪽 · 오른쪽 (벽에 부딪히면 제자리)'),('보상','사람이 정한 점수. 잘못 주면 엉뚱한 요령을 배움')],
   calc='가장 짧은 길(6걸음)로 창고에 닿으면: 다섯 걸음 × (−0.01) + 마지막 걸음 +1 = <b>+0.95</b>. 10걸음 돌아가면 +0.91, 웅덩이에 빠지면 그 자리에서 <b>−1</b>로 끝. 짧은 길일수록 점수가 높도록 점수표를 짠 것입니다.',
   comment='한 걸음마다 0.01씩 깎는 게 “빨리 가!”라는 뜻이었네요.'),
 pair=(('일상으로 치면','강아지에게 “앉아”를 가르칠 때 정답을 설명할 수 없으니, 앉았을 때 간식(보상)을 줍니다. 강아지는 간식이 나오는 행동을 늘립니다.'),
       ('연구소에서는','배달 로봇에게 길을 설명하지 않습니다. 창고에 닿으면 +1, 웅덩이는 −1, 걸음마다 −0.01만 정해 두면, 수백 판을 해 보며 스스로 길을 찾습니다(3단계).')),
 talk=[('sia','explain','아래 판에서 로봇을 직접 움직여 보세요. 걸음마다 점수가 0.01씩 깎이고, 창고(G)에 닿으면 +1이에요.'),
       ('robo','happy','그냥 오른쪽으로 쭉 가다가 아래로 가면 되잖아. 이게 무슨 학습이야?'),
       ('fly','point','넌 지도를 보고 있잖아. 로봇은 지도도, 웅덩이 위치도 몰라. 빠져 보고 나서야 알지.'),
       ('doc','front','그래서 강화학습의 데이터는 미리 주어지지 않습니다. 행동할 때마다 새로 생깁니다.')],
 panel='<div class="ctrl"><button type="button" class="bt" data-mv="0">↑ 위</button><button type="button" class="bt" data-mv="1">↓ 아래</button><button type="button" class="bt" data-mv="2">← 왼쪽</button><button type="button" class="bt" data-mv="3">→ 오른쪽</button><button type="button" class="bt primary" id="mvReset">처음부터</button></div><canvas class="cv" id="mvCv" style="height:250px"></canvas><div class="insight" id="mvOut" aria-live="polite"></div>',
 panel_title='직접 해 보기 — 내가 에이전트가 되어 로봇 움직이기 (창고 +1 · 웅덩이 −1 · 한 걸음 −0.01)',
 explain='<p>① 버튼 하나가 <b>행동</b>, 로봇의 위치 번호가 <b>상태</b>, 아래 숫자가 <b>보상</b>입니다. ② 웅덩이(H)에 빠지면 −1로 판이 끝나고, 창고(G)에 닿으면 +1로 끝납니다. ③ 6걸음에 도착하면 +0.95가 최고 점수입니다. 일부러 돌아가 보면 점수가 조금씩 깎이는 것이 보입니다. ④ 로봇은 이 판을 수백 번 반복하며 “어느 자리에서 어느 행동이 점수를 많이 주는가”를 표로 기억합니다 — 3단계의 Q표입니다.</p>',
 interp='새 업무에 강화학습을 쓰려면 먼저 다섯 줄짜리 표를 채웁니다: 누가(에이전트) · 어디서(환경) · 무엇을 보고(상태) · 무엇을 하며(행동) · 무엇을 점수로 받나(보상). 다섯 개를 못 채우면 강화학습 문제가 아닙니다.',
 limit='뼈대를 세웠습니다. 그런데 가장 먼저 부딪히는 고민이 있습니다 — 아는 것 중 최고를 할까, 모르는 것을 시도할까?', limit_label='무엇을 시도할지는 아직',
 code=[('goal, hole = 15, 5','창고 15번 · 웅덩이 5번'),('dr, dc = [-1, 1, 0, 0], [0, 0, -1, 1]','행동 0~3: 위 · 아래 · 왼쪽 · 오른쪽'),('reward = 1.0 if s2 == goal else (-1.0 if s2 == hole else -0.01)','보상 규칙'),('done = s2 == goal or s2 == hole','창고나 웅덩이면 한 판 끝')],
 check=dict(title='여기까지 됐나요?', items=['에이전트 · 환경 · 상태 · 행동 · 보상을 오늘 예로 하나씩 말할 수 있다','강화학습의 데이터는 행동할 때마다 새로 생긴다','보상은 사람이 정하고, 잘못 정하면 엉뚱한 요령을 배운다'], ask='강화학습의 다섯 용어를 축구 경기에 빗대어 설명해 줘.'),
 quiz=[dict(q='배달 로봇 문제에서 “상태”는?',o=['위 · 아래 · 왼쪽 · 오른쪽','지금 위치 번호 0 ~ 15','창고 +1','시장 바닥 전체'],a=1,why='상태는 지금 처한 상황 — 여기서는 로봇의 위치입니다. 위·아래·왼쪽·오른쪽은 행동입니다.'),
       dict(q='한 걸음 −0.01, 창고 +1일 때 8걸음 만에 창고에 닿으면 점수는? (계산)',o=['+0.92','+0.93','+1.00','−0.08'],a=1,why='앞의 7걸음 × (−0.01) = −0.07, 마지막 걸음 +1 → +0.93.')]),
dict(id='lv2', short='탐험과 활용', title='늘 가던 식당 vs 새 식당 — 탐험과 활용, 그리고 ε', concept='탐험과 활용 (ε-greedy)', en='exploration and exploitation with epsilon greedy', cid='lab:concept/exploration-exploitation',
 tag='방법: 멀티암드 밴딧 · ε-greedy · 평균을 조금씩 고치기', analogy='점심 식당 고르기', sim='탐험 비율 ε 바꿔 보기',
 scenes=[('토론','두 팀','사회: 박사')],
 situation='시장에 매대 세 곳(A · B · C)이 있습니다. 손님이 살 확률은 0.3 · 0.5 · 0.7이지만, AI는 이 숫자를 모릅니다. 손님 1,000명이 올 때마다 매대 하나를 골라 팔아 봅니다. 팔리면 1점, 아니면 0점. 지금까지 가장 잘 팔린 매대만 고를까요, 가끔 다른 매대도 시험해 볼까요?',
 why=dict(problem='확률을 모르는 선택지 중에서, 해 보며 가장 좋은 것을 찾고 그쪽으로 많이 고르고 싶습니다.', limit='지금까지 평균이 가장 높은 것만 고르면(활용만), 처음에 운 좋게 한 번 팔린 매대에 갇혀 더 좋은 매대를 시험조차 못 합니다.', solution='<b>ε-greedy</b>: 0 ~ 1 사이 난수를 뽑아 ε보다 작으면 아무 매대나(<b>탐험</b>), 아니면 지금까지 평균이 가장 높은 매대(<b>활용</b>). 고를 때마다 그 매대의 평균을 조금씩 고칩니다.', easy='점심을 늘 가던 식당에서만 먹으면 실패는 없지만 더 맛있는 집을 모릅니다. 열 번에 한 번만 새 식당에 가 봐도 결국 더 좋은 집을 찾습니다.'),
 math=dict(q='“평균을 조금씩 고친다”는 건 어떻게 계산해요?', school='평균 다시 구하기. 기존 평균에 “새 값과 평균의 차이 ÷ 개수”만큼 더하면 전체를 다시 더하지 않아도 됩니다.',
   eq='새 평균 = 옛 평균 + (이번 보상 − 옛 평균) ÷ 고른 횟수', rows=[('ε = 0','늘 최고만 — 활용만'),('ε = 0.1','열 번에 한 번 아무거나 — 탐험 10%'),('ε = 1','늘 아무거나 — 배운 것을 안 씀'),('멀티암드 밴딧','손잡이 여럿 달린 슬롯머신 — 이런 문제의 이름')],
   calc='C 매대를 4번 골라 3번 팔렸다면 평균 0.75. 다섯 번째에 안 팔리면(0): 0.75 + (0 − 0.75) ÷ 5 = <b>0.60</b>. 실제 시뮬레이션(ε = 0.1, 손님 1,000명): C를 926번 골라 추정 확률 0.70(진짜와 같음), 총 판매 <b>677개</b>.',
   comment='전부 다시 더할 필요 없이 차이만큼만 고치네요. 11층의 “틀린 만큼 고치기”랑 같아요!'),
 pair=(('일상으로 치면','유튜브가 내가 좋아하는 종류의 영상만 보여 주면 편하지만 새 관심사를 못 찾습니다. 가끔 전혀 다른 영상을 섞는 것이 탐험입니다.'),
       ('연구소에서는','ε마다 손님 1,000명을 300번 반복한 평균 판매: ε = 0 → <b>301개</b>(꼴찌) · 0.01 → 547 · <b>0.1 → 660</b>(1등) · 0.3 → 634 · 1 → 499. 가장 좋은 C만 골랐다면 약 700개입니다.')),
 talk=[('doc','judge','토론: 탐험을 안 하는 ε = 0이 왜 꼴찌일까요?'),
       ('robo','sigh','최고만 골랐는데 꼴찌라니… 이상해.'),
       ('fly','arms','처음엔 셋 다 평균 0이니까 A를 골라. 한 번 팔리면 A 평균만 0보다 커지고, B와 C는 시험도 안 해 봤으니 0이야. 그러면 계속 A만 골라.'),
       ('moa','report','그렇다고 ε = 1(늘 아무거나)이면 499개예요. 배운 걸 안 쓰니까요. 적당히가 답이에요.')],
 panel='<div class="ctrl"><label class="sl"><span>탐험 비율 ε</span><input type="range" id="epsR" min="0" max="1" step="0.01" value="0.1"><b id="epsV">0.10</b></label><button type="button" class="bt primary" id="epsRun">1,000명 × 300번 돌리기</button></div><canvas class="cv" id="bnCv" style="height:240px"></canvas><div class="insight" id="bnOut" aria-live="polite"></div>',
 panel_title='직접 해 보기 — ε를 바꿔 매대 세 곳 실험 (브라우저에서 손님 1,000명을 300번 시뮬레이션)',
 explain='<p>① 회색 막대는 Colab(numpy)에서 ε 다섯 개를 300번씩 돌린 평균, 파란 막대는 지금 브라우저에서 돌린 결과입니다. 난수가 달라 숫자가 조금 다를 수 있습니다. ② ε를 0으로 두면 300개 근처로 떨어집니다. ③ 0.05 ~ 0.2 사이에서 가장 많이 팝니다. ④ 손님 확률이 날마다 바뀐다면 계속 다시 확인해야 하므로 ε를 조금 더 크게 둡니다.</p>',
 interp='광고·추천 시스템이 바로 이 구조입니다. 클릭이 보상이고, “지금 가장 잘 팔리는 광고만 보여 주기”와 “새 광고를 조금씩 섞어 보기” 사이의 비율을 정하는 것이 ε입니다.',
 limit='매대 고르기는 “지금 한 번”의 선택이었습니다. 로봇처럼 여러 걸음 끝에 점수가 나오는 문제는 어떻게 배울까요?', limit_label='여러 걸음 뒤의 점수는 아직',
 code=[('a = rng.integers(3) if rng.random() < eps else int(np.argmax(values))','탐험이면 아무거나, 아니면 평균 최고'),('r = float(rng.random() < p[a])','팔리면 1, 아니면 0'),('values[a] += (r - values[a]) / counts[a]','평균을 조금씩 고치기'),('ipywidgets.interact(…)','Colab에서 ε 슬라이더 대시보드 만들기')],
 check=dict(title='탐험과 활용, 설명돼?', items=['활용은 아는 것 중 최고, 탐험은 모르는 것을 시도','ε = 0이면 처음 고른 것에 갇힐 수 있다','평균은 “차이 ÷ 개수”만큼 조금씩 고친다'], ask='ε-greedy를 점심 메뉴 고르기로 다시 설명해 줘.'),
 quiz=[dict(q='ε = 0.1의 뜻은?',o=['열 번 중 한 번은 아무거나 시도','90%는 아무거나 시도','매번 가장 나쁜 것을 고름','0.1점을 깎음'],a=0,why='난수가 0.1보다 작을 때(10%)만 탐험하고, 나머지 90%는 지금까지 가장 좋은 것을 고릅니다.'),
       dict(q='평균 0.5인 매대를 9번 골랐고, 10번째에 팔렸습니다(1). 새 평균은? (계산)',o=['0.50','0.55','0.60','1.00'],a=1,why='0.5 + (1 − 0.5) ÷ 10 = 0.5 + 0.05 = 0.55.')]),
dict(id='lv3', short='Q러닝', title='“여기서 이렇게 하면 몇 점?” 표를 경험으로 채운다 — Q러닝', concept='Q러닝', en='q-learning', cid='lab:concept/q-learning',
 tag='방법: Q표(위치 16 × 행동 4) · α 0.5 · γ 0.9 · ε 0.2 · 300판', analogy='처음 가는 동네의 지름길 메모', sim='300판 동안 채워지는 Q표 화살표',
 scenes=[('개인발표','주판봇팀','발표: 하루')],
 situation='배달 로봇이 0번에서 출발해 15번 창고로 가야 합니다. 5번에는 물웅덩이가 있습니다. 매대 고르기와 달리 점수는 <b>마지막 걸음</b>에만 나옵니다. 중간의 걸음들이 좋은 걸음이었는지는 어떻게 알까요?',
 why=dict(problem='여러 걸음 끝에 나오는 점수로, 위치마다 어떤 행동이 좋은지 배우고 싶습니다.', limit='매대처럼 행동마다 평균만 내면, 창고 바로 앞 걸음만 칭찬받고 그 앞의 걸음들은 공을 인정받지 못합니다.', solution='<b>Q표</b>(위치 16 × 행동 4 = 점수 64개)를 둡니다. 한 걸음 갈 때마다 “받은 보상 + 도착한 자리에서 기대되는 최고 점수”를 목표로 그 자리 · 그 행동의 값을 조금 고칩니다. 창고의 +1이 판을 거듭할수록 한 걸음씩 뒤로 전해집니다.', easy='처음 가는 동네에서 “이 골목에서 오른쪽으로 가면 시장이 가까웠다”는 메모를 쌓으면, 나중에는 메모만 보고 지름길로 갑니다.'),
 math=dict(q='Q를 고치는 식이 무슨 뜻이에요?', school='평균 고치기(2단계)와 같은 모양. 목표값과 지금 값의 차이에 학습률을 곱해 더합니다.',
   eq='새 Q = 옛 Q + α × (보상 + γ × 다음 자리의 최고 Q − 옛 Q)', rows=[('α = 0.5','학습률 — 차이의 절반만큼 고침 (11층의 걸음 크기)'),('γ = 0.9','미래 점수 할인 — 한 걸음 뒤의 점수는 90%로 침'),('ε = 0.2','다섯 번에 한 번은 아무 방향 (탐험)'),('Q표','위치 16 × 행동 4 = 숫자 64개')],
   calc='창고 바로 옆 14번에서 오른쪽(→)의 Q가 0일 때 창고에 닿으면: 0 + 0.5 × (1 + 0 − 0) = <b>0.5</b>. 다음 판에 13번에서 14번으로 오면(한 걸음 −0.01): 0 + 0.5 × (−0.01 + 0.9 × 0.5 − 0) = <b>0.22</b>. 창고의 점수가 한 걸음씩 뒤로 번집니다.',
   comment='창고 점수가 판마다 한 자리씩 뒤로 전해지는 거군요. 그래서 수백 판이 필요하구나!'),
 pair=(('일상으로 치면','바둑에서 마지막에 이겼다면, 그 판의 수들 중 어떤 수가 승리에 기여했는지 거슬러 올라가며 평가합니다. 이긴 판을 수없이 두면 좋은 수의 감이 생깁니다.'),
       ('연구소에서는','300판 연습: 처음 20판은 평균 <b>11.0걸음</b>(최대 50걸음 헤맴), 마지막 20판은 <b>6.7걸음</b>(탐험 20%가 남아 있어 6보다 조금 큼). 학습된 화살표를 따라가면 → → ↓ ↓ → ↓, <b>6걸음</b>으로 웅덩이를 피해 창고에 닿습니다.')),
 talk=[('asst','report','발표할게요! 손잡이를 1판 → 300판으로 움직이면 화살표가 하나씩 생겨요. 처음엔 창고 근처부터 정리되고, 나중에 출발점까지 이어져요.'),
       ('robo','wow','근데 왜 마지막까지 6.7걸음이야? 길을 다 알았으면 6걸음이어야지!'),
       ('fly','point','ε = 0.2가 그대로니까. 다섯 번에 한 번은 아무 데나 가 봐. 시험할 땐 탐험을 끄고 화살표만 따라가.'),
       ('doc','board','그래서 “학습할 때”와 “쓸 때”를 나눕니다. 다 배운 뒤 쓸 때는 ε를 0으로 둡니다.')],
 panel='<div class="ctrl"><label class="sl"><span>연습한 판 수</span><input type="range" id="qR" min="0" max="7" step="1" value="7"><b id="qV">300판</b></label><button type="button" class="bt primary" id="qGo">학습된 길 따라가기</button></div><canvas class="cv" id="qCv" style="height:270px"></canvas><div class="insight" id="qOut" aria-live="polite"></div>',
 panel_title='직접 해 보기 — Q표의 화살표가 채워지는 모습 (실제로 학습한 300판의 기록)',
 explain='<p>① 왼쪽 판의 화살표는 그 자리에서 Q가 가장 큰 행동입니다. 아직 가 보지 않은 자리는 비어 있습니다. ② 오른쪽 선은 판마다 걸린 걸음 수입니다. 초록 점선이 가장 짧은 6걸음입니다. ③ 판 수를 늘리면 화살표가 창고 쪽으로 정리되고, 걸음 수가 6 근처로 내려옵니다. ④ “학습된 길 따라가기”는 탐험 없이(ε = 0) 화살표만 따라갑니다. 웅덩이 옆 4번 자리의 화살표가 웅덩이를 피하는 방향인지 보세요.</p>',
 interp='창고 로봇, 게임 AI, 엘리베이터 배차가 같은 구조입니다. 다만 자리가 수백만 개면 표로는 못 담으니, 표 대신 신경망으로 Q를 어림합니다(딥 Q러닝).',
 limit='로봇은 점수표대로 잘 배웠습니다. 그런데 점수표를 조금만 바꿔도 결과가 완전히 달라집니다.', limit_label='보상을 잘못 주면?',
 code=[('Q = np.zeros((16, 4))','Q표: 위치 16 × 행동 4'),('Q[s, a] += alpha * (reward + gamma * Q[s2].max() * (not done) - Q[s, a])','Q 고치기 — 이 한 줄이 학습'),('np.array(list("^v<>"))[Q.argmax(axis=1)]','자리마다 최고 행동을 화살표로'),('for ep in range(300):','300판 연습')],
 quiz=[dict(q='Q[s, a]가 뜻하는 것은?',o=['상태 s의 정답','자리 s에서 행동 a를 하면 앞으로 기대되는 점수','행동 a의 횟수','보상의 평균'],a=1,why='Q는 “이 자리에서 이 행동을 하면 앞으로 얼마나 받을까”의 추정값입니다.'),
       dict(q='옛 Q 0.2, 보상 −0.01, 다음 자리 최고 Q 0.6, α 0.5, γ 0.9일 때 새 Q는? (계산)',o=['0.2','0.365','0.53','0.6'],a=1,why='목표 = −0.01 + 0.9 × 0.6 = 0.53. 새 Q = 0.2 + 0.5 × (0.53 − 0.2) = 0.2 + 0.165 = 0.365.')]),
dict(id='lv4', short='보상 설계 · 사례', title='점수를 잘못 주면 요령을 배운다 — 보상 설계와 실제 사례', concept='보상 설계와 응용', en='reward design and applications', cid='lab:concept/reward-design',
 tag='방법: 걸음 벌점 −0.01 vs 0 비교 · 보상 해킹 · 사례 다섯 곳', analogy='심부름 용돈 규칙', sim='걸음 벌점이 있을 때와 없을 때',
 scenes=[('상담','초파리팀','모아 → 박사')],
 situation='점수표에서 “한 걸음마다 −0.01”을 지우면 어떻게 될까요? 창고 +1과 웅덩이 −1은 그대로입니다. 사람 눈에는 별 차이 없어 보이는 이 0.01이 로봇의 행동을 완전히 바꿉니다.',
 why=dict(problem='원하는 행동(빨리, 안전하게 배달)을 정확히 끌어내는 점수표를 만들고 싶습니다.', limit='기계는 우리가 준 점수를 최대로 만들 뿐, 우리 속뜻을 모릅니다. 점수표에 빈틈이 있으면 그 빈틈을 이용합니다(<b>보상 해킹</b>).', solution='점수표를 만든 뒤 <b>빈틈을 직접 시험</b>합니다: 벌점을 빼 보기, 엉뚱한 길로 점수를 얻을 수 있는지 보기. 그리고 학습된 행동을 사람이 눈으로 확인합니다.', easy='“방 청소하면 용돈”이라고만 하면, 물건을 침대 밑에 밀어 넣는 요령을 배울 수 있습니다. 규칙에 “어디를 어떻게”까지 넣어야 합니다.'),
 math=dict(q='0.01이 없으면 왜 길을 못 찾아요?', school='모든 값이 0인 표에서 가장 큰 값 고르기. 동점이면 언제나 첫 번째(위쪽)를 고릅니다.',
   eq='걸음 벌점 0: 창고·웅덩이에 닿기 전까지 모든 Q = 0 → 동점 → 늘 “위”', rows=[('벌점 −0.01','가 본 길은 값이 조금씩 음수 → 안 가 본 길이 상대적으로 좋아 보임 → 저절로 탐험'),('벌점 0','가 본 길도 0, 안 가 본 길도 0 → 출발점에서 계속 위(벽)로'),('보상 해킹','점수를 얻는 엉뚱한 지름길을 찾는 것'),('사람의 확인','학습된 행동을 눈으로 보고 점수표를 고침')],
   calc='같은 시드로 300판: 벌점 −0.01 → 마지막 20판 평균 <b>6.7걸음</b>, 학습된 길 6걸음. 벌점 0 → 마지막 20판 평균 <b>32.5걸음</b>, 화살표를 따라가면 0번에서 위로 부딪히며 <b>제자리</b>. 시드 50개로 반복해도 벌점 0은 50번 모두 창고에 못 갔습니다.',
   comment='0.01이 “가만히 있으면 손해”라는 신호였군요!'),
 pair=(('일상으로 치면','“시험 점수가 오르면 상”이라고 하면 공부 대신 쉬운 문제만 골라 푸는 요령을 배울 수 있습니다. 무엇을 점수로 주느냐가 행동을 정합니다.'),
       ('연구소에서는','실제로 쓰인 곳: <b>바둑</b>(2016 알파고, 스스로 대국하며 수를 배움) · <b>로봇 팔</b>(물건 집기 수천 번) · <b>냉방 절약</b>(2016 구글 데이터센터) · <b>추천·광고</b>(클릭이 보상, 2단계의 밴딧) · <b>대화형 AI</b>(사람이 매긴 점수로 답변 다듬기, RLHF). 모두 “상태 → 행동 → 보상 → 고치기”입니다.')),
 talk=[('moa','report','박사님, 상담이요. 0.01을 빼니까 로봇이 출발점에서 꼼짝을 안 해요. 고장 난 건가요?'),
       ('doc','scale','고장이 아니라 점수표대로 한 겁니다. 서두를 이유를 안 줬으니까요. 기계는 우리 속뜻이 아니라 점수를 따릅니다.'),
       ('robo','meh','그럼 점수를 엄청 크게 주면 되지 않아?'),
       ('fly','magnify','크기보다 빈틈이 문제야. 그래서 학습이 끝나면 반드시 행동을 눈으로 확인해.')],
 panel='<div class="ctrl"><button type="button" class="bt primary" id="pnA" aria-pressed="true">걸음 벌점 −0.01</button><button type="button" class="bt" id="pnB" aria-pressed="false">걸음 벌점 0</button></div><canvas class="cv" id="pnCv" style="height:240px"></canvas><div class="insight" id="pnOut"></div>',
 panel_title='직접 해 보기 — 점수표 한 줄을 바꾸면 (같은 시드로 실제 학습한 300판)',
 explain='<p>① 왼쪽은 학습이 끝난 뒤 화살표만 따라간 길, 오른쪽은 판마다 걸린 걸음 수입니다. ② 벌점 −0.01: 걸음 수가 6 근처로 내려오고 길이 창고에 닿습니다. ③ 벌점 0: 걸음 수가 내려오지 않고, 화살표를 따라가면 출발점에서 벽(위)에 부딪히며 제자리입니다. ④ 숫자 하나의 차이지만, 로봇에게는 “서둘러야 하는 이유”가 있느냐 없느냐의 차이입니다.</p>',
 interp='강화학습을 업무에 쓸 때 가장 오래 걸리는 일은 모델이 아니라 점수표입니다. “배달 완료 +1”만 주면 위험한 지름길을, “사고 −1”만 주면 아예 출발하지 않는 요령을 배울 수 있습니다.',
 limit='보상으로 배우는 법을 봤습니다. 14층에서는 “믿음을 증거로 고치는” 베이지안과, 단어를 숫자로 다루는 언어 모델을 봅니다.', limit_label='증거로 믿음 고치기는 14층',
 changed='슬라이드의 “벌점이 없으면 빙빙 돈다”는 표현을 실제로 확인한 결과, 이 설정(Q 초깃값 0, 동점이면 첫 행동)에서는 출발점에서 위로 부딪히며 제자리에 머뭅니다.',
 code=[('reward = 1.0 if s2 == goal else (-1.0 if s2 == hole else 0.0)','걸음 벌점을 0으로 바꾼 점수표'),('np.argmax(Q[s])','동점이면 첫 번째(위)를 고름'),('np.mean(steps_log[-20:])','마지막 20판 평균 걸음 수'),('for seed in range(50):','시드를 바꿔 여러 번 확인')],
 check=dict(title='보상 설계, 설명돼?', items=['기계는 속뜻이 아니라 점수를 최대로 만든다','작은 벌점 하나가 “서두를 이유”를 만든다','학습이 끝나면 행동을 눈으로 확인하고 점수표를 고친다'], ask='보상 해킹의 예를 일상에서 세 가지 들어 줘.'),
 quiz=[dict(q='걸음 벌점을 0으로 바꾸자 로봇이 출발점에 머문 이유는?',o=['학습률이 너무 커서','모든 Q가 0이라 동점이고, 동점이면 늘 위(벽)를 골라서','웅덩이가 너무 많아서','ε가 0이라서'],a=1,why='창고·웅덩이 근처를 빼면 Q가 모두 0으로 같아, argmax가 늘 첫 행동(위)을 고릅니다. 벽에 부딪혀 제자리입니다.'),
       dict(q='다음 중 강화학습의 “보상”으로 보기 어려운 것은?',o=['광고 클릭','바둑의 승리','사람이 매긴 답변 점수','사진에 붙은 고양이 이름표'],a=3,why='이름표는 정답(레이블)이라 지도 학습의 재료입니다. 나머지는 행동 뒤에 받는 점수입니다.')]),
],
nav_extra=[('prompt','실습')],
extra_sections=['''<section class="level" id="prompt"><div class="wrap"><h2>실습 — 생성형 AI에게 물어 Colab에서 돌리기</h2>
<p>데이터 파일이 없습니다 — 손님과 시장 바닥은 코드가 직접 만듭니다(시뮬레이션). 아래 프롬프트를 그대로 복사해 생성형 AI에 보내고, 받은 코드를 <a href="https://colab.research.google.com" target="_blank" rel="noopener">Colab</a> 셀에 붙여 Shift + Enter. 슬라이드와 정답 노트북은 <a href="https://github.com/adminmrobo/python_machine_learning_lab/tree/main/slides" target="_blank" rel="noopener">slides 폴더</a>에 있습니다.</p>
<div class="tbl"><table><thead><tr><th style="white-space:nowrap">실습</th><th>그대로 보낼 프롬프트</th><th>확인할 숫자</th></tr></thead><tbody>
<tr><td style="white-space:nowrap">2-1</td><td>[역할] 너는 강화학습 조교야.<br>[데이터] 파일 없음 — 매대 3곳, 손님이 살 확률 0.3, 0.5, 0.7로 시뮬레이션.<br>[요청] ε-greedy(ε=0.1)로 1,000번 매대를 고르는 코드를 numpy로 짜 줘. 매대별 추정 확률, 고른 횟수, 총 판매를 출력해 줘.<br>[조건] Colab에서 바로 실행, def 없이, 주석은 한국어, rng = np.random.default_rng(0)</td><td>추정 [0.31 0.41 0.70] · 고른 횟수 [42 32 926] · 총 판매 677</td></tr>
<tr><td style="white-space:nowrap">2-1 ②</td><td>“방금 코드를 ipywidgets 슬라이더(ε 0 ~ 0.6)로 바꿔, 슬라이더를 움직이면 1,000명을 다시 시뮬레이션하고 막대그래프를 다시 그리게 해 줘.”</td><td>ε = 0이면 판매가 크게 줄어듦 (슬라이더에는 def가 필요 — 그대로 씀)</td></tr>
<tr><td style="white-space:nowrap">2-2</td><td>[역할] 너는 강화학습 조교야.<br>[데이터] 파일 없음 — 4×4 바닥(위치 0~15). 0에서 출발, 15는 창고(+1), 5는 물웅덩이(−1), 한 걸음마다 −0.01. 행동은 위·아래·왼쪽·오른쪽, 벽에 부딪히면 제자리.<br>[요청] Q러닝으로 300판 학습(alpha 0.5, gamma 0.9, ε 0.2, 한 판 최대 50걸음)하고, 위치별 최고 행동을 4×4 화살표로 출력하고 판마다 걸음 수 그래프를 그려 줘.<br>[조건] Colab에서 바로 실행, def 없이, 주석은 한국어, 그래프 글자는 영어, rng = np.random.default_rng(0)</td><td>화살표를 따라가면 6걸음 · 처음 20판 평균 11.0 → 마지막 20판 6.7</td></tr>
</tbody></table></div>
<div class="recap"><b>AI가 gym · gymnasium 설치를 요구하면 —</b> “설치하지 말고 numpy만으로 다시 짜 줘”라고 한 줄 보냅니다. 오늘 실습은 추가 설치 없이 돌아갑니다.</div>
</div></section>'''],
duel=dict(q='늘 최고만 고르기(ε = 0) vs 열 번에 한 번 탐험(ε = 0.1)',
 intro='매대 세 곳, 손님 1,000명. 어느 팀이 더 많이 팔까요? 같은 실험을 300번 반복한 평균 판매로 판정합니다.',
 fly_pick='ε = 0.1 — 열 번에 한 번은 아무 매대나', fly_line='처음 고른 게 최고라는 보장은 없어. 조금씩 시험해 봐야 해.',
 robo_pick='ε = 0 — 지금까지 최고인 매대만', robo_line='제일 잘 팔린 매대만 고르면 손해 볼 일이 없지!',
 metric='평균 판매 개수 (손님 1,000명 × 300번, 최대 약 700)', fly_who='발표: 시아 · 모아', robo_who='발표: 하루 · 주판봇',
 run='return {fly:660,robo:301,flyTxt:"660개",roboTxt:"301개"};',
 announce='return "ε = 0.1은 평균 <b>660개</b>, ε = 0은 평균 <b>301개</b>. 탐험을 안 한 팀이 절반도 못 팔았어요.";',
 verdict='return "초파리팀 승. ε = 0은 처음 한 번 팔린 A 매대(확률 0.3)에 갇혀 B · C를 시험조차 못 했습니다. 다만 ε = 1(늘 아무거나)은 499개 — 탐험도 지나치면 손해입니다. 적당한 탐험이 답입니다.";'),
summary='''<p style="font-size:14px;color:#5b6874">매대 실험은 ε마다 손님 1,000명을 300번 반복한 평균, 배달 로봇은 rng = default_rng(0)으로 300판 학습한 기록입니다(numpy, 이 페이지를 만들 때 직접 실행).</p>
<div class="tbl"><table><thead><tr><th>실험</th><th>설정</th><th>결과</th><th>한 줄 평</th></tr></thead><tbody>
<tr><td>매대 세 곳</td><td>ε = 0</td><td>평균 301개</td><td>처음 고른 A에 갇힘</td></tr>
<tr><td>매대 세 곳</td><td>ε = 0.1</td><td>평균 <b>660개</b> (C 선택 86%)</td><td>적당한 탐험</td></tr>
<tr><td>매대 세 곳</td><td>ε = 1</td><td>평균 499개</td><td>배운 것을 안 씀</td></tr>
<tr><td>배달 로봇 Q러닝</td><td>벌점 −0.01, 300판</td><td>11.0 → 6.7걸음, 학습된 길 <b>6걸음</b></td><td>창고 점수가 뒤로 번짐</td></tr>
<tr><td>배달 로봇 Q러닝</td><td>벌점 0, 300판</td><td>마지막 20판 32.5걸음, 출발점에 머묾</td><td>서두를 이유가 없음</td></tr></tbody></table></div>
<div class="cards"><div><b>오늘의 세 줄</b>① 강화학습 = 상태 → 행동 → 보상 → 고치기 ② 탐험이 없으면 갇힌다 ③ 기계는 속뜻이 아니라 점수를 따른다</div><div><b>세 가지 학습 비교</b>지도 = 정답표로 · 비지도 = 정답 없이 구조로 · 강화 = 해 보고 받은 점수로</div></div>''',
outro=[('doc','verdict','오늘의 세 줄: ① 상태에서 행동하고 보상으로 고친다 ② 탐험 없이는 더 좋은 것을 못 찾는다 ③ 점수표가 행동을 정한다.'),
       ('robo','blush','최고만 골랐는데 꼴찌… 탐험을 비웃은 걸 반성할게.'),
       ('fly','coffee','0.01 하나로 로봇이 움직이고 멈추는 걸 보니, 점수 주는 사람 책임이 크네.'),
       ('asst','proud','창고 점수가 한 걸음씩 뒤로 번지는 식을 직접 계산해 보니까 Q러닝이 이해됐어요.'),
       ('moa','cheer','다음 층은 베이지안이랑 언어 모델이래요! 영어 리뷰로 실습한대요.')],
next_note='<p class="recap"><b>다음 층 —</b> 14층에서는 처음 믿음을 증거로 고치는 <b>베이지안</b>과, 단어를 세어 문장의 느낌을 맞히는 <b>나이브 베이즈</b>, 그리고 “다음 단어 확률”로 보는 언어 모델의 씨앗을 봅니다.</p>',
gloss={'강화학습':('강화학습','용어','정답 대신 행동 뒤에 받는 점수(보상)로 더 나은 행동을 배우는 방법.','reinforcement-learning','lv1'),
 '에이전트':('에이전트','용어','행동을 고르고 배우는 주인공. 오늘은 배달 로봇.','agent','lv1'),
 '환경':('환경','용어','에이전트가 움직이는 세계. 행동에 따라 다음 상태와 보상을 돌려준다.','environment','lv1'),
 '상태':('상태','용어','에이전트가 지금 처한 상황. 오늘은 위치 번호 0 ~ 15.','state','lv1'),
 '행동':('행동','용어','상태에서 고를 수 있는 선택. 위 · 아래 · 왼쪽 · 오른쪽.','action','lv1'),
 '보상':('보상','용어','행동 뒤에 받는 점수. 사람이 정하며, 잘못 정하면 엉뚱한 요령을 배운다.','reward','lv1'),
 '탐험':('탐험','용어','아직 잘 모르는 선택을 일부러 시도하는 것.','exploration','lv2'),
 '활용':('활용','용어','지금까지 가장 좋았던 선택을 고르는 것.','exploitation','lv2'),
 'ε-greedy':('ε-greedy','용어','확률 ε로 탐험하고, 나머지는 지금까지 최고를 고르는 방법.','epsilon-greedy','lv2'),
 '멀티암드 밴딧':('멀티암드 밴딧','용어','손잡이가 여럿인 슬롯머신처럼, 확률을 모르는 선택지 중 좋은 것을 찾는 문제.','multi-armed-bandit','lv2'),
 'Q러닝':('Q러닝','용어','자리마다 행동마다 “앞으로 기대되는 점수”(Q)를 표로 두고 경험으로 고쳐 가는 강화학습.','q-learning','lv3'),
 'Q표':('Q표','용어','상태 × 행동마다 Q 값을 적은 표. 오늘은 16 × 4 = 64개.','q-table','lv3'),
 '할인율':('할인율','용어','미래의 점수를 얼마나 쳐줄지(γ). 0.9면 한 걸음 뒤 점수를 90%로 친다.','discount-factor','lv3'),
 '보상 해킹':('보상 해킹','용어','점수표의 빈틈을 이용해 속뜻과 다른 방법으로 점수를 얻는 것.','reward-hacking','lv4'),
 'RLHF':('RLHF','약어','사람이 매긴 점수로 대화형 AI의 답을 다듬는 강화학습.','rlhf','lv4')},
facts=[('F01','매대 세 곳(확률 0.3 · 0.5 · 0.7), 손님 1,000명 × 300번 평균 판매: ε 0 → 301 · 0.01 → 547 · 0.1 → 660 · 0.3 → 634 · 1 → 499','재현 확인','deck1214','lv2','numpy default_rng(0 ~ 299)'),
       ('F02','ε = 0.1 한 번(시드 0): 추정 [0.31 0.41 0.70], 고른 횟수 [42 32 926], 총 판매 677','재현 확인','deck1214','lv2','numpy default_rng(0)'),
       ('F03','Q러닝 300판(α 0.5, γ 0.9, ε 0.2): 처음 20판 평균 11.0걸음 → 마지막 20판 6.7걸음, 학습된 길 0 → 1 → 2 → 6 → 10 → 11 → 15 (6걸음)','재현 확인','deck1214','lv3','numpy default_rng(0)'),
       ('F04','걸음 벌점 0: 마지막 20판 평균 32.5걸음, 학습된 길은 출발점에 머묾 (시드 50개 모두 창고 도달 실패)','재현 확인','deck1214','lv4','numpy default_rng(0 ~ 49)'),
       ('F05','AlphaGo(2016), 구글 데이터센터 냉방 절약(2016), RLHF 등 강화학습 응용 사례','문헌 사실','deck1214','lv4','강의 슬라이드 사례 장')],
refs=[dict(id='deck1214',title='12~14층 통합 실습 — 비지도 학습 · 강화학습 · 베이지안과 언어 모델 (강의 슬라이드, 한국어 · 中文)',by='안상선',issued={'date-parts':[[2026,12,3]]},URL='https://github.com/adminmrobo/python_machine_learning_lab/tree/main/slides'),
      dict(id='sutton',title='Reinforcement Learning: An Introduction (2nd ed.)',by='Richard S. Sutton, Andrew G. Barto · MIT Press (2018)',URL='http://incompleteideas.net/book/the-book-2nd.html'),
      dict(id='syllabus',title='강의계획서 — 파이썬머신러닝 (EB24220-02)',by='안상선')],
models=['매대 · 배달 로봇은 수업용 시뮬레이션입니다(실제 시장 데이터 아님).','“1,000명 × 300번” 위젯은 브라우저 난수로 다시 돌리므로 Colab(numpy) 결과와 조금 다를 수 있습니다. 회색 막대가 numpy 결과입니다.','Q러닝 화살표와 걸음 수 곡선은 numpy로 실제 학습한 기록을 그대로 그린 것입니다.'],
js=r'''
var L=LAB,$=L.$,D=__D13__,FF=function(){return getComputedStyle(document.body).fontFamily;};
var DR=[-1,1,0,0],DC=[0,0,-1,1],AR=['↑','↓','←','→'];
function step(s,a){var r=Math.min(Math.max(Math.floor(s/4)+DR[a],0),3),c=Math.min(Math.max(s%4+DC[a],0),3);return r*4+c;}
function board(c,x0,y0,sz,opt){var cell=sz/4;c.font='600 '+Math.round(cell*.32)+'px '+FF();c.textAlign='center';
 for(var s=0;s<16;s++){var r=Math.floor(s/4),q=s%4,x=x0+q*cell,y=y0+r*cell;c.fillStyle=s===15?'#13733a':(s===5?'#f3d3a3':'#e8f4f3');c.fillRect(x+2,y+2,cell-4,cell-4);
  if(opt.path&&opt.path.indexOf(s)>=0&&s!==15){c.strokeStyle='#e8833a';c.lineWidth=3;c.strokeRect(x+3,y+3,cell-6,cell-6);c.lineWidth=1;}
  c.fillStyle=s===15?'#ffffff':(s===5?'#a35c00':'#045e68');
  if(s===15)c.fillText('G',x+cell/2,y+cell*.62);else if(s===5)c.fillText('H',x+cell/2,y+cell*.62);else if(opt.arrows&&opt.seen[s])c.fillText(AR[opt.arrows[s]],x+cell/2,y+cell*.62);
  c.font='10px '+FF();c.fillStyle='#8a96a3';c.textAlign='left';c.fillText(s,x+5,y+13);c.textAlign='center';c.font='600 '+Math.round(cell*.32)+'px '+FF();}
 if(opt.robot!==undefined){var r2=Math.floor(opt.robot/4),q2=opt.robot%4;c.fillStyle='#16212b';c.beginPath();c.arc(x0+q2*cell+cell/2,y0+r2*cell+cell/2,cell*.24,0,7);c.fill();c.fillStyle='#fff';c.font='700 '+Math.round(cell*.22)+'px '+FF();c.fillText('R',x0+q2*cell+cell/2,y0+r2*cell+cell*.58);}}
function curve(c,x0,y0,w,h,log,upto,col){c.strokeStyle='#9aa5b1';c.beginPath();c.moveTo(x0,y0+h);c.lineTo(x0+w,y0+h);c.moveTo(x0,y0);c.lineTo(x0,y0+h);c.stroke();
 var Y=function(v){return y0+h-v/52*h;},X=function(i){return x0+i/300*w;};c.setLineDash([5,4]);c.strokeStyle='#13733a';c.beginPath();c.moveTo(x0,Y(6));c.lineTo(x0+w,Y(6));c.stroke();c.setLineDash([]);
 c.strokeStyle=col||'#1e55c8';c.beginPath();for(var i=0;i<upto;i++){i?c.lineTo(X(i+1),Y(log[i])):c.moveTo(X(1),Y(log[0]));}c.stroke();
 c.fillStyle='#5b6874';c.font='11px '+FF();c.textAlign='left';c.fillText('판마다 걸음 수',x0+4,y0+10);c.fillText('최단 6',x0+w-40,Y(6)-4);c.textAlign='right';c.fillText('판 →',x0+w,y0+h+14);c.textAlign='right';c.fillText('50',x0-4,Y(50)+4);c.fillText('0',x0-4,Y(0)+4);}
/* 1 — 직접 움직이기 */
var mv={s:0,tot:0,n:0,done:false,trail:[0]};
function mvDraw(msg){var cv=$('#mvCv');if(!cv)return;var F=L.fit(cv),c=F.c,W=F.W,H=F.H;c.clearRect(0,0,W,H);var sz=Math.min(H-10,W*.5);board(c,8,5,sz,{robot:mv.s,path:mv.trail});
 c.fillStyle='#16212b';c.textAlign='left';c.font='15px '+FF();var x=sz+30;c.fillText('상태(위치): '+mv.s,x,40);c.fillText('걸음 수: '+mv.n,x,68);c.font='700 22px '+FF();c.fillStyle=mv.tot<0?'#c9302c':'#13733a';c.fillText('점수 합: '+(mv.tot>=0?'+':'')+mv.tot.toFixed(2),x,106);
 $('#mvOut').innerHTML=msg||'로봇은 0번에 있습니다. 버튼으로 움직여 창고(G, 15번)로 가 보세요. 웅덩이(H, 5번)는 −1입니다.';}
[].forEach.call(document.querySelectorAll('#lv1 [data-mv]'),function(b){b.onclick=function(){if(mv.done)return;var a=+b.dataset.mv,s2=step(mv.s,a),r=s2===15?1:(s2===5?-1:-0.01);mv.n++;mv.tot+=r;var bump=s2===mv.s;mv.s=s2;mv.trail.push(s2);
 var m='행동 '+AR[a]+' → 상태 '+s2+(bump?' (벽에 부딪혀 제자리)':'')+', 보상 <b>'+(r>0?'+':'')+r+'</b>';
 if(s2===15){mv.done=true;m+=' — <b>창고 도착!</b> '+mv.n+'걸음, 점수 '+mv.tot.toFixed(2)+(mv.n===6?' (최고 점수)':' (6걸음이면 +0.95)');}
 if(s2===5){mv.done=true;m+=' — <b>웅덩이에 빠짐</b>, 판이 끝났습니다. 로봇은 이제 5번이 위험하다는 것을 배웁니다.';}
 mvDraw(m);};});
$('#mvReset').onclick=function(){mv={s:0,tot:0,n:0,done:false,trail:[0]};mvDraw();};mvDraw();window.addEventListener('resize',function(){mvDraw($('#mvOut').innerHTML);});
/* 2 — 밴딧 */
function rng(seed){var s=seed>>>0||1;return function(){s^=s<<13;s>>>=0;s^=s>>>17;s^=s<<5;s>>>=0;return s/4294967296;};}
function bandit(eps,runs){var P=[.3,.5,.7],tot=0,best=0;for(var r=0;r<runs;r++){var R=rng(1000+r*7919),cnt=[0,0,0],val=[0,0,0];
 for(var t=0;t<1000;t++){var a;if(R()<eps)a=Math.floor(R()*3);else{a=0;for(var k=1;k<3;k++)if(val[k]>val[a])a=k;}var rw=R()<P[a]?1:0;cnt[a]++;val[a]+=(rw-val[a])/cnt[a];tot+=rw;}best+=cnt[2]/1000;}
 return [tot/runs,best/runs];}
var BN=D.bandit,BK=['0','0.01','0.1','0.3','1'],last=null;
function bnDraw(){var cv=$('#bnCv');if(!cv)return;var F=L.fit(cv),c=F.c,W=F.W,H=F.H;c.clearRect(0,0,W,H);c.font='12px '+FF();
 var n=BK.length+(last?1:0),bw=(W-60)/n,Y=function(v){return H-30-v/760*(H-50);};
 c.setLineDash([5,4]);c.strokeStyle='#13733a';c.beginPath();c.moveTo(40,Y(700));c.lineTo(W-6,Y(700));c.stroke();c.setLineDash([]);c.fillStyle='#13733a';c.textAlign='left';c.fillText('C만 골랐다면 약 700',44,Y(700)-4);
 BK.forEach(function(k,i){var v=BN[k][0],x=46+i*bw;c.fillStyle=k==='0.1'?'#8a96a3':'#c9d1d9';c.fillRect(x+bw*.18,Y(v),bw*.64,H-30-Y(v));c.fillStyle='#16212b';c.textAlign='center';c.fillText(v,x+bw/2,Y(v)-4);c.fillText('ε '+k,x+bw/2,H-12);});
 if(last){var x=46+BK.length*bw;c.fillStyle='#1e55c8';c.fillRect(x+bw*.18,Y(last[1]),bw*.64,H-30-Y(last[1]));c.fillStyle='#16212b';c.textAlign='center';c.fillText(Math.round(last[1]),x+bw/2,Y(last[1])-4);c.fillText('지금 ε '+last[0].toFixed(2),x+bw/2,H-12);}}
function bnRun(){var e=+$('#epsR').value,r=bandit(e,300);last=[e,r[0],r[1]];bnDraw();
 $('#bnOut').innerHTML='ε = '+e.toFixed(2)+' → 평균 판매 <b>'+Math.round(r[0])+'개</b>, 가장 좋은 C를 고른 비율 <b>'+Math.round(r[1]*100)+'%</b> (브라우저 300번 평균)'+(e===0?' — 처음 고른 매대에 갇힙니다.':e>=0.6?' — 탐험이 너무 많아 배운 것을 잘 못 씁니다.':(e>=0.05&&e<=0.2?' — 가장 많이 파는 구간입니다.':''));}
$('#epsR').oninput=function(){$('#epsV').textContent=(+this.value).toFixed(2);};$('#epsRun').onclick=bnRun;bnRun();window.addEventListener('resize',bnDraw);
/* 3 — Q러닝 */
var QK=['1','5','10','20','50','100','200','300'],qAnim=null;
function qDraw(robot,pathUpto){var cv=$('#qCv');if(!cv)return;var k=QK[+$('#qR').value],ep=+k;$('#qV').textContent=k+'판';var F=L.fit(cv),c=F.c,W=F.W,H=F.H;c.clearRect(0,0,W,H);
 var sz=Math.min(H-10,W*.44);board(c,6,5,sz,{arrows:D.snaps[k],seen:D.seen[k],robot:robot,path:pathUpto?D.path.slice(0,pathUpto):null});
 curve(c,sz+40,10,W-sz-52,H-40,D.log,ep);
 var a=D.log.slice(Math.max(0,ep-20),ep),avg=a.reduce(function(x,y){return x+y;},0)/a.length;
 $('#qOut').innerHTML=k+'판 연습 뒤 — 화살표가 있는 자리 <b>'+D.seen[k].filter(function(v,i){return v&&i!==5&&i!==15;}).length+'곳</b>, 최근 '+a.length+'판 평균 <b>'+avg.toFixed(1)+'걸음</b>'+(ep===300?'. “학습된 길 따라가기”를 눌러 보세요.':'.');}
$('#qR').oninput=function(){if(qAnim)clearInterval(qAnim);qDraw();};
$('#qGo').onclick=function(){$('#qR').value=7;if(qAnim)clearInterval(qAnim);var i=0;qAnim=setInterval(function(){qDraw(D.path[i],i+1);i++;if(i>=D.path.length){clearInterval(qAnim);$('#qOut').innerHTML+='<br>탐험 없이 화살표만 따라가 <b>'+(D.path.length-1)+'걸음</b>(→ → ↓ ↓ → ↓) 만에 창고 도착. 웅덩이(5번)를 피했습니다.';}},420);};
qDraw();window.addEventListener('resize',function(){qDraw();});
/* 4 — 보상 설계 */
var pn='a';
function pnDraw(){var cv=$('#pnCv');if(!cv)return;var F=L.fit(cv),c=F.c,W=F.W,H=F.H;c.clearRect(0,0,W,H);var sz=Math.min(H-10,W*.4),A=pn==='a';
 var path=A?D.path:[0,0,0,0,0,0];board(c,6,5,sz,{arrows:A?D.snaps['300']:null,seen:A?D.seen['300']:[],path:path,robot:path[path.length-1]});
 curve(c,sz+40,10,W-sz-52,H-40,A?D.log:D.log0,300,A?'#1e55c8':'#c9302c');
 var a=(A?D.log:D.log0).slice(-20),avg=a.reduce(function(x,y){return x+y;},0)/20;
 $('#pnOut').innerHTML=A?'걸음 벌점 −0.01 — 마지막 20판 평균 <b>'+avg.toFixed(1)+'걸음</b>, 학습된 길 <b>6걸음</b>으로 창고 도착.':'걸음 벌점 0 — 마지막 20판 평균 <b>'+avg.toFixed(1)+'걸음</b>. 화살표를 따라가면 0번에서 위(벽)로 부딪히며 <b>제자리</b> — 모든 Q가 0으로 같아 늘 첫 행동을 고르기 때문입니다.';
 $('#pnA').classList.toggle('primary',A);$('#pnB').classList.toggle('primary',!A);$('#pnA').setAttribute('aria-pressed',A);$('#pnB').setAttribute('aria-pressed',!A);}
$('#pnA').onclick=function(){pn='a';pnDraw();};$('#pnB').onclick=function(){pn='b';pnDraw();};pnDraw();window.addEventListener('resize',pnDraw);
'''
)
PAGE['js'] = PAGE['js'].replace('__D13__', json.dumps(_D, ensure_ascii=False, separators=(',', ':')))

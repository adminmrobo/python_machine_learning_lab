# 14층 — 증거로 믿음을 고친다: 베이즈 정리 · 베타 분포 갱신 · 단어 세기와 나이브 베이즈(영어 리뷰) · 다음 단어 확률
# 원고: 「12~14층 통합 실습」 강의 슬라이드 PART 3 (2026-12-03). 언어 모델 예시는 영어 문장을 전제로 한다(중국어판도 영어 예시 유지).
import json, os
_D = json.load(open(os.path.join(os.path.dirname(__file__), 'w14_data.json'), encoding='utf-8'))
PAGE = dict(
num='14', slug='bayesian_and_language_models', kind='lecture', short='14층', prereq=['01', '13'],
title='증거로 믿음을 고친다 — 베이지안과 언어 모델', title_en='Updating beliefs with evidence: Bayes, naive Bayes on English reviews, and next-word probability',
subtitle='베이즈 정리 · 베타 분포 갱신 · 단어 세기(Bag of Words) · 나이브 베이즈 · 다음 단어 확률',
toc='냄새 검사기와 신메뉴 만족도로 베이즈를, 영어 리뷰로 나이브 베이즈와 언어 모델의 씨앗을',
kicker='파이썬 머신러닝 · 14층 · 14주차 · 통계 기반 모델 · 자연어 모델',
question='“검사기가 울렸다. 이 물고기는 정말 상했을까?” — 처음 믿음과 새 증거를 함께 계산해야 답이 나온다.',
desc='파이썬 머신러닝 14주차: 처음 믿음을 증거로 고치는 베이지안. 냄새 검사기로 보는 베이즈 정리, 손님 한 명씩 고치는 베타 분포, 영어 리뷰 24문장으로 단어 세기와 나이브 베이즈, “다음 단어 확률”로 보는 언어 모델의 씨앗, 생성형 AI + Colab 실습까지.',
cover_alt='14층 저울 연구실. 한쪽 접시에는 “처음 믿음” 구슬, 다른 접시에는 손님들이 건넨 증거 카드가 쌓이고, 벽에는 영어 단어 블록이 사슬처럼 이어지는 화면이 있으며 연구소 식구들이 지켜보는 픽셀 그림',
cover_cast=(('moa', 'think'), ('doc', 'scale'), ('asst', 'shock'), ('robo', 'calc'), ('fly', 'clip')),
intro='<p>12층은 정답 없이 무리를, 13층은 점수로 행동을 배웠습니다. 오늘은 <b>믿음</b>을 배웁니다. 우리는 늘 어떤 처음 믿음(“신메뉴는 반반쯤 좋아할 것”)을 갖고 있고, 증거(손님의 반응)가 오면 그 믿음을 고칩니다. 이 “고치는 계산”이 <b>베이즈</b>입니다. 네 곳을 들릅니다. ① 냄새 검사기로 보는 <b>베이즈 정리</b> ② 손님 한 명씩 고치는 <b>베타 분포</b> ③ 영어 리뷰의 단어를 세는 <b>나이브 베이즈</b> ④ “다음에 올 단어는?” — <b>언어 모델의 씨앗</b>. 언어 예시는 단어가 띄어쓰기로 깔끔하게 나뉘는 <b>영어</b>로 합니다.</p>',
first3=('처음 믿음(<b>사전</b>)에 증거를 곱해 새 믿음(<b>사후</b>)을 만드는 베이즈를 숫자와 문장에 씁니다.',
        '증거만 보면 속습니다 — 검사기가 90% 정확해도 울렸을 때 상했을 확률은 <b>33%</b>일 수 있습니다. 그리고 단어를 세기만 하는 모델은 “not”이 무엇을 꾸미는지 모릅니다.',
        '스팸 메일 거르기, 리뷰 긍정·부정 판정, 의료 검사 해석, 자동 완성과 대화형 AI의 “다음 단어 고르기”가 모두 이 위에 있습니다.'),
abbr=[('P(A)','A일 확률'),('P(A | B)','B를 알았을 때 A일 확률 (조건부 확률)'),('Beta(a, b)','베타 분포. “만족 비율이 얼마쯤일까”에 대한 믿음의 모양'),('NB','Naive Bayes, 나이브 베이즈'),('BoW','Bag of Words, 단어 주머니 — 순서를 버리고 개수만 셈'),('bigram','붙어 나온 두 단어 묶음')],
kpis=[('90% → 33%','검사기가 울렸을 때 진짜 상했을 확률'),('0.50 → 0.71','손님 20명(만족 15) 뒤 만족 비율 믿음'),('24문장 · 77단어','영어 리뷰로 학습한 나이브 베이즈'),('is → fresh 0.75','네 문장에서 센 다음 단어 확률')],
kpi_note='검사기 예시는 설명용 수치(상한 비율 10%, 탐지율 90%, 오경보 20%)입니다. 베타 분포와 나이브 베이즈(scikit-learn MultinomialNB), 다음 단어 확률은 이 페이지를 만들 때 직접 계산한 값이며, 영어 리뷰 24문장은 수업용 예시입니다.',
hero_talk=[
 ('moa','think','신메뉴를 먹어 본 손님이 아직 몇 명뿐이에요. 맛있는 메뉴인지 판단해도 될까요?'),
 ('doc','scale','지금 믿음에서 출발해서, 손님이 올 때마다 조금씩 고치면 됩니다. 그게 베이즈예요.'),
 ('robo','calc','손님이 많을수록 확신이 커지겠네!'),
 ('fly','clip','영어 리뷰도 마찬가지야. 단어 하나하나를 증거로 보는 거지.')],
recap='1층: 스팸 메일 8통으로 “단어를 세어 배우는” 나이브 베이즈를 처음 봤다. 13층: 해 보고 받은 점수로 평균을 조금씩 고쳤다 — 14층은 그 “고치기”를 확률로 한다.',
links=[('12~14층 통합 실습 슬라이드 (한국어 · 中文)','https://github.com/adminmrobo/python_machine_learning_lab/tree/main/slides','PART 3 베이지안과 언어 모델 — 베이즈 갱신 · 만족도 대시보드 · 영어 리뷰 나이브 베이즈 · 다음 단어 확률 (실습 3-1 ~ 3-3)')],
why=[('증거만 보면 속는다','정확한 검사기도 드문 일 앞에서는 헛짚기가 더 많습니다. 처음 비율(사전)을 같이 봐야 합니다.'),
     ('믿음은 조금씩 고친다','손님 두 명의 반응으로 메뉴를 없애지 않습니다. 증거가 쌓일수록 믿음이 좁아집니다.'),
     ('글도 숫자가 된다','단어를 세면 문장이 숫자 줄이 되고, 같은 베이즈 계산으로 긍정·부정을 맞힙니다. 순서를 보면 다음 단어도 맞힙니다.')],
bigpicture='<div class="flow"><span class="chip">① 베이즈 정리 (검사기)</span><span class="arr">→</span><span class="chip">② 베타 분포 갱신 (신메뉴)</span><span class="arr">→</span><span class="chip">③ 단어 세기 · 나이브 베이즈 (영어 리뷰)</span><span class="arr">→</span><span class="chip">④ 다음 단어 확률</span><span class="arr">→</span><span class="chip">실습: 생성 AI + Colab</span></div>',
steps=[
dict(id='lv1', short='베이즈 정리', title='검사기가 울렸다 — 정말 상했을까? 1,000마리로 세어 보는 베이즈 정리', concept='베이즈 정리', en='bayes theorem', cid='lab:concept/bayes-theorem',
 tag='방법: 사전 확률 · 탐지율 · 오경보율 · 1,000마리 표', analogy='화재 경보기의 오경보', sim='사전 · 탐지율 · 오경보율 바꿔 보기',
 scenes=[('토론','두 팀','사회: 박사')],
 situation='시장 물고기의 10%가 상했다고 합니다. 냄새 검사기는 상한 물고기 앞에서 90% 울리고, 멀쩡한 물고기 앞에서도 20%는 잘못 울립니다. 방금 검사기가 울렸습니다. 이 물고기가 상했을 확률은 몇 %일까요? 대부분 “90%쯤”이라고 답합니다.',
 why=dict(problem='새 증거(검사기가 울림)를 보고, 원래 알던 것(상한 비율)과 함께 진짜 확률을 구하고 싶습니다.', limit='검사기의 정확도(90%)만 보면, 멀쩡한 물고기가 훨씬 많아서 생기는 <b>헛울림</b>을 빼먹습니다.', solution='<b>베이즈 정리</b>: 사후 = 사전 × 증거의 무게. 어렵다면 <b>1,000마리로 세어</b> 봅니다. 상한 100마리 중 90마리가 울리고, 멀쩡한 900마리 중 180마리가 울립니다. 울린 270마리 중 진짜 상한 것은 90마리.', easy='화재 경보기는 불이 나면 거의 울리지만, 불은 드물고 요리 연기는 흔합니다. 그래서 경보가 울렸을 때 대부분은 요리 연기입니다.'),
 math=dict(q='90%짜리 검사기인데 왜 33%예요?', school='비율과 분수. “울린 것 중에 상한 것”의 비율 = 상한 것 중 울린 수 ÷ 울린 전체 수.',
   eq='P(상함 | 울림) = P(울림 | 상함) × P(상함) ÷ P(울림) = 0.9 × 0.1 ÷ (0.9 × 0.1 + 0.2 × 0.9)', rows=[('P(상함) = 0.1','사전 — 검사 전에 알던 상한 비율'),('P(울림 | 상함) = 0.9','탐지율 — 상한 것 앞에서 울리는 비율'),('P(울림 | 멀쩡) = 0.2','오경보율 — 멀쩡한 것 앞에서 잘못 울리는 비율'),('P(상함 | 울림)','사후 — 울렸다는 증거를 본 뒤의 믿음')],
   calc='1,000마리: 상함 100 → 울림 <b>90</b>, 멀쩡 900 → 울림 <b>180</b>. 울린 270마리 중 상한 것 90 → 90 ÷ 270 = <b>0.33</b>. 오경보율을 5%로 낮추면 90 ÷ (90 + 45) = 0.67. 상한 비율이 50%인 시장이면 0.9 × 0.5 ÷ (0.45 + 0.1) = 0.82.',
   comment='검사기보다 “원래 상한 게 얼마나 드문가”가 더 크게 작용하네요!'),
 pair=(('일상으로 치면','“이 독감 검사는 90% 정확하다” — 유행이 아닐 때 양성이 나오면 실제 독감일 확률은 생각보다 낮습니다. 의사가 증상과 유행 정도(사전)를 함께 묻는 이유입니다.'),
       ('연구소에서는','스팸 필터, 사기 거래 경보, 공장 불량 검사기 모두 같은 함정이 있습니다. 10층의 “드문 청구”처럼, 찾는 것이 드물수록 울린 것 중 헛짚은 비율이 커집니다.')),
 talk=[('doc','judge','토론: 검사기가 울렸습니다. 상했을 확률은?'),
       ('robo','happy','검사기가 90% 정확하니까 90%! 쉽네!'),
       ('fly','magnify','1,000마리로 세 봐. 울린 270마리 중에 상한 건 90마리야. 33%.'),
       ('asst','shock','처음에 90%라고 생각한 사람, 저도 손 들게요… 원래 상한 비율을 빼먹었어요.')],
 panel='<div class="ctrl"><label class="sl"><span>상한 비율 (사전)</span><input type="range" id="bPr" min="1" max="60" step="1" value="10"><b id="bPrV">10%</b></label><label class="sl"><span>탐지율</span><input type="range" id="bSe" min="50" max="100" step="1" value="90"><b id="bSeV">90%</b></label><label class="sl"><span>오경보율</span><input type="range" id="bFp" min="1" max="50" step="1" value="20"><b id="bFpV">20%</b></label></div><div class="tbl"><table id="bT"></table></div><div class="insight" id="bOut" aria-live="polite"></div>',
 panel_title='직접 해 보기 — 1,000마리로 세는 베이즈 정리 (숫자는 설명용 가정)',
 explain='<p>① 표의 굵은 숫자 두 개(울린 상한 것, 울린 멀쩡한 것)만 보면 됩니다. 사후 = 앞의 것 ÷ 둘의 합. ② 상한 비율을 1%로 내리면 검사기가 울려도 대부분 헛울림입니다. ③ 오경보율을 낮추는 것이 탐지율을 높이는 것보다 사후를 더 크게 올리는 경우가 많습니다. ④ “정확도 90%”라는 말만으로는 울렸을 때의 의미를 알 수 없습니다 — 사전 비율이 꼭 필요합니다.</p>',
 interp='보고서에서 “검사 정확도 90%” 대신 “울렸을 때 실제 상한 비율 33% (상한 비율 10% 가정)”으로 적습니다. 읽는 사람이 바로 행동(재검사 여부)을 정할 수 있습니다.',
 limit='한 번의 증거로 믿음을 고쳤습니다. 증거가 손님 한 명, 두 명… 계속 들어오면 믿음은 어떻게 변할까요?', limit_label='증거가 쌓이는 경우는 아직',
 code=[('prior, sens, fp = 0.1, 0.9, 0.2','사전 · 탐지율 · 오경보율'),('ring_bad = 1000 * prior * sens','울린 상한 것 (90마리)'),('ring_ok = 1000 * (1 - prior) * fp','울린 멀쩡한 것 (180마리)'),('ring_bad / (ring_bad + ring_ok)','사후 확률 (0.33)')],
 check=dict(title='여기까지 됐나요?', items=['사전(원래 비율) · 탐지율 · 오경보율을 구분한다','1,000마리로 세어 사후 확률을 구할 수 있다','찾는 것이 드물수록 울린 것 중 헛짚은 것이 많다'], ask='베이즈 정리를 1,000명 표로 다시 한 번 설명해 줘. 숫자는 내가 바꿔 볼게.'),
 quiz=[dict(q='상한 비율 10%, 탐지율 90%, 오경보율 20%. 울렸을 때 상했을 확률은?',o=['90%','약 33%','10%','20%'],a=1,why='1,000마리 중 울린 것: 상함 90 + 멀쩡 180 = 270. 90 ÷ 270 ≈ 0.33.'),
       dict(q='상한 비율 10%, 탐지율 90%, 오경보율 5%이면 사후 확률은? (계산)',o=['약 33%','약 50%','약 67%','90%'],a=2,why='울린 상한 90, 울린 멀쩡 900 × 0.05 = 45 → 90 ÷ 135 ≈ 0.67.')]),
dict(id='lv2', short='베타 분포', title='손님 한 명이 올 때마다 믿음이 움직인다 — 베타 분포 갱신', concept='베타 분포 베이즈 갱신', en='beta binomial bayesian update', cid='lab:concept/bayesian-update',
 tag='방법: 사전 Beta(2, 2) + 만족 · 불만 수 = 사후 · 평균 · 95% 구간', analogy='신메뉴 시식 평가', sim='만족 · 불만 손님 수 바꿔 보기',
 scenes=[('조별발표','주판봇팀','발표: 모아 · 주판봇')],
 situation='고등어 버거를 새로 냈습니다. 처음에는 “반반쯤 좋아할 것”이라고 믿었습니다. 손님 20명 중 15명이 만족했습니다. 만족 비율은 정확히 75%일까요? 20명뿐인데 그렇게 단정해도 될까요?',
 why=dict(problem='적은 손님의 반응으로 만족 비율을 추정하고, 그 추정이 얼마나 확실한지도 함께 알고 싶습니다.', limit='15 ÷ 20 = 0.75라는 숫자 하나는 확신의 크기를 말해 주지 않습니다. 2명 중 2명 만족(100%)과 200명 중 150명 만족(75%)은 무게가 다릅니다.', solution='믿음을 숫자 하나가 아니라 <b>모양(분포)</b>으로 둡니다 — <b>베타 분포</b> Beta(a, b). 갱신은 덧셈입니다: 만족한 손님 수를 a에, 불만인 손님 수를 b에 더합니다. 모양의 가운데가 믿음, 폭이 불확실함입니다.', easy='신메뉴 시식 평가를 한 명씩 받을 때마다 “좋을 것 같다”는 마음이 조금씩 움직이고, 평가가 쌓일수록 마음이 굳어집니다.'),
 math=dict(q='“덧셈만 하면 된다”는 게 정말이에요?', school='분수와 평균. 베타 분포의 평균은 a ÷ (a + b)입니다.',
   eq='사후 Beta(a + 만족, b + 불만) · 평균 = a ÷ (a + b)', rows=[('Beta(2, 2)','사전 — “반반쯤, 확신은 약함” (평균 0.5)'),('만족 15 · 불만 5','증거'),('Beta(17, 7)','사후 — 평균 17 ÷ 24 = 0.708'),('95% 구간','믿음의 95%가 들어가는 범위 — 좁을수록 확신')],
   calc='사전 Beta(2, 2) → 손님 20명(만족 15) → Beta(17, 7): 평균 <b>0.708</b>, 95% 구간 <b>0.52 ~ 0.87</b>. 같은 비율로 손님 200명(만족 150) → Beta(152, 52): 평균 <b>0.745</b>, 구간 <b>0.68 ~ 0.80</b>. 구간 폭이 0.35에서 0.12로 좁아집니다.',
   comment='진짜 덧셈이네요! 그리고 손님이 많아지니까 0.75 쪽으로 다가가면서 폭이 좁아져요.'),
 pair=(('일상으로 치면','별점이 5.0인 가게라도 리뷰가 2개면 믿기 어렵고, 4.6이라도 리뷰가 2,000개면 믿을 만합니다. 우리가 이미 머릿속으로 하는 베이즈입니다.'),
       ('연구소에서는','손님 20명 뒤 “만족 비율 약 71%, 52 ~ 87% 사이일 가능성이 큼”이라고 보고합니다. 하한 52%가 목표(예: 60%)보다 낮으니 “더 지켜본다”로 결정할 수 있습니다.')),
 talk=[('moa','report','발표할게요! 손잡이를 만족 15, 불만 5에 두면 평균 0.708이에요. 처음 믿음 0.5에서 0.75 쪽으로 끌려왔어요.'),
       ('robo','calc','그럼 만족 60, 불만 20으로 바꾸면? 비율은 똑같이 3 : 1이잖아.'),
       ('fly','point','움직여 봐. 가운데는 비슷한데 곡선이 훨씬 뾰족해져. 같은 비율이라도 증거가 많으면 확신이 커지는 거야.'),
       ('doc','board','그래서 베이즈는 “얼마일까”와 함께 “얼마나 확실한가”를 한 번에 줍니다.')],
 panel='<div class="ctrl"><label class="sl"><span>만족 손님</span><input type="range" id="lkR" min="0" max="150" step="1" value="15"><b id="lkV">15</b></label><label class="sl"><span>불만 손님</span><input type="range" id="dkR" min="0" max="150" step="1" value="5"><b id="dkV">5</b></label><button type="button" class="bt" id="bt20">20명 (15 : 5)</button><button type="button" class="bt" id="bt200">200명 (150 : 50)</button></div><canvas class="cv" id="btCv" style="height:240px"></canvas><div class="insight" id="btOut" aria-live="polite"></div>',
 panel_title='직접 해 보기 — 손님 수를 바꿔 믿음(베타 분포) 보기 (사전 Beta(2, 2))',
 explain='<p>① 회색 점선은 처음 믿음 Beta(2, 2), 청록 곡선이 지금 믿음입니다. 가로축은 “만족 비율”입니다. ② 만족 손님을 늘리면 곡선이 오른쪽으로, 불만 손님을 늘리면 왼쪽으로 움직입니다. ③ “20명”과 “200명” 버튼을 번갈아 누르면 같은 3 : 1 비율인데도 곡선의 폭이 크게 다릅니다. ④ 손님 0명(만족 0 · 불만 0)이면 사전 그대로입니다 — 증거가 없으면 믿음도 그대로입니다.</p>',
 interp='A/B 테스트, 신메뉴 평가, 불량률 추정에서 “평균 ± 구간”을 함께 보고합니다. 구간의 하한이 목표를 넘을 때 결정을 내리면, 운 좋은 초반 몇 명에 휘둘리지 않습니다.',
 limit='숫자(만족 · 불만)를 증거로 썼습니다. 그런데 손님이 남긴 것이 숫자가 아니라 <b>문장</b>이라면?', limit_label='문장을 증거로 쓰는 법은 아직',
 code=[('a0, b0 = 2, 2','사전 믿음: 반반쯤'),('a1, b1 = a0 + like, b0 + dislike','사후 = 사전 + 증거 (덧셈)'),('beta.ppf([0.025, 0.975], a1, b1)','95% 구간 (scipy)'),('plt.plot(x, beta.pdf(x, a1, b1))','믿음의 모양 그리기')],
 quiz=[dict(q='사전 Beta(2, 2)에 만족 8, 불만 2를 더한 사후는?',o=['Beta(8, 2)','Beta(10, 4)','Beta(2, 2)','Beta(16, 4)'],a=1,why='만족 수를 a에, 불만 수를 b에 더합니다: (2 + 8, 2 + 2) = (10, 4).'),
       dict(q='Beta(10, 4)의 평균은? (계산)',o=['0.40','0.71','0.80','10.0'],a=1,why='10 ÷ (10 + 4) = 10 ÷ 14 ≈ 0.71.')]),
dict(id='lv3', short='나이브 베이즈', title='문장을 숫자로 — 영어 단어를 세고, 단어마다 증거를 곱한다', concept='단어 세기와 나이브 베이즈', en='bag of words and naive bayes', cid='lab:concept/naive-bayes',
 tag='방법: CountVectorizer(단어 주머니) · MultinomialNB · 영어 리뷰 24문장', analogy='단어 증거 저울', sim='영어 문장 넣어 보기',
 scenes=[('개인발표','초파리팀','발표: 시아')],
 situation='어시장 리뷰 24개(긍정 12 · 부정 12, 영어)가 있습니다. 새 리뷰 “fresh fish and friendly staff”는 긍정일까요? 사람은 한눈에 알지만, 컴퓨터는 문장을 계산할 수 없습니다. 먼저 문장을 숫자로 바꿔야 합니다.',
 why=dict(problem='짧은 리뷰 문장이 긍정인지 부정인지 자동으로 판정하고 싶습니다.', limit='1 · 2단계의 베이즈는 숫자(만족 수)를 증거로 썼습니다. 문장은 그대로는 계산할 수 없습니다.', solution='① <b>단어 세기</b>(Bag of Words): 띄어쓰기로 단어를 나누고, 순서는 버리고 “몇 번 나왔나”만 셉니다 — 문장 하나가 숫자 줄 하나가 됩니다. ② <b>나이브 베이즈</b>: 긍정 리뷰에서 그 단어가 나올 확률과 부정 리뷰에서 나올 확률을 구해, 새 문장의 단어마다 증거를 곱합니다. 큰 쪽이 답.', easy='저울 양쪽에 단어를 하나씩 올립니다. “fresh”는 긍정 쪽, “smelled”는 부정 쪽 접시에 무게를 더합니다. 다 올린 뒤 기운 쪽이 답입니다.'),
 math=dict(q='단어마다 “곱한다”는 게 무슨 뜻이에요?', school='확률의 곱(동시에 일어날 확률)과 비율 비교.',
   eq='점수(긍정) = P(긍정) × P(단어₁ | 긍정) × P(단어₂ | 긍정) × … → 긍정 · 부정 점수 중 큰 쪽', rows=[('단어 주머니','문장 → 단어별 개수 (순서는 버림)'),('P(fresh | 긍정)','긍정 리뷰에 fresh가 나올 확률 (그 단어 수 + 1) ÷ (전체 단어 수 + 단어 종류 수)'),('“나이브(순진한)”','단어끼리는 서로 상관없다고 가정 — 틀린 가정이지만 의외로 잘 맞음'),('+1','한 번도 안 나온 단어가 점수를 0으로 만들지 않게 하는 장치')],
   calc='24문장으로 학습한 결과(영어 그대로): “fresh fish and friendly staff” → 긍정 <b>0.94</b>. “expensive and smelled bad” → 부정 <b>0.93</b>. “small portions but tasty” → 긍정 0.67(칭찬과 불평이 섞여 확신 낮음). 그런데 “the fish was not fresh” → 긍정 0.66, “not bad, quite fresh” → 부정 0.80 — <b>둘 다 틀림</b>.',
   comment='not이 있는데 긍정이라니! 단어를 세기만 하니까 fresh만 크게 보이는 거군요.'),
 pair=(('일상으로 치면','스팸 메일 거르기의 고전 방법입니다. “free”, “winner”, “click” 같은 단어가 많을수록 스팸 쪽 저울이 기웁니다(1층의 메일 8통 예시).'),
       ('연구소에서는','리뷰 수천 개를 사람이 다 읽을 수 없을 때, 먼저 나이브 베이즈로 부정 리뷰를 걸러 담당자에게 보냅니다. 단, 부정어(not, never)와 섞인 문장은 틀리기 쉬우니 사람이 다시 봅니다.')),
 talk=[('sia','explain','아래 입력란에 영어 문장을 직접 넣어 보세요. 단어마다 어느 쪽 증거인지 막대로 나와요. 오른쪽이 긍정, 왼쪽이 부정이에요.'),
       ('asst','shock','“the fish was not fresh”를 긍정으로 봤어요! not이 있는데요?'),
       ('sia','think','not은 부정 쪽으로 세게 당기는데, fish · was · fresh가 모두 긍정 쪽이라 합치면 긍정이 이겨요. not이 fresh를 꾸민다는 걸 몰라요.'),
       ('doc','judge','문장을 더 넣는 것만으로는 잘 안 고쳐집니다. 단어의 <b>순서</b>를 봐야 합니다 — 4단계로 갑니다.')],
 panel='<div class="ctrl"><input type="text" id="nbIn" value="the fish was not fresh" aria-label="영어 리뷰 문장" style="flex:1;min-width:220px;padding:8px 10px;border:1px solid #c9d1d9;border-radius:8px;font-size:15px"><button type="button" class="bt primary" id="nbGo">판정</button></div><div class="ctrl" id="nbPre"></div><canvas class="cv" id="nbCv" style="height:230px"></canvas><div class="insight" id="nbOut" aria-live="polite"></div>',
 panel_title='직접 해 보기 — 영어 문장을 넣어 나이브 베이즈 판정 보기 (24문장으로 학습한 실제 모델)',
 explain='<p>① 막대 하나가 단어 하나의 증거입니다: 오른쪽(청록)은 긍정 쪽, 왼쪽(주황)은 부정 쪽. 길이는 log(P(단어 | 긍정) ÷ P(단어 | 부정)). ② 학습한 77개 단어에 없는 단어(예: quite)는 회색으로 무시됩니다. ③ “not”은 부정 쪽으로 길지만, “fish · was · fresh” 세 단어가 긍정 쪽으로 합쳐 더 세게 당깁니다 — 그래서 “the fish was not fresh”가 긍정이 됩니다. ④ 두 단어 묶음(bigram)을 써도 이 작은 데이터로는 여전히 틀립니다(0.75 · 0.80). 데이터가 훨씬 많아야 하고, 순서를 보는 모델이 필요합니다.</p>',
 interp='리뷰 자동 분류를 도입할 때 “정확도 OO%”와 함께 <b>틀리는 문장의 유형</b>(부정어, 칭찬과 불평이 섞인 문장)을 보고서에 적습니다. 그런 문장은 사람이 다시 보도록 규칙을 둡니다.',
 changed='리뷰 24문장은 실제 가게 리뷰가 아닌 수업용 예시입니다. 생성형 AI에게 직접 쓰게 하면 문장이 달라 확률도 조금씩 달라집니다.',
 limit='단어를 세기만 하면 순서가 사라집니다. 순서를 되살리는 가장 작은 방법 — 붙어 나온 두 단어를 세 봅니다.', limit_label='단어 순서는 버림',
 code=[('vec = CountVectorizer()','단어마다 몇 번 나왔는지 세는 도구'),('X_text = vec.fit_transform(reviews)','24문장 → 24줄의 숫자 표'),('nb = MultinomialNB().fit(X_text, labels)','나이브 베이즈 학습'),('nb.predict_proba(vec.transform(new))','새 문장의 긍정 · 부정 확률')],
 check=dict(title='단어 세기, 설명돼?', items=['단어 주머니는 순서를 버리고 개수만 센다','나이브 베이즈는 단어마다의 증거를 곱해 큰 쪽을 고른다','부정어(not)가 무엇을 꾸미는지는 모른다'], ask='나이브 베이즈가 “not fresh”를 틀리는 이유를 저울 비유로 설명해 줘.'),
 quiz=[dict(q='단어 주머니(Bag of Words)가 버리는 정보는?',o=['단어의 개수','단어의 순서','단어의 철자','문장의 수'],a=1,why='단어별 개수만 남기고 순서는 버립니다. 그래서 “not fresh”와 “fresh, not bad”가 같은 재료로 보입니다.'),
       dict(q='긍정 리뷰 단어 100개 중 fresh가 7번, 단어 종류는 77개입니다. +1을 써서 P(fresh | 긍정)을 구하면? (계산)',o=['7 ÷ 100 = 0.07','8 ÷ 177 ≈ 0.045','7 ÷ 77 ≈ 0.091','1 ÷ 177 ≈ 0.006'],a=1,why='(7 + 1) ÷ (100 + 77) = 8 ÷ 177 ≈ 0.045. 한 번도 안 나온 단어도 0이 되지 않게 모두 1씩 더합니다.')]),
dict(id='lv4', short='다음 단어', title='“is” 다음에는 무엇이 올까 — 붙어 나온 두 단어로 보는 언어 모델의 씨앗', concept='다음 단어 확률 (바이그램 언어 모델)', en='bigram next word probability', cid='lab:concept/language-model',
 tag='방법: 붙어 나온 두 단어 세기 · 다음 단어 확률 · 이어 쓰기', analogy='끝말잇기 대신 “다음 말 잇기”', sim='단어를 골라 다음 단어 확률 보기',
 scenes=[('조별발표','주판봇팀','발표: 하루')],
 situation='“the fish is …” 다음에 올 단어를 맞혀 보세요. 아마 “fresh”가 떠오를 겁니다. 우리는 수많은 문장을 읽으며 “is 다음에는 이런 단어가 자주 온다”는 감을 익혔습니다. 기계에게 이 감을 숫자로 주는 가장 작은 방법은 무엇일까요?',
 why=dict(problem='앞 단어를 보고 다음 단어를 확률로 맞히고 싶습니다 — 순서를 다루는 첫걸음입니다.', limit='3단계의 단어 주머니는 순서를 버려서 “not fresh”를 이해하지 못했습니다.', solution='문장에서 <b>붙어 나온 두 단어</b>(바이그램)를 셉니다. “is → fresh”가 3번, “is → cheap”이 1번이면, is 다음이 fresh일 확률은 3 ÷ 4 = <b>0.75</b>. 이 확률로 단어를 하나씩 이어 붙이면 문장이 생깁니다.', easy='친구가 “오늘 점심은…” 하면 “김치찌개?”가 떠오르는 것처럼, 앞말 다음에 자주 오는 말을 기억해 두는 것입니다.'),
 math=dict(q='ChatGPT도 이걸 하는 거예요?', school='조건부 확률. “앞 단어가 is일 때” 다음 단어별 비율.',
   eq='P(다음 = fresh | 앞 = is) = (is fresh가 나온 수) ÷ (is 다음에 무엇이든 나온 수)', rows=[('바이그램','붙어 나온 두 단어 묶음 — 앞 단어 하나만 봄'),('오늘의 네 문장','the fish is fresh. / the fish is cheap. / the fish is fresh and tasty. / the squid is fresh.'),('대규모 언어 모델','앞의 수천 단어를 보고, 엄청나게 많은 문장으로 이 확률을 배움'),('이어 쓰기','가장 확률 높은 단어(또는 확률대로 뽑은 단어)를 하나씩 붙임')],
   calc='네 문장에서 “is” 다음: fresh <b>3번</b>, cheap <b>1번</b> → P(fresh | is) = 3 ÷ 4 = <b>0.75</b>, P(cheap | is) = 0.25. 대화형 AI도 본질은 “지금까지의 단어 다음에 올 단어의 확률”을 계산하는 일입니다. 다른 점은 앞 단어 하나가 아니라 수천 단어를 보고, 수없이 많은 문장으로 배운다는 것 — 그래서 “not fresh” 같은 순서도 구별합니다.',
   comment='세는 것만으로 문장을 만든다니! 앞 단어를 더 많이 보면 똑똑해지는 거군요.'),
 pair=(('일상으로 치면','휴대폰 자판의 자동 완성이 “내일” 다음에 “봐”, “만나”를 띄워 주는 것이 같은 원리입니다. 내가 자주 쓴 말일수록 앞에 뜹니다.'),
       ('연구소에서는','24개 리뷰 전체로 세면 “the” 다음 후보가 fish · squid · mackerel · sashimi · flounder … 로 늘어납니다. 데이터가 많아질수록 다음 단어 후보가 풍부해지고, 이어 쓴 문장도 그럴듯해집니다.')),
 talk=[('asst','report','발표할게요! 아래에서 단어를 누르면 그 다음에 올 단어의 확률이 막대로 나와요. “is”를 누르면 fresh 0.75, cheap 0.25예요.'),
       ('robo','happy','그럼 “이어 쓰기”를 계속 누르면 나도 리뷰를 쓸 수 있겠네!'),
       ('fly','arms','네 문장짜리 기억으로는 “the fish is fresh .”에서 맴돌아. 24개 리뷰로 바꾸면 조금 다양해지고.'),
       ('doc','verdict','그게 언어 모델의 씨앗입니다. 더 긴 앞말과 훨씬 많은 문장 — 그 차이가 오늘의 대화형 AI를 만듭니다.')],
 panel='<div class="ctrl"><button type="button" class="bt primary" id="cpA" aria-pressed="true">네 문장</button><button type="button" class="bt" id="cpB" aria-pressed="false">리뷰 24개</button><button type="button" class="bt" id="genB">“the”부터 이어 쓰기</button></div><div class="ctrl" id="wdB"></div><canvas class="cv" id="bgCv" style="height:220px"></canvas><div class="insight" id="bgOut" aria-live="polite"></div>',
 panel_title='직접 해 보기 — 단어를 골라 다음 단어 확률 보기 (영어 문장에서 직접 센 값)',
 explain='<p>① 단어 버튼을 누르면 그 단어 바로 다음에 나온 단어들의 비율이 막대로 나옵니다. ② “네 문장”에서 is → fresh 0.75 · cheap 0.25입니다. ③ “이어 쓰기”는 “the”에서 시작해 가장 확률 높은 단어를 하나씩 붙이고 마침표에서 멈춥니다. 늘 같은 문장이 나오는 것은 앞 단어 하나만 보기 때문입니다. ④ 대화형 AI는 확률대로 뽑기도 하고(그래서 매번 답이 조금 다름), 앞의 긴 문맥을 봅니다.</p>',
 interp='자동 완성, 맞춤법 추천, 검색어 추천이 이 계산 위에 있습니다. 실제 서비스는 훨씬 긴 앞말과 큰 데이터로 같은 질문 — “다음에 무엇이 올까?” — 에 답합니다.',
 limit='세 층에 걸쳐 정답 없이(12층), 점수로(13층), 증거로(14층) 배우는 법을 봤습니다. 15층 점검실에서 모두 모아 최종 프로젝트로 정리합니다.', limit_label='전체 정리는 15층',
 code=[('words = text.split()','띄어쓰기로 단어 나누기'),('pairs = Counter(zip(words, words[1:]))','붙어 나온 두 단어 세기'),('after = {b: n for (a, b), n in pairs.items() if a == "is"}','“is” 다음에 온 단어만'),('{w: n / total for w, n in after.items()}','다음 단어 확률 (fresh 0.75)')],
 check=dict(title='언어 모델의 씨앗, 설명돼?', items=['바이그램은 앞 단어 하나를 보고 다음 단어 확률을 센다','이어 쓰기는 확률 높은 단어를 하나씩 붙이는 것','대화형 AI는 훨씬 긴 앞말과 많은 문장으로 같은 일을 한다'], ask='바이그램과 대화형 AI의 차이를 세 줄로 비교해 줘.'),
 quiz=[dict(q='“is” 다음에 fresh가 3번, cheap이 1번 나왔습니다. P(cheap | is)는? (계산)',o=['0.25','0.33','0.75','1'],a=0,why='1 ÷ (3 + 1) = 0.25.'),
       dict(q='바이그램 모델이 “the fish is fresh .”만 반복해서 쓰는 이유는?',o=['데이터가 영어라서','앞 단어 하나만 보고 늘 가장 확률 높은 단어를 고르기 때문','학습률이 커서','마침표가 없어서'],a=1,why='앞 단어 하나만 보고 최댓값을 고르면 같은 길만 갑니다. 확률대로 뽑거나 더 긴 앞말을 봐야 다양해집니다.')]),
],
nav_extra=[('prompt','실습')],
extra_sections=['''<section class="level" id="prompt"><div class="wrap"><h2>실습 — 생성형 AI에게 물어 Colab에서 돌리기</h2>
<p>언어 실습의 문장은 <b>영어</b>로 합니다(중국어판도 같은 영어 예시). 아래 프롬프트를 복사해 생성형 AI에 보내고, 받은 코드를 <a href="https://colab.research.google.com" target="_blank" rel="noopener">Colab</a> 셀에 붙여 Shift + Enter. 슬라이드와 정답 노트북은 <a href="https://github.com/adminmrobo/python_machine_learning_lab/tree/main/slides" target="_blank" rel="noopener">slides 폴더</a>에 있습니다.</p>
<div class="tbl"><table><thead><tr><th style="white-space:nowrap">실습</th><th>그대로 보낼 프롬프트</th><th>확인할 숫자</th></tr></thead><tbody>
<tr><td style="white-space:nowrap">3-1</td><td>[역할] 너는 통계 조교야.<br>[데이터] 파일 없음 — 신메뉴(고등어 버거) 손님 20명 중 15명 만족.<br>[요청] 사전 Beta(2,2)에서 베이즈 갱신한 사후 분포를 구해 줘. 사전·사후 평균과 사후 95% 구간을 출력하고, 두 분포를 한 그래프에 그려 줘.<br>[조건] scipy 사용, def 없이, 주석은 한국어, 그래프 글자는 영어</td><td>사후 평균 0.708 · 95% 구간 0.516 ~ 0.868</td></tr>
<tr><td style="white-space:nowrap">3-1 ②</td><td>“만족 · 불만 손님 수를 ipywidgets 슬라이더(0 ~ 60)로 바꿀 수 있게 해서, 움직일 때마다 사후 분포와 95% 구간을 다시 그려 줘.”</td><td>15 : 5와 60 : 20 비교 — 비율은 같아도 곡선 폭이 다름</td></tr>
<tr><td style="white-space:nowrap">3-2</td><td>[역할] 너는 자연어 처리 조교야.<br>[데이터] 어시장 영어 리뷰 24문장(긍정 12, 부정 12)을 직접 써서 리스트로 만들어 줘.<br>[요청] CountVectorizer로 단어를 세고 MultinomialNB로 학습한 뒤, 새 문장 'fresh fish and friendly staff', 'expensive and smelled bad', 'small portions but tasty'의 긍정·부정 확률을 표로 보여 줘.<br>[조건] Colab에서 바로 실행, def 없이, 주석은 한국어</td><td>첫 문장 긍정, 둘째 부정, 셋째는 확신 낮음 (AI가 쓴 리뷰에 따라 소수점은 다름)</td></tr>
<tr><td style="white-space:nowrap">3-3</td><td>“영어 문장 ‘the fish is fresh . the fish is cheap . the fish is fresh and tasty . the squid is fresh .’에서 붙어 나온 두 단어를 세고, ‘is’ 다음에 올 단어의 확률을 출력해 줘.”</td><td>{'fresh': 0.75, 'cheap': 0.25}</td></tr>
</tbody></table></div>
<div class="recap"><b>틀리는 문장도 확인 —</b> 3-2 코드 아래에 <code>new = ["the fish was not fresh", "not bad, quite fresh"]</code>를 넣어 다시 돌려 보세요. 무엇이 더 있어야 고쳐질지(데이터? 순서?) 한 줄로 적는 것이 오늘의 과제입니다.</div>
</div></section>'''],
duel=dict(q='검사기가 울렸다 — 상했을 확률은 90%? 33%?',
 intro='상한 비율 10%, 탐지율 90%, 오경보율 20%인 시장에서 검사기가 울렸습니다. 1,000마리를 실제로 검사해 “울린 것 중 상한 비율”을 세고, 그 값에 더 가깝게 말한 팀이 이깁니다.',
 fly_pick='33% — 1,000마리로 세어 보기', fly_line='울린 270마리 중 상한 건 90마리. 원래 비율을 같이 봐야 해.',
 robo_pick='90% — 검사기 정확도 그대로', robo_line='검사기가 90% 정확하니까 울렸으면 90% 상한 거지!',
 metric='실제 “울린 것 중 상한 비율”과의 차이(%p, 작을수록 좋음)', fly_who='발표: 시아 · 초파리', robo_who='발표: 주판봇 · 하루', higher=False,
 run='return {fly:0,robo:57,flyTxt:"차이 0%p (33% 예측)",roboTxt:"차이 57%p (90% 예측)"};',
 announce='return "1,000마리 검사 결과 울린 270마리 중 상한 것은 90마리, <b>33%</b>. 초파리팀은 딱 맞혔고, 주판봇팀은 <b>57%p</b> 빗나갔어요.";',
 verdict='return "초파리팀 승. 주판봇팀이 말한 90%는 “상했을 때 울릴 확률”이고, 묻는 것은 “울렸을 때 상했을 확률”입니다. 순서를 바꾸면 다른 질문이 됩니다 — 사전 비율이 둘을 잇는 다리입니다.";'),
summary='''<p style="font-size:14px;color:#5b6874">검사기 숫자는 설명용 가정, 베타 분포는 scipy, 나이브 베이즈는 scikit-learn(영어 리뷰 24문장, 수업용 예시)으로 이 페이지를 만들 때 직접 계산한 값입니다.</p>
<div class="tbl"><table><thead><tr><th>무엇을</th><th>증거</th><th>결과</th><th>한 줄 평</th></tr></thead><tbody>
<tr><td>냄새 검사기 (베이즈 정리)</td><td>울림</td><td>90% → <b>33%</b></td><td>드문 일 앞에서는 헛울림이 많다</td></tr>
<tr><td>신메뉴 만족도 (베타 분포)</td><td>손님 20명 (만족 15)</td><td>0.50 → <b>0.708</b>, 구간 0.52 ~ 0.87</td><td>믿음 + 확신의 크기</td></tr>
<tr><td>같은 비율 200명</td><td>만족 150 · 불만 50</td><td>0.745, 구간 0.68 ~ 0.80</td><td>증거가 많을수록 좁아짐</td></tr>
<tr><td>나이브 베이즈 (영어 리뷰 24문장)</td><td>단어 개수</td><td>fresh fish… 긍정 0.94 · not fresh → 긍정 0.66 (틀림)</td><td>순서를 모름</td></tr>
<tr><td>다음 단어 확률 (바이그램)</td><td>붙은 두 단어</td><td>is → fresh <b>0.75</b> · cheap 0.25</td><td>언어 모델의 씨앗</td></tr></tbody></table></div>
<div class="cards"><div><b>오늘의 세 줄</b>① 사후 = 사전 × 증거 — 사전을 빼면 속는다 ② 믿음은 덧셈으로 고치고, 증거가 쌓이면 좁아진다 ③ 단어를 세면 문장도 계산되지만, 순서를 봐야 뜻을 안다</div><div><b>12 · 13 · 14층 한 줄씩</b>정답 없이 묶기(비지도) · 점수로 배우기(강화) · 증거로 믿음 고치기(베이지안)</div></div>''',
outro=[('doc','verdict','오늘의 세 줄: ① 사후 = 사전 × 증거 ② 믿음은 덧셈으로 고치고 증거가 쌓이면 좁아진다 ③ 단어 순서까지 봐야 뜻을 안다.'),
       ('robo','blush','90%라고 자신 있게 말했는데… “울렸을 때”와 “상했을 때”를 바꿔 읽었네.'),
       ('fly','coffee','not 하나에 무너지는 모델을 보니까, 대화형 AI가 앞말을 수천 개 보는 이유를 알겠어.'),
       ('moa','sparkle','손님 20명이랑 200명 곡선 폭 차이가 제일 기억에 남아요. 리뷰 개수 꼭 같이 볼게요!'),
       ('asst','proud','“is 다음엔 fresh 0.75” — 세는 것만으로 문장이 이어지는 게 신기했어요.')],
next_note='<p class="recap"><b>다음 층 —</b> 15층 점검실에서는 1층부터 14층까지의 모델을 한 표로 모아 최종 프로젝트로 정리합니다.</p>',
gloss={'베이즈 정리':('베이즈 정리','용어','사후 확률 = 사전 확률 × 증거의 무게 ÷ 증거 전체 확률. 새 증거로 믿음을 고치는 계산.','bayes-theorem','lv1'),
 '사전 확률':('사전 확률','용어','증거를 보기 전의 믿음. 예: 시장 물고기 중 상한 비율 10%.','prior','lv1'),
 '사후 확률':('사후 확률','용어','증거를 본 뒤 고친 믿음. 예: 검사기가 울렸을 때 상했을 확률 33%.','posterior','lv1'),
 '오경보율':('오경보율','용어','아닌데 맞다고 울리는 비율. 멀쩡한 물고기 앞에서 검사기가 울리는 비율.','false-positive-rate','lv1'),
 '조건부 확률':('조건부 확률','용어','어떤 일을 알았을 때 다른 일이 일어날 확률. P(A | B).','conditional-probability','lv1'),
 '베타 분포':('베타 분포','용어','0 ~ 1 사이 비율에 대한 믿음의 모양. Beta(a, b)에 만족 수와 불만 수를 더하면 갱신된다.','beta-distribution','lv2'),
 '95% 구간':('95% 구간','용어','믿음의 95%가 들어가는 범위. 좁을수록 확신이 크다.','credible-interval','lv2'),
 '단어 주머니':('단어 주머니','용어','Bag of Words. 문장에서 순서를 버리고 단어별 개수만 센 숫자 줄.','bag-of-words','lv3'),
 '나이브 베이즈':('나이브 베이즈','용어','단어끼리 상관없다고 가정하고, 단어마다의 증거를 곱해 범주(긍정·부정)를 고르는 모델.','naive-bayes','lv3'),
 'CountVectorizer':('CountVectorizer','용어','scikit-learn에서 문장을 단어 개수 표로 바꾸는 도구.','countvectorizer','lv3'),
 '바이그램':('바이그램','용어','붙어 나온 두 단어 묶음. 앞 단어 하나를 보고 다음 단어를 세는 데 쓴다.','bigram','lv4'),
 '언어 모델':('언어 모델','용어','지금까지의 단어 다음에 올 단어의 확률을 계산하는 모델. 대화형 AI의 바탕.','language-model','lv4')},
facts=[('F01','상한 비율 10% · 탐지율 90% · 오경보율 20% → 울렸을 때 상했을 확률 90 ÷ 270 = 0.33','설명용 가정','deck1214','lv1','1,000마리 표 계산'),
       ('F02','사전 Beta(2, 2) + 만족 15 · 불만 5 → Beta(17, 7): 평균 0.708, 95% 구간 0.516 ~ 0.868 / 200명(150 · 50): 평균 0.745, 0.68 ~ 0.80','재현 확인','deck1214','lv2','scipy.stats.beta'),
       ('F03','영어 리뷰 24문장 MultinomialNB(단어 77개): fresh fish and friendly staff 긍정 0.94 · expensive and smelled bad 부정 0.93 · small portions but tasty 긍정 0.67','재현 확인','deck1214','lv3','scikit-learn 1.9.1'),
       ('F04','같은 모델이 the fish was not fresh → 긍정 0.66, not bad, quite fresh → 부정 0.80 (둘 다 틀림), 바이그램(ngram_range=(1, 2))도 0.75 · 0.80으로 틀림','재현 확인','deck1214','lv3','scikit-learn 1.9.1'),
       ('F05','네 문장에서 is 다음 단어: fresh 3 · cheap 1 → 0.75 · 0.25','재현 확인','deck1214','lv4','collections.Counter'),
       ('F06','영어 리뷰 24문장은 실제 가게 리뷰가 아닌 수업용 예시','문헌 사실','deck1214','lv3','강의 슬라이드 표기')],
refs=[dict(id='deck1214',title='12~14층 통합 실습 — 비지도 학습 · 강화학습 · 베이지안과 언어 모델 (강의 슬라이드, 한국어 · 中文)',by='안상선',issued={'date-parts':[[2026,12,3]]},URL='https://github.com/adminmrobo/python_machine_learning_lab/tree/main/slides'),
      dict(id='sklearn',title='scikit-learn: CountVectorizer, MultinomialNB',by='scikit-learn developers',URL='https://scikit-learn.org/stable/'),
      dict(id='jm',title='Speech and Language Processing (3rd ed. draft) — N-gram Language Models · Naive Bayes',by='Daniel Jurafsky, James H. Martin',URL='https://web.stanford.edu/~jurafsky/slp3/'),
      dict(id='syllabus',title='강의계획서 — 파이썬머신러닝 (EB24220-02)',by='안상선')],
models=['냄새 검사기의 비율(10% · 90% · 20%)은 설명용 가정입니다.','영어 리뷰 24문장은 수업용 예시이며, 나이브 베이즈 위젯은 그 24문장으로 학습한 실제 모델의 단어 확률(log)을 그대로 씁니다.','베타 분포 위젯은 브라우저에서 수치 적분으로 95% 구간을 구하므로 scipy 값과 소수 셋째 자리가 조금 다를 수 있습니다.'],
js=r'''
var L=LAB,$=L.$,D=__D14__,FF=function(){return getComputedStyle(document.body).fontFamily;};
function pct(v){return Math.round(v*100)+'%';}
/* 1 — 베이즈 정리 */
function bDraw(){var pr=+$('#bPr').value/100,se=+$('#bSe').value/100,fp=+$('#bFp').value/100;$('#bPrV').textContent=pct(pr);$('#bSeV').textContent=pct(se);$('#bFpV').textContent=pct(fp);
 var bad=1000*pr,ok=1000-bad,rb=bad*se,ro=ok*fp,post=rb/(rb+ro),f=function(v){return Math.round(v).toLocaleString('ko-KR');};
 $('#bT').innerHTML='<thead><tr><th>1,000마리</th><th>검사기 울림</th><th>안 울림</th><th>합</th></tr></thead><tbody><tr><td>상함 ('+pct(pr)+')</td><td><b style="color:#c9302c">'+f(rb)+'</b></td><td>'+f(bad-rb)+'</td><td>'+f(bad)+'</td></tr><tr><td>멀쩡 ('+pct(1-pr)+')</td><td><b style="color:#a35c00">'+f(ro)+'</b></td><td>'+f(ok-ro)+'</td><td>'+f(ok)+'</td></tr><tr><td>합</td><td>'+f(rb+ro)+'</td><td>'+f(1000-rb-ro)+'</td><td>1,000</td></tr></tbody>';
 $('#bOut').innerHTML='울린 '+f(rb+ro)+'마리 중 진짜 상한 것 '+f(rb)+'마리 → 울렸을 때 상했을 확률 <b>'+(post*100).toFixed(1)+'%</b> (검사기 탐지율은 '+pct(se)+')'+(post<0.5?' — 울려도 헛울림이 더 많습니다.':' — 울리면 상했을 가능성이 큽니다.');}
['#bPr','#bSe','#bFp'].forEach(function(id){$(id).oninput=bDraw;});bDraw();
/* 2 — 베타 분포 */
function lgam(x){var c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,0.1208650973866179e-2,-0.5395239384953e-5],y=x,t=x+5.5;t-=(x+.5)*Math.log(t);var s=1.000000000190015;for(var j=0;j<6;j++)s+=c[j]/++y;return -t+Math.log(2.5066282746310005*s/x);}
function bpdf(x,a,b){if(x<=0||x>=1)return 0;return Math.exp((a-1)*Math.log(x)+(b-1)*Math.log(1-x)+lgam(a+b)-lgam(a)-lgam(b));}
function btDraw(){var lk=+$('#lkR').value,dk=+$('#dkR').value;$('#lkV').textContent=lk;$('#dkV').textContent=dk;var a=2+lk,b=2+dk,cv=$('#btCv');if(!cv)return;var F=L.fit(cv),c=F.c,W=F.W,H=F.H;c.clearRect(0,0,W,H);c.font='12px '+FF();
 var N=800,xs=[],ys=[],y0=[],mx=0,cum=[],s=0;for(var i=1;i<N;i++){var x=i/N,v=bpdf(x,a,b);xs.push(x);ys.push(v);y0.push(bpdf(x,2,2));s+=v/N;cum.push(s);if(v>mx)mx=v;}
 var lo=0,hi=0;for(i=0;i<cum.length;i++){if(!lo&&cum[i]/s>=0.025)lo=xs[i];if(!hi&&cum[i]/s>=0.975)hi=xs[i];}
 mx=Math.max(mx,1.6);var X=function(v){return 40+v*(W-56);},Y=function(v){return H-26-v/mx*(H-46);};
 c.strokeStyle='#9aa5b1';c.beginPath();c.moveTo(40,H-26);c.lineTo(W-14,H-26);c.stroke();[0,.25,.5,.75,1].forEach(function(t){c.fillStyle='#5b6874';c.textAlign='center';c.fillText(t,X(t),H-10);});
 c.fillStyle='rgba(2,128,144,.16)';c.beginPath();c.moveTo(X(lo),Y(0));for(i=0;i<xs.length;i++)if(xs[i]>=lo&&xs[i]<=hi)c.lineTo(X(xs[i]),Y(ys[i]));c.lineTo(X(hi),Y(0));c.fill();
 c.setLineDash([5,4]);c.strokeStyle='#9aa5b1';c.lineWidth=2;c.beginPath();for(i=0;i<xs.length;i++)i?c.lineTo(X(xs[i]),Y(y0[i])):c.moveTo(X(xs[i]),Y(y0[i]));c.stroke();c.setLineDash([]);
 c.strokeStyle='#028090';c.lineWidth=3;c.beginPath();for(i=0;i<xs.length;i++)i?c.lineTo(X(xs[i]),Y(ys[i])):c.moveTo(X(xs[i]),Y(ys[i]));c.stroke();c.lineWidth=1;
 c.textAlign='left';c.fillStyle='#8a96a3';c.fillText('- - 처음 믿음 Beta(2, 2)',46,16);c.fillStyle='#028090';c.fillText('— 지금 믿음 Beta('+a+', '+b+')',46,32);c.textAlign='right';c.fillStyle='#5b6874';c.fillText('만족 비율 →',W-14,H-30);
 $('#btOut').innerHTML='손님 '+(lk+dk)+'명 (만족 '+lk+' · 불만 '+dk+') → 믿음 평균 <b>'+(a/(a+b)).toFixed(3)+'</b>, 95% 구간 <b>'+lo.toFixed(3)+' ~ '+hi.toFixed(3)+'</b> (폭 '+(hi-lo).toFixed(2)+')'+(lk+dk===0?' — 증거가 없으면 처음 믿음 그대로입니다.':'');}
$('#lkR').oninput=btDraw;$('#dkR').oninput=btDraw;$('#bt20').onclick=function(){$('#lkR').value=15;$('#dkR').value=5;btDraw();};$('#bt200').onclick=function(){$('#lkR').value=150;$('#dkR').value=50;btDraw();};btDraw();window.addEventListener('resize',btDraw);
/* 3 — 나이브 베이즈 (실제 학습 모델의 log 확률) */
var VI={};D.voc.forEach(function(w,i){VI[w]=i;});var NEG=D.cls.indexOf('negative'),POS=D.cls.indexOf('positive');
var PRE=['fresh fish and friendly staff','expensive and smelled bad','small portions but tasty','the fish was not fresh','not bad, quite fresh'];
$('#nbPre').innerHTML=PRE.map(function(t,i){return '<button type="button" class="bt" data-p="'+i+'">'+t+'</button>';}).join('');
function tok(s){return (s.toLowerCase().match(/\b\w\w+\b/g)||[]);}
function nbRun(){var s=$('#nbIn').value,ws=tok(s),lp=[D.prior[0],D.prior[1]],rows=[];
 ws.forEach(function(w){if(VI[w]===undefined){rows.push([w,null]);return;}var i=VI[w];lp[0]+=D.lp[0][i];lp[1]+=D.lp[1][i];rows.push([w,D.lp[POS][i]-D.lp[NEG][i]]);});
 var m=Math.max(lp[0],lp[1]),e0=Math.exp(lp[0]-m),e1=Math.exp(lp[1]-m),pp=(POS===1?e1:e0)/(e0+e1);
 var cv=$('#nbCv');if(!cv)return;var F=L.fit(cv),c=F.c,W=F.W,H=F.H;c.clearRect(0,0,W,H);c.font='13px '+FF();var mid=W/2,sc=(W/2-90)/2.2,rh=Math.min(28,(H-30)/Math.max(rows.length,1));
 c.strokeStyle='#9aa5b1';c.beginPath();c.moveTo(mid,8);c.lineTo(mid,H-20);c.stroke();c.fillStyle='#a35c00';c.textAlign='left';c.fillText('← 부정 쪽 증거',8,H-6);c.fillStyle='#028090';c.textAlign='right';c.fillText('긍정 쪽 증거 →',W-8,H-6);
 rows.forEach(function(r,i){var y=10+i*rh;c.textAlign='center';if(r[1]===null){c.fillStyle='#c9d1d9';c.fillRect(mid-30,y+3,60,rh-8);c.fillStyle='#5b6874';c.fillText(r[0]+' (모름)',mid,y+rh/2+3);return;}
  var v=Math.max(-2.2,Math.min(2.2,r[1])),w=v*sc;c.fillStyle=v>=0?'#028090':'#e8833a';c.fillRect(v>=0?mid:mid+w,y+3,Math.abs(w),rh-8);c.fillStyle='#16212b';c.textAlign=v>=0?'right':'left';c.fillText(r[0],v>=0?mid-6:mid+6,y+rh/2+4);});
 $('#nbOut').innerHTML='“'+s.replace(/[<>&]/g,'')+'” → 긍정 <b>'+pp.toFixed(2)+'</b> · 부정 <b>'+(1-pp).toFixed(2)+'</b> → 판정: <b>'+(pp>=0.5?'긍정':'부정')+'</b>'+(/\bnot\b/i.test(s)?' — not이 들어 있지만, 모델은 not이 무엇을 꾸미는지 모릅니다.':'');}
$('#nbGo').onclick=nbRun;$('#nbIn').onkeydown=function(e){if(e.key==='Enter')nbRun();};
[].forEach.call(document.querySelectorAll('#nbPre .bt'),function(b){b.onclick=function(){$('#nbIn').value=PRE[+b.dataset.p];nbRun();};});nbRun();window.addEventListener('resize',nbRun);
/* 4 — 다음 단어 확률 */
var CP={a:D.bitext.split(' '),b:D.corpus.split(' ')},cp='a',cur='is',ext='';
function nexts(w){var t=CP[cp],m={},n=0;for(var i=0;i<t.length-1;i++)if(t[i]===w){m[t[i+1]]=(m[t[i+1]]||0)+1;n++;}return Object.keys(m).map(function(k){return [k,m[k]/n,m[k]];}).sort(function(x,y){return y[1]-x[1]||(x[0]<y[0]?-1:1);});}
function words(){var t=CP[cp],m={};t.forEach(function(w){if(w!=='.'&&w!==',')m[w]=(m[w]||0)+1;});return Object.keys(m).sort(function(x,y){return m[y]-m[x]||(x<y?-1:1);}).slice(0,14);}
function wdBtns(){$('#wdB').innerHTML='<span style="font-size:14px;color:#5b6874">앞 단어:</span>'+words().map(function(w){return '<button type="button" class="bt'+(w===cur?' primary':'')+'" data-w="'+w+'">'+w+'</button>';}).join('');
 [].forEach.call(document.querySelectorAll('#wdB .bt'),function(b){b.onclick=function(){cur=b.dataset.w;wdBtns();bgDraw('');};});}
function bgDraw(extra){if(extra!==undefined)ext=extra;extra=ext;var cv=$('#bgCv');if(!cv)return;var F=L.fit(cv),c=F.c,W=F.W,H=F.H;c.clearRect(0,0,W,H);c.font='13px '+FF();var nx=nexts(cur).slice(0,8),bw=(W-40)/Math.max(nx.length,1);
 nx.forEach(function(r,i){var h=r[1]*(H-56),x=20+i*bw;c.fillStyle=i===0?'#1e55c8':'#c9d7f2';c.fillRect(x+bw*.15,H-30-h,bw*.7,h);c.fillStyle='#16212b';c.textAlign='center';c.fillText(r[1].toFixed(2),x+bw/2,H-34-h);c.fillText(r[0],x+bw/2,H-12);});
 c.textAlign='left';c.fillStyle='#5b6874';c.fillText('“'+cur+'” 다음에 온 단어 (비율)',20,16);
 $('#bgOut').innerHTML=(extra?extra+'<br>':'')+'“'+cur+'” 다음: '+nx.map(function(r){return r[0]+' '+r[1].toFixed(2)+' ('+r[2]+'번)';}).join(' · ');}
function gen(){var w='the',out=['the'];for(var k=0;k<14;k++){var nx=nexts(w);if(!nx.length)break;w=nx[0][0];out.push(w);if(w==='.')break;}cur='the';wdBtns();bgDraw('이어 쓰기 (매번 가장 확률 높은 단어): <b>'+out.join(' ')+'</b>');}
function cpSet(k){cp=k;cur=k==='a'?'is':'the';$('#cpA').classList.toggle('primary',k==='a');$('#cpB').classList.toggle('primary',k==='b');$('#cpA').setAttribute('aria-pressed',k==='a');$('#cpB').setAttribute('aria-pressed',k==='b');wdBtns();bgDraw('');}
$('#cpA').onclick=function(){cpSet('a');};$('#cpB').onclick=function(){cpSet('b');};$('#genB').onclick=gen;cpSet('a');window.addEventListener('resize',function(){bgDraw();});
'''
)
PAGE['js'] = PAGE['js'].replace('__D14__', json.dumps(_D, ensure_ascii=False, separators=(',', ':')))

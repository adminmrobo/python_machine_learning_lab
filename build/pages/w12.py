# 12층 — 정답 없이 무리 찾기: 비지도 학습 · 거리와 표준화 · K-Means · k 고르기 · PCA
# 원고: 「12~14층 통합 실습」 강의 슬라이드 PART 1 (2026-12-03). 숫자는 data/fishmarket_practice.csv(무게 0g 1마리 제외 158마리)로 직접 실행한 값.
import json, os
_D = json.load(open(os.path.join(os.path.dirname(__file__), 'w12_data.json'), encoding='utf-8'))
PAGE = dict(
num='12', slug='unsupervised_kmeans_pca', kind='lecture', short='12층', prereq=['04', '11'],
title='정답 없이 무리 찾기 — 비지도 학습', title_en='Finding groups without answers: unsupervised learning, K-Means and PCA',
subtitle='거리와 표준화 · K-Means 군집 · k 고르기 · PCA(주성분 분석)',
toc='정답 열을 가린 물고기 기록에서 무리를 찾고, 숫자 여섯 개를 두 개로 줄이기',
kicker='파이썬 머신러닝 · 12층 · 12주차 · 비지도 학습 모형',
question='“품종 열을 가리면, 기계는 물고기를 어떻게 나눌까?” — 정답이 없으면 무엇으로 묶을지는 사람이 정한다.',
desc='파이썬 머신러닝 12주차: 품종을 가린 Fish Market 물고기 158마리로 비지도 학습을 배운다. 거리와 표준화, K-Means의 다섯 단계, 크기와 모양 중 무엇으로 묶을지, 엘보와 실루엣으로 k 고르기, PCA로 숫자 여섯 개를 두 개로 줄이기, 생성형 AI + Colab 실습까지.',
cover_alt='12층 무리 찾기 연구실. 이름표를 뗀 물고기들이 바닥의 세 원 안으로 모이고, 원 가운데 깃발(중심)이 조금씩 옮겨지며, 벽 화면에는 비스듬한 막대 모양으로 늘어선 점들이 보이는 픽셀 그림',
cover_cast=(('sia', 'think'), ('asst', 'shock'), ('doc', 'board'), ('robo', 'coin'), ('fly', 'clip')),
intro='<p>11층까지는 언제나 <b>정답 열</b>(품종, 무게)이 있었습니다. 오늘은 그 열을 가립니다. 실제로 잰 물고기 158마리의 길이·높이·두께·무게만 남기고 묻습니다. <b>“비슷한 것끼리 모으면 어떻게 나뉠까?”</b> 다섯 곳을 들릅니다. ① 정답 없는 문제와 <b>거리·표준화</b> ② <b>K-Means</b>가 한 라운드씩 자리 잡는 모습 ③ <b>크기로 묶을까, 모양으로 묶을까</b> ④ 몇 무리로 나눌지 — <b>엘보와 실루엣</b> ⑤ 숫자 여섯 개를 두 개로 — <b>PCA</b>. 마지막에는 생성형 AI에게 물어 Colab에서 직접 돌립니다.</p>',
first3=('정답이 없는 데이터에서 <b>비슷한 것끼리의 무리</b>를 찾고(K-Means), <b>많은 숫자를 몇 개로 줄여</b>(PCA) 한눈에 봅니다.',
        '무리는 넣은 숫자가 결정합니다. 크기만 넣으면 크기로, 모양을 넣으면 모양으로 나뉩니다 — <b>무엇으로 묶을지는 사람이 정합니다.</b>',
        '고객을 구매 습관으로 묶기, 상품을 비슷한 것끼리 진열하기, 설문 문항 수십 개를 몇 가지 성향으로 줄이기가 모두 같은 일입니다.'),
abbr=[('K-Means','K개의 중심(평균, mean)을 두고 가까운 것끼리 묶는 방법'),('k','몇 무리로 나눌지 — 사람이 정하는 숫자'),('PCA','Principal Component Analysis, 주성분 분석'),('PC1 · PC2','첫 번째 · 두 번째 주성분(새 축)'),('ARI','Adjusted Rand Index. 두 나누기가 얼마나 같은지(1 = 완전히 같음, 0 = 우연 수준)'),('inertia','무리 안 흩어진 정도의 합 (작을수록 촘촘)')],
kpis=[('158마리 · 6개 숫자','품종 열을 가린 Fish Market 데이터'),('30 · 66 · 62','K-Means(k = 3)가 나눈 세 무리'),('0.14 → 0.59','품종과의 일치도(ARI) — 크기로 → 모양으로'),('96%','PCA 두 축이 담은 정보 (87.8% + 8.5%)')],
kpi_note='모든 숫자는 data/fishmarket_practice.csv(무게 0g 1마리 제외 158마리)를 표준화해 이 페이지를 만들 때 직접 실행한 값입니다(scikit-learn, random_state=42).',
hero_talk=[
 ('asst','shock','박사님, 이번 데이터는 품종 열을 가렸어요. 정답이 없는데 기계가 뭘 배워요?'),
 ('doc','board','비슷한 것끼리 모으는 법을 배웁니다. 정답 대신 “거리”를 봐요.'),
 ('robo','coin','무게가 제일 큰 숫자니까 무게로 묶으면 되겠네!'),
 ('fly','clip','그럼 단위 큰 숫자가 다 이기잖아. 무엇으로 묶을지부터 정해야지.')],
recap='4층: 두 점 사이의 거리로 “가까운 이웃”을 찾았고, 단위가 다르면 표준화로 같은 잣대를 맞췄다. 11층: 같은 물고기 158마리로 무게를 맞혔다 — 이번에는 정답(품종·무게)을 가리고 시작한다.',
links=[('12~14층 통합 실습 슬라이드 (한국어 · 中文)','https://github.com/adminmrobo/python_machine_learning_lab/tree/main/slides','PART 1 비지도 학습 — 생성 AI + Colab으로 복사·붙여넣기 실습 (실습 1-1 ~ 1-4)'),
       ('실습 데이터 fishmarket_practice.csv','../data/fishmarket_practice.csv','159마리 · 품종 · 길이 세 가지 · 높이 · 두께 · 무게')],
why=[('정답 없는 데이터가 더 많다','현실의 기록 대부분에는 “정답 열”이 없습니다. 고객 명단, 센서 기록, 설문 응답… 그래도 비슷한 것끼리는 모입니다.'),
     ('무엇으로 묶을지 정하기','넣은 숫자가 무리를 결정합니다. 오늘은 같은 물고기를 “크기”와 “모양”으로 따로 묶어 봅니다.'),
     ('많은 숫자를 한눈에','숫자가 여섯 개면 그림을 그릴 수 없습니다. 정보를 거의 잃지 않고 두 개로 줄이는 법이 PCA입니다.')],
bigpicture='<div class="flow"><span class="chip">① 정답 가리기 · 거리와 표준화</span><span class="arr">→</span><span class="chip">② K-Means 다섯 단계</span><span class="arr">→</span><span class="chip">③ 크기 vs 모양</span><span class="arr">→</span><span class="chip">④ k 고르기</span><span class="arr">→</span><span class="chip">⑤ PCA 두 축</span><span class="arr">→</span><span class="chip">실습: 생성 AI + Colab</span></div>',
steps=[
dict(id='lv1', short='정답 가리기', title='정답 열을 가리면 — 거리로 묶기 전에 잣대부터 맞춘다', concept='비지도 학습과 표준화', en='unsupervised learning and standardization', cid='lab:concept/unsupervised-learning',
 tag='방법: 지도 vs 비지도 · 유클리드 거리 · StandardScaler', analogy='소그룹 번호 없는 반 명단', sim='표준화 전후 K-Means 무리',
 scenes=[('토론','두 팀','사회: 박사')],
 situation='시장 주인이 이번에는 품종을 적지 않은 기록장을 줍니다. “비슷한 물고기끼리 상자에 나눠 담고 싶은데, 몇 가지로 나뉠까?” 정답이 없으니 맞았는지 채점할 수 없습니다. 기계가 할 수 있는 일은 <b>가까운 것끼리 모으기</b>뿐입니다. 그런데 “가깝다”는 무엇으로 재야 할까요?',
 why=dict(problem='정답 없이 비슷한 물고기끼리 무리를 만들고 싶습니다.', limit='11층까지의 모델은 정답(무게)과 비교하며 배웠습니다. 정답이 없으면 그 방식이 통하지 않습니다.', solution='물고기 두 마리 사이의 <b>거리</b>(숫자 여섯 개의 차이를 모은 값)로 비슷함을 잽니다. 그 전에 <b>표준화</b>로 모든 열을 같은 잣대에 맞춥니다 — (값 − 평균) ÷ 표준편차.', easy='소그룹 번호가 없는 반 명단을 받으면, 키·사는 동네·좋아하는 과목 같은 기준을 먼저 정해야 모둠을 나눌 수 있습니다.'),
 math=dict(q='거리를 그냥 재면 왜 무게가 다 이겨요?', school='두 점 사이의 거리(피타고라스). 차이를 제곱해 더하므로, 차이가 큰 열이 거리를 거의 혼자 정합니다.',
   eq='거리 = √[(무게 차)² + (길이 차)² + … + (두께 차)²] · 표준화 = (값 − 평균) ÷ 표준편차', rows=[('무게 차','몇백 g — 제곱하면 수만'),('두께 차','몇 cm — 제곱해도 수십'),('표준화 뒤','모든 열이 “평균 0, 크기 1 안팎” — 같은 무게로 거리에 들어감'),('StandardScaler','이 계산을 한 줄로 해 주는 도구')],
   calc='도미 242g · 두께 4.0cm와 농어 110g · 두께 2.4cm: 무게 차 132² = <b>17,424</b>, 두께 차 1.6² = <b>2.56</b>. 표준화 전 거리는 사실상 무게 차입니다. 실제로 표준화 없이 K-Means를 돌리면 세 무리가 <b>무게 띠</b>(평균 150 · 587 · 1,037g)로만 갈립니다.',
   comment='제곱하니까 큰 숫자가 더 커지는 거네요! 그래서 잣대를 먼저 맞추는 거군요.'),
 pair=(('일상으로 치면','키(cm)와 몸무게(kg)와 시력(0.1~2.0)으로 비슷한 친구를 찾으면 키 차이만 보입니다. 시력 0.5 차이는 숫자로는 너무 작으니까요.'),
       ('연구소에서는','표준화 없이 묶으면 무리 크기가 <b>93 · 40 · 25마리</b>, 품종과의 일치도(ARI) 0.09. 표준화하면 <b>30 · 66 · 62마리</b>, 일치도 0.14 — 여섯 숫자가 함께 거리에 들어갑니다.')),
 talk=[('doc','judge','토론: 정답이 없으면 어떤 무리가 “맞은” 무리인가요?'),
       ('robo','happy','무리가 깔끔하게 갈리면 맞은 거지!'),
       ('fly','arms','깔끔한 건 넣은 숫자 기준으로 깔끔한 거야. 아래 버튼을 눌러 봐. 표준화 하나로 무리가 완전히 바뀌어.'),
       ('sia','explain','그래서 비지도 학습에서는 “맞았나?” 대신 “쓸모 있나?”를 사람이 판단해요.')],
 panel='<div class="ctrl"><button type="button" class="bt" id="sRaw" aria-pressed="false">표준화 전</button><button type="button" class="bt primary" id="sStd" aria-pressed="true">표준화 후</button></div><canvas class="cv" id="stdCv" style="height:250px"></canvas><div class="insight" id="stdOut"></div>',
 panel_title='직접 해 보기 — 표준화 전과 후, K-Means(k = 3)가 나눈 무리 (실제 158마리)',
 explain='<p>① 가로는 무게(g), 세로는 두께(cm)입니다. 계산은 숫자 여섯 개로 하고, 그림은 두 개만 그렸습니다. ② “표준화 전”은 무리 경계가 거의 세로선입니다 — 무게만 보고 나눴다는 뜻입니다. ③ “표준화 후”는 두께와 길이도 함께 보지만 여전히 <b>크기</b>로 나뉩니다. 넣은 여섯 숫자가 모두 크기를 재는 숫자이기 때문입니다 — 3단계에서 다시 봅니다.</p>',
 interp='고객 무리를 나눌 때 “구매 금액(만 원)”과 “방문 횟수(회)”를 그대로 넣으면 금액만 보고 나뉩니다. 무리를 보고서에 쓰기 전에 표준화했는지부터 확인합니다.',
 limit='잣대를 맞췄습니다. 이제 기계가 실제로 무리를 어떻게 만드는지, 한 라운드씩 따라가 봅니다.', limit_label='무리를 만드는 방법은 아직',
 code=[('df = df[df["Weight"] > 0]','무게 0g인 잘못된 기록 빼기'),('X = df[["Weight", "Length1", "Length2", "Length3", "Height", "Width"]]','품종 열은 가리고 숫자 여섯 개만'),('X_std = StandardScaler().fit_transform(X)','표준화 — 평균 0, 크기 1 안팎'),('KMeans(n_clusters=3, n_init=10, random_state=42)','세 무리로 나누기')],
 check=dict(title='여기까지 됐나요?', items=['지도 학습은 정답과 비교하며 배우고, 비지도 학습은 정답 없이 구조를 찾는다','거리를 재기 전에 표준화하지 않으면 단위가 큰 열이 거리를 독차지한다','비지도 학습의 결과는 “맞았나”가 아니라 “쓸모 있나”로 사람이 판단한다'], ask='표준화를 중학생도 알아듣게 예시 하나로 설명해 줘.'),
 quiz=[dict(q='비지도 학습의 데이터에 없는 것은?',o=['숫자 열','정답 열','행(기록)','결측값 확인'],a=1,why='비지도 학습은 정답(레이블) 열 없이 숫자들 사이의 구조만으로 배웁니다.'),
       dict(q='무게 차 132g, 두께 차 1.6cm를 제곱해 더하면 무게 쪽 몫은 대략 몇 %? (계산)',o=['약 50%','약 90%','약 99.99%','약 1%'],a=2,why='17,424 ÷ (17,424 + 2.56) ≈ 0.9999. 표준화 없이는 거리 = 무게 차입니다.')]),
dict(id='lv2', short='K-Means', title='K-Means — 중심을 놓고, 줄 세우고, 중심을 옮기고, 반복한다', concept='K-Means 군집', en='k-means clustering', cid='lab:concept/k-means',
 tag='방법: 중심 k개 · 가장 가까운 중심에 배정 · 무리 평균으로 이동', analogy='운동장의 깃발 세 개', sim='K-Means 한 라운드씩',
 scenes=[('개인발표','초파리팀','발표: 시아')],
 situation='체육 시간, 운동장에 깃발 세 개를 아무 데나 꽂고 “가장 가까운 깃발로 모여!” 합니다. 모인 뒤 깃발을 각 무리의 한가운데로 옮기면, 경계에 있던 몇 명은 다른 깃발이 더 가까워집니다. 다시 모이고, 다시 옮기고… 언제 끝날까요?',
 why=dict(problem='158마리를 k개의 무리로, 무리 안은 촘촘하게 나누고 싶습니다.', limit='모든 나누는 방법을 다 시험하기에는 경우의 수가 너무 많습니다(158마리를 3무리로 나누는 방법은 수십 자릿수).', solution='<b>K-Means</b>: ① k를 정한다 ② 중심 k개를 아무 데나 놓는다 ③ 물고기마다 가장 가까운 중심에 줄을 선다 ④ 중심을 그 무리의 평균 자리로 옮긴다 ⑤ 다시 ③으로 — 줄이 더는 바뀌지 않으면 끝.', easy='깃발로 모이고, 깃발을 가운데로 옮기고, 다시 모이기를 반복하면 몇 번 만에 자리가 잡힙니다.'),
 math=dict(q='“중심을 평균 자리로 옮긴다”는 게 숫자로 뭐예요?', school='평균. 무리에 속한 물고기들의 숫자 여섯 개를 열마다 평균 낸 점이 새 중심입니다.',
   eq='새 중심 = (무리 안 물고기들의 값 합) ÷ (무리 안 마리 수) · 배정 = 거리가 가장 짧은 중심', rows=[('중심(centroid)','무리의 대표 점 — 그림의 ✕'),('배정','물고기마다 가장 가까운 중심의 색을 받음'),('수렴','다시 배정해도 색이 바뀌지 않는 상태'),('n_init=10','시작 위치를 10번 바꿔 가장 촘촘한 결과를 고름')],
   calc='이 페이지의 시작 위치에서 줄을 다시 설 때 색이 바뀐 물고기 수: <b>24 → 11 → 6 → 1 → 1 → 0</b>. 일곱 번째 줄 세우기에서 아무도 안 바뀌어 끝났고, 결과는 <b>30 · 66 · 62마리</b> — scikit-learn이 n_init=10으로 찾은 답과 같습니다.',
   comment='처음엔 24마리나 옮겨 갔는데, 금방 잠잠해지네요!'),
 pair=(('일상으로 치면','택배 회사가 도시에 물류 창고 세 곳을 지을 때, 배송지들의 한가운데로 창고 위치를 옮겨 가며 정합니다. 창고마다 맡는 동네가 바뀌면 다시 옮깁니다.'),
       ('연구소에서는','표준화한 158마리를 k = 3으로 묶으면 평균 <b>39g · 213g · 775g</b>의 세 무리가 생깁니다. 빙어 14마리는 모두 가장 작은 무리에 들어갑니다 — 빙어여서가 아니라 가장 작아서입니다.')),
 talk=[('sia','explain','제가 직접 돌려 봤어요. 버튼으로 한 단계씩 넘기면, 중심(✕)이 움직일 때마다 경계에 있던 물고기 색이 바뀌어요.'),
       ('robo','wow','그럼 중심을 처음에 잘 놓으면 한 번에 끝나?'),
       ('fly','point','시작 위치가 나쁘면 이상한 답에서 멈추기도 해. 그래서 n_init=10으로 열 번 다시 시작해 가장 촘촘한 걸 고르는 거야.'),
       ('doc','front','그리고 k는 기계가 정해 주지 않습니다. 사람이 정합니다. 4단계에서 고르는 법을 봅니다.')],
 panel='<div class="ctrl"><button type="button" class="bt" id="kmReset">처음으로</button><button type="button" class="bt primary" id="kmNext">한 단계 ▶</button><button type="button" class="bt" id="kmEnd">끝까지</button></div><canvas class="cv" id="kmCv" style="height:260px"></canvas><div class="insight" id="kmOut" aria-live="polite"></div>',
 panel_title='직접 해 보기 — K-Means를 한 단계씩 (숫자 여섯 개로 계산, 그림은 PCA 두 축 위)',
 explain='<p>① 그림의 가로·세로는 5단계에서 만들 PCA 두 축입니다 — 여섯 숫자를 한 장에 그리려고 빌려 썼습니다. ② 큰 ✕가 중심입니다. “줄 세우기”에서는 색이, “중심 옮기기”에서는 ✕가 움직입니다. ③ 바뀐 물고기 수가 0이 되면 끝납니다. ④ 무리 번호(색)는 이름이 아닙니다 — 무리의 정체는 평균값과 3단계의 표로 사람이 확인합니다.</p>',
 interp='배송 창고·매장 위치 정하기, 비슷한 고객 묶기에 그대로 씁니다. 결과를 보고할 때는 “무리 2 = 큰 물고기(평균 775g, 체장 39cm)”처럼 숫자로 정체를 밝힙니다.',
 limit='무리가 생겼습니다. 그런데 이 무리는 품종과 맞을까요? 넣은 숫자가 모두 “크기”였다는 점을 떠올려 봅니다.', limit_label='무리의 정체는 아직',
 code=[('km = KMeans(n_clusters=3, n_init=10, random_state=42)','중심 3개, 시작 위치 10번 시도'),('df["cluster"] = km.fit_predict(X_std)','무리 번호 붙이기'),('df["cluster"].value_counts()','무리별 마리 수 (30 · 66 · 62)'),('pd.crosstab(df["Species"], df["cluster"])','가렸던 품종과 비교하는 표')],
 quiz=[dict(q='K-Means가 끝나는 때는?',o=['중심이 정확히 원점에 오면','다시 줄을 세워도 바뀌는 물고기가 없으면','k번 반복하면','정답과 같아지면'],a=1,why='배정이 더 바뀌지 않으면(수렴) 중심도 더 움직이지 않으므로 멈춥니다. 정답은 애초에 없습니다.'),
       dict(q='무리 안 물고기의 두께가 2.0, 2.4, 2.2cm입니다. 새 중심의 두께는? (계산)',o=['2.0cm','2.2cm','2.4cm','6.6cm'],a=1,why='(2.0 + 2.4 + 2.2) ÷ 3 = 6.6 ÷ 3 = 2.2cm. 중심은 무리의 평균 자리입니다.')]),
dict(id='lv3', short='크기 vs 모양', title='크기로 묶으면 크기가, 모양으로 묶으면 품종이 보인다', concept='특성 선택과 군집 해석', en='feature choice and cluster interpretation', cid='lab:concept/cluster-interpretation',
 tag='방법: 교차표(crosstab) · 비율 특성 · ARI', analogy='옷장 정리 — 크기별 vs 종류별', sim='품종 × 무리 교차표 바꿔 보기',
 scenes=[('상담','주판봇팀','모아 → 박사')],
 situation='가렸던 품종 열을 꺼내 무리와 나란히 놓아 봅니다. 빙어는 모두 작은 무리, 도미는 대부분 큰 무리, 농어는 세 무리에 흩어져 있습니다. 기계가 품종을 못 맞힌 걸까요, 아니면 우리가 “크기”만 물어본 걸까요?',
 why=dict(problem='무리가 무엇을 뜻하는지 확인하고, 원하는 기준(품종)에 가깝게 묶고 싶습니다.', limit='2단계에 넣은 숫자 여섯 개(무게 · 길이 셋 · 높이 · 두께)는 모두 <b>크기</b>를 잽니다. 같은 품종도 어린 물고기와 다 큰 물고기는 크기가 전혀 다릅니다.', solution='크기를 지운 <b>모양 숫자</b> 두 개만 넣습니다: 높이 ÷ 몸길이, 두께 ÷ 몸길이. 그리고 <b>교차표</b>(품종 × 무리 마리 수)와 <b>ARI</b>(두 나누기의 일치도)로 확인합니다.', easy='옷장을 크기(S·M·L)로 정리하면 셔츠와 바지가 섞이고, 종류별로 정리하면 크기가 섞입니다. 어떤 정리가 좋은지는 쓰는 사람이 정합니다.'),
 math=dict(q='비율로 바꾸면 왜 크기가 사라져요?', school='닮음비. 같은 모양을 두 배로 키우면 높이도 몸길이도 두 배라 비율은 그대로입니다.',
   eq='체고 비율 = 높이 ÷ 몸길이 · 체폭 비율 = 두께 ÷ 몸길이', rows=[('도미','높이 약 40% — 몸이 높고 납작'),('강꼬치고기','높이 약 16% — 가늘고 긴 몸'),('교차표','품종(행) × 무리(열)에 마리 수를 센 표'),('ARI','품종 나누기와 무리 나누기가 같은 정도. 1 = 같음, 0 = 우연 수준')],
   calc='크기 숫자 여섯 개로 묶으면 ARI <b>0.14</b>. 모양 비율 두 개로 묶으면 ARI <b>0.59</b> — 도미 35 · 파르키 11은 “높은 몸” 무리, 강꼬치고기 17 · 빙어 13은 “가늘고 긴 몸” 무리, 농어 56 · 로치 19 · 백어 6은 “보통 몸” 무리로 모입니다.',
   comment='숫자를 여섯 개에서 두 개로 줄였는데 품종이 더 잘 보이다니! 넣는 숫자가 제일 중요하네요.'),
 pair=(('일상으로 치면','같은 반 학생을 “키”로 묶으면 남녀·학년이 섞이고, “좋아하는 과목”으로 묶으면 동아리가 보입니다. 기계는 넣어 준 기준대로만 묶습니다.'),
       ('연구소에서는','크기로 묶은 무리는 <b>가격 등급표</b>(소 · 중 · 대)에, 모양으로 묶은 무리는 <b>품종 분류 보조</b>에 쓸 수 있습니다. 둘 다 맞고, 쓰임이 다릅니다.')),
 talk=[('moa','report','박사님, 상담이요. 크기로 묶은 결과가 틀린 건가요? 품종이랑 안 맞아서 실망했어요.'),
       ('doc','scale','틀린 게 아닙니다. 크기를 물었으니 크기로 답한 거예요. 가격표를 만든다면 오히려 그쪽이 쓸모 있죠.'),
       ('robo','sigh','난 숫자를 많이 넣을수록 좋은 줄 알았는데…'),
       ('fly','magnify','숫자 수보다 “무엇을 재는 숫자인가”가 중요해. 아래 버튼으로 두 표를 바꿔 봐.')],
 panel='<div class="ctrl"><button type="button" class="bt primary" id="ctSize" aria-pressed="true">크기 숫자 6개로</button><button type="button" class="bt" id="ctShape" aria-pressed="false">모양 비율 2개로</button></div><div class="tbl"><table id="ctT"></table></div><div class="insight" id="ctOut"></div>',
 panel_title='직접 해 보기 — 가렸던 품종과 무리를 나란히 (교차표, 실제 158마리)',
 explain='<p>① 행이 품종, 열이 무리입니다. 진하게 표시한 숫자는 그 품종이 가장 많이 들어간 무리입니다. ② 크기로 묶으면 농어(56)가 세 무리에 고루 흩어집니다 — 어린 농어와 큰 농어가 있기 때문입니다. ③ 모양으로 묶으면 농어 56마리가 모두 한 무리에 모입니다. 다만 빙어와 강꼬치고기, 농어·로치·백어는 모양이 비슷해 서로 섞입니다. 비지도 학습은 품종을 “알아내는” 것이 아니라 비슷한 것을 모을 뿐입니다.</p>',
 interp='보고서에 무리를 쓸 때는 “무엇을 넣어 묶었는가”를 첫 줄에 적습니다: “크기 6개 → 가격 등급 3단계”, “모양 비율 2개 → 체형 3가지”.',
 limit='세 무리로 나누기로 정한 것은 우리였습니다. 그런데 정말 셋이 맞을까요? 몇 무리로 나눌지 고르는 방법을 봅니다.', limit_label='k = 3은 사람이 정함',
 code=[('df["height_ratio"] = df["Height"] / df["Length2"]','몸길이 대비 높이'),('df["width_ratio"] = df["Width"] / df["Length2"]','몸길이 대비 두께'),('KMeans(n_clusters=3, n_init=10, random_state=42).fit_predict(R_std)','모양 비율 두 개만으로 다시 묶기'),('adjusted_rand_score(df["Species"], df["cluster"])','품종과의 일치도 (0.14 → 0.59)')],
 check=dict(title='무리를 읽을 수 있나요?', items=['무리 번호는 이름이 아니다 — 평균값과 교차표로 정체를 확인한다','넣은 숫자가 무리를 결정한다 (크기 → 크기, 모양 → 품종에 가까움)','품종 열은 묶을 때는 빼고, 확인할 때만 꺼낸다'], ask='교차표를 처음 보는 사람에게 읽는 법을 세 줄로 설명해 줘.'),
 quiz=[dict(q='크기 숫자 여섯 개로 묶었을 때 빙어 14마리가 모두 같은 무리에 들어간 이유는?',o=['빙어라서','가장 작아서','무리 번호가 0이라서','정답을 보고 묶어서'],a=1,why='기계는 품종을 모릅니다. 빙어가 가장 작아서 “작은 무리”로 모였을 뿐입니다.'),
       dict(q='높이 24cm, 몸길이 60cm인 물고기의 체고 비율은? (계산)',o=['0.25','0.4','2.5','36'],a=1,why='24 ÷ 60 = 0.4. 몸길이를 두 배로 키워도 높이도 두 배라 비율은 그대로입니다.')]),
dict(id='lv4', short='k 고르기', title='몇 무리로 나눌까 — 엘보(팔꿈치)와 실루엣 점수', concept='군집 수 선택', en='choosing the number of clusters', cid='lab:concept/choosing-k',
 tag='방법: inertia 곡선 · 실루엣 점수 · 쓰임새', analogy='반을 몇 모둠으로 나눌까', sim='k를 2 → 8로 바꿔 보기',
 scenes=[('조별발표','주판봇팀','발표: 하루')],
 situation='k를 늘리면 무리는 언제나 더 촘촘해집니다. 158마리를 158무리로 나누면 흩어짐은 0입니다. 하지만 그건 아무것도 묶지 않은 것과 같습니다. 그럼 몇 개가 적당할까요?',
 why=dict(problem='무리 수 k를 근거 있게 고르고 싶습니다.', limit='K-Means는 k를 스스로 정하지 못합니다. 흩어짐(inertia)만 보면 k가 클수록 무조건 좋아 보입니다.', solution='두 가지를 함께 봅니다. ① <b>엘보</b>: k를 늘릴 때 inertia가 크게 줄다가 갑자기 완만해지는 “팔꿈치”. ② <b>실루엣 점수</b>: 내 무리와는 가깝고 옆 무리와는 먼 정도(−1 ~ 1, 높을수록 잘 갈림). 그리고 마지막은 <b>쓰임새</b>.', easy='반을 모둠으로 나눌 때 모둠이 너무 적으면 한 모둠이 너무 크고, 너무 많으면 모둠 의미가 없습니다. 활동 내용에 맞게 정합니다.'),
 math=dict(q='실루엣 점수는 숫자로 어떻게 재요?', school='평균 거리와 비율. 내 무리까지의 평균 거리(a)와 가장 가까운 옆 무리까지의 평균 거리(b)를 비교합니다.',
   eq='실루엣 = (b − a) ÷ max(a, b) → 모든 물고기의 평균', rows=[('a','내 무리 친구들까지의 평균 거리 — 작을수록 좋음'),('b','가장 가까운 옆 무리까지의 평균 거리 — 클수록 좋음'),('1에 가까움','잘 갈림'),('0 근처','경계에 걸쳐 있음')],
   calc='a = 0.8, b = 2.0인 물고기: (2.0 − 0.8) ÷ 2.0 = <b>0.6</b>. 실제 158마리: k = 2일 때 실루엣 <b>0.551</b>(가장 높음), k = 3은 0.445, k = 6은 0.497. inertia는 344 → 248 → 176 → 132 → 96 → 75 → 61로 고르게 줄어 팔꿈치가 뚜렷하지 않습니다.',
   comment='점수가 가장 높은 게 k = 2인데, 우리는 3으로 했네요? 정답이 없다는 게 이런 뜻이군요.'),
 pair=(('일상으로 치면','옷 가게가 사이즈를 S·L 두 개로만 팔면 단순하지만 손님 불만이 많고, XS부터 XXXL까지 일곱 개면 재고 관리가 어렵습니다. 점수와 운영을 함께 봅니다.'),
       ('연구소에서는','점수만 보면 “작은 물고기 vs 큰 물고기” 두 무리(k = 2)가 가장 깔끔합니다. 시장의 소 · 중 · 대 가격표가 필요하면 k = 3이 쓰임에 맞습니다. 두 근거를 함께 적어 보고합니다.')),
 talk=[('asst','report','발표할게요! inertia는 k가 늘수록 계속 줄어요. 그래서 줄어드는 속도가 갑자기 느려지는 곳을 찾는데, 이 데이터는 팔꿈치가 흐릿해요.'),
       ('robo','chart','그럼 k = 8! inertia가 61로 제일 작잖아!'),
       ('fly','point','158무리로 나누면 0이야. 작은 게 목표가 아니라니까. 실루엣은 k = 2가 0.551로 제일 높아.'),
       ('doc','verdict','판정: 점수는 후보를 좁혀 주고, 마지막 결정은 쓰임새가 합니다. 그 근거를 보고서에 함께 적으세요.')],
 panel='<div class="ctrl"><label class="sl"><span>무리 수 k</span><input type="range" id="kR" min="2" max="8" step="1" value="3"><b id="kV">3</b></label></div><canvas class="cv" id="kCv" style="height:240px"></canvas><div class="insight" id="kOut"></div>',
 panel_title='직접 해 보기 — k를 바꿔 inertia와 실루엣 보기 (실제 158마리, 표준화한 숫자 여섯 개)',
 explain='<p>① 파란 막대는 inertia(무리 안 흩어짐, 작을수록 촘촘), 주황 선은 실루엣 점수(높을수록 잘 갈림)입니다. ② inertia는 k가 늘면 언제나 줄어듭니다 — 그래서 “가장 작은 것”을 고르면 안 됩니다. ③ 실루엣은 k = 2에서 가장 높고, k = 6에서 한 번 더 올라갑니다. ④ 어느 쪽도 “정답”은 아닙니다. 점수로 후보를 좁히고 쓰임새로 고릅니다.</p>',
 interp='보고서 한 줄: “실루엣은 k = 2(0.55)가 가장 높으나, 소 · 중 · 대 가격표 용도로 k = 3(0.45)을 선택.” 근거와 선택을 함께 적으면 읽는 사람이 다시 판단할 수 있습니다.',
 limit='무리는 다 만들었지만, 숫자 여섯 개짜리 공간은 눈으로 볼 수 없었습니다. 여섯 개를 두 개로 줄여 한 장에 그려 봅니다.', limit_label='여섯 숫자는 그림으로 못 봄',
 code=[('for k in range(2, 9):','k를 2부터 8까지 바꿔 가며'),('KMeans(n_clusters=k, n_init=10, random_state=42).fit(X_std).inertia_','무리 안 흩어짐'),('silhouette_score(X_std, labels)','실루엣 점수'),('plt.plot(ks, inertias, "o-")','엘보 그래프 (팔꿈치 찾기)')],
 quiz=[dict(q='inertia만 보고 k를 고르면 안 되는 이유는?',o=['계산이 느려서','k가 클수록 무조건 작아져서','음수가 나와서','정답이 필요해서'],a=1,why='무리를 잘게 쪼갤수록 흩어짐은 언제나 줄어듭니다. 158무리면 0입니다.'),
       dict(q='a = 1.0, b = 4.0인 물고기의 실루엣 값은? (계산)',o=['0.25','0.75','3.0','4.0'],a=1,why='(4.0 − 1.0) ÷ max(1.0, 4.0) = 3 ÷ 4 = 0.75. 내 무리와 가깝고 옆 무리와 멀어 잘 갈린 물고기입니다.')]),
dict(id='lv5', short='PCA', title='숫자 여섯 개를 두 개로 — PCA는 가장 많이 담는 방향을 찾는다', concept='주성분 분석', en='principal component analysis', cid='lab:concept/pca',
 tag='방법: PCA · 설명된 분산 비율 · 주성분 해석', analogy='물체의 그림자 고르기', sim='PCA 두 축 위의 물고기',
 scenes=[('조별발표','초파리팀','발표: 시아 · 모아')],
 situation='여섯 개 숫자로 된 물고기는 머릿속으로 그릴 수 없습니다. 그런데 길이 세 개는 거의 같은 이야기를 하고, 무게도 길이를 따라 커집니다. 겹치는 숫자를 합쳐 <b>새 축 두 개</b>로 그릴 수 있지 않을까요?',
 why=dict(problem='숫자 여섯 개짜리 데이터를 정보를 거의 잃지 않고 두세 개로 줄여 그리고 싶습니다.', limit='아무 열 두 개만 골라 그리면 나머지 넷의 정보가 사라집니다.', solution='<b>PCA</b>는 데이터가 가장 넓게 퍼진 방향을 첫 번째 축(PC1)으로, 그와 직각이면서 그다음으로 넓은 방향을 두 번째 축(PC2)으로 잡습니다. 새 축 하나가 원래 정보의 몇 %를 담는지(<b>설명된 분산 비율</b>)로 몇 개면 충분한지 정합니다. 정답 열은 쓰지 않습니다.', easy='입체 물체에 빛을 비추면 벽에 그림자가 생깁니다. 모양이 가장 잘 보이는 각도를 고르는 것이 PCA입니다.'),
 math=dict(q='“정보의 87.8%를 담는다”는 게 무슨 뜻이에요?', school='분산(흩어진 정도)의 비율. 전체 흩어짐 중 새 축 방향으로 흩어진 몫입니다.',
   eq='PC1 = 0.42 × 무게 + 0.42 × 길이1 + 0.42 × 길이2 + 0.43 × 길이3 + 0.34 × 높이 + 0.41 × 두께 (모두 표준화한 값)', rows=[('PC1 · 87.8%','여섯 숫자가 함께 커지는 방향 — “전체 크기”'),('PC2 · 8.5%','높이(+0.84)와 길이(−0.3)가 반대 — “몸이 높은가 가는가”'),('PC3 ~ PC6','남은 3.7% — 거의 버려도 됨'),('설명된 분산 비율','새 축이 담은 흩어짐의 몫')],
   calc='표준화한 숫자 여섯 개의 전체 흩어짐을 100으로 보면 PC1이 <b>87.8</b>, PC2가 <b>8.5</b>, 합계 <b>96.3</b>. 숫자 여섯 개를 두 개로 줄여도 96%가 남습니다. PC1의 계수가 모두 0.34 ~ 0.43으로 비슷한 것은 “모든 숫자가 함께 커진다 = 크기”라는 뜻입니다.',
   comment='3단계에서 크기로 묶였던 이유가 여기서 보여요! 정보의 88%가 “크기” 한 방향이었네요.'),
 pair=(('일상으로 치면','국어·영어·사회 점수가 함께 오르내리면 “문과 점수” 하나로, 수학·과학이 함께 움직이면 “이과 점수” 하나로 줄여도 학생을 꽤 잘 설명합니다.'),
       ('연구소에서는','설문 30문항을 성향 서너 개로 줄이기, 센서 수십 개를 몇 개의 상태 지표로 줄이기에 씁니다. 줄인 축에는 사람이 이름을 붙입니다 — PC1 = “전체 크기”, PC2 = “체형”.')),
 talk=[('sia','explain','PC1은 여섯 숫자가 다 같이 커지는 방향이라 “크기”, PC2는 높이가 클수록 커지고 길이가 클수록 작아져서 “몸이 높은가”예요.'),
       ('moa','sparkle','버튼을 “품종 색”으로 바꾸면, PC2 위쪽에 도미랑 파르키가 몰려 있어요!'),
       ('robo','calc','두 개로 줄였는데 96%면… 나머지 네 개는 4%밖에 안 되는 거야?'),
       ('doc','board','네. 그래서 그림을 그리거나 다음 모델에 넣기 전에 PCA로 줄이는 일이 많습니다. 단, 줄인 축의 뜻은 사람이 계수를 보고 붙입니다.')],
 panel='<div class="ctrl"><button type="button" class="bt primary" id="pcCl" aria-pressed="true">무리 색 (K-Means)</button><button type="button" class="bt" id="pcSp" aria-pressed="false">품종 색 (가렸던 정답)</button></div><canvas class="cv" id="pcCv" style="height:270px"></canvas><div class="insight" id="pcOut"></div>',
 panel_title='직접 해 보기 — 숫자 여섯 개를 PCA 두 축에 (실제 158마리)',
 explain='<p>① 오른쪽 위 작은 막대는 축마다 담은 정보(%)입니다. PC1 · PC2 두 개가 96%를 담습니다. ② 무리 색으로 보면 색이 <b>가로(PC1) 방향으로</b> 갈립니다 — K-Means가 크기로 묶었다는 3단계의 결론이 그림으로 보입니다. ③ 품종 색으로 바꾸면 도미·파르키는 위(몸이 높음), 강꼬치고기·빙어는 아래(가늘고 긺)에 모입니다 — 품종을 가르는 정보는 PC2에 들어 있습니다.</p>',
 interp='보고서: “숫자 6개를 PCA 2축으로 줄여 정보 96% 유지. PC1(88%) = 전체 크기, PC2(9%) = 체형. 크기 무리 3개는 PC1을 따라 나뉨.”',
 limit='정답 없이도 무리를 찾고 숫자를 줄일 수 있었습니다. 다음 층에서는 정답 대신 “해 보고 받은 점수”로 배우는 강화학습을 봅니다.', limit_label='점수로 배우는 법은 13층',
 code=[('pca = PCA(n_components=2)','두 축으로 줄이기'),('Z = pca.fit_transform(X_std)','표준화한 여섯 숫자 → 두 숫자'),('pca.explained_variance_ratio_','축마다 담은 정보 (0.878, 0.085)'),('pca.components_','새 축의 계수 — 이름을 붙이는 근거')],
 check=dict(title='비지도 학습, 설명돼?', items=['K-Means는 중심을 놓고 가까운 것끼리 줄 세우기를 반복한다','무엇으로 묶을지(넣는 숫자)와 몇 무리로 나눌지(k)는 사람이 정한다','PCA는 가장 넓게 퍼진 방향부터 새 축으로 잡아 숫자를 줄인다'], ask='K-Means와 PCA의 차이를 표 하나로 정리해 줘.'),
 quiz=[dict(q='PCA의 첫 번째 축(PC1)은 어떤 방향인가요?',o=['정답과 가장 관련 있는 방향','데이터가 가장 넓게 퍼진 방향','가장 작은 숫자의 방향','원래 첫 번째 열'],a=1,why='PCA는 정답 없이, 흩어짐이 가장 큰 방향부터 새 축으로 잡습니다.'),
       dict(q='PC1이 87.8%, PC2가 8.5%를 담습니다. 두 축이 버린 정보는 몇 %? (계산)',o=['3.7%','8.5%','12.2%','96.3%'],a=0,why='100 − (87.8 + 8.5) = 100 − 96.3 = 3.7%.')]),
],
nav_extra=[('prompt','실습')],
extra_sections=['''<section class="level" id="prompt"><div class="wrap"><h2>실습 — 생성형 AI에게 물어 Colab에서 돌리기</h2>
<p>코드를 몰라도 됩니다. 생성형 AI(ChatGPT · Gemini · Claude 무엇이든)와 <a href="https://colab.research.google.com" target="_blank" rel="noopener">Google Colab</a>만 있으면 됩니다. 아래 프롬프트를 그대로 복사해 보내고, 받은 코드를 Colab 셀에 붙여 넣어 Shift + Enter로 실행합니다. 데이터는 인터넷 주소로 바로 읽으니 파일을 내려받을 필요가 없습니다. 강의 슬라이드(한국어 · 中文)와 정답 노트북은 <a href="https://github.com/adminmrobo/python_machine_learning_lab/tree/main/slides" target="_blank" rel="noopener">slides 폴더</a>에 있습니다.</p>
<h3>모든 프롬프트는 네 부분으로 — [조건] 줄은 복사해 두고 매번 붙인다</h3>
<div class="tbl"><table><thead><tr><th style="white-space:nowrap">부분</th><th>예시 문장</th></tr></thead><tbody>
<tr><td style="white-space:nowrap"><b>[역할]</b></td><td>너는 데이터 분석 조교야.</td></tr>
<tr><td style="white-space:nowrap"><b>[데이터]</b></td><td>https://raw.githubusercontent.com/adminmrobo/python_machine_learning_lab/main/data/fishmarket_practice.csv — 열은 Species, Weight(g), Length1~3(cm), Height(cm), Width(cm)</td></tr>
<tr><td style="white-space:nowrap"><b>[요청]</b></td><td>오늘 할 일 한 문장 — 이 줄만 매번 바꿈</td></tr>
<tr><td style="white-space:nowrap"><b>[조건]</b></td><td>Colab에서 바로 실행되는 코드 한 덩어리, def 없이, 주석은 한국어, random_state=42</td></tr>
</tbody></table></div>
<div class="tbl"><table><thead><tr><th style="white-space:nowrap">실습</th><th>[요청]에 넣을 한 줄</th><th>확인할 숫자</th></tr></thead><tbody>
<tr><td style="white-space:nowrap">1-1</td><td>“Weight가 0인 행을 빼고 숫자 열 6개를 표준화한 뒤 K-Means(k=3)로 무리를 나눠 줘. 무리별 마리 수와 Species × 무리 교차표를 출력해 줘.”</td><td>무리 크기 30 · 66 · 62 (번호 순서는 달라도 됨)</td></tr>
<tr><td style="white-space:nowrap">1-2</td><td>“Height/Length2, Width/Length2 비율 열을 만들고, 이 두 열만 표준화해 K-Means(k=3)로 다시 나눈 뒤 Species와의 교차표를 보여 줘.”</td><td>농어 56마리가 한 무리, 도미 35 · 파르키 11이 한 무리</td></tr>
<tr><td style="white-space:nowrap">1-3</td><td>“k를 2부터 8까지 바꿔 inertia와 실루엣 점수를 표로 보여 주고, 엘보 그래프를 그려 줘. 그다음 PCA 두 축의 설명된 분산 비율과 산점도를 그려 줘.”</td><td>실루엣 최고 k = 2 (0.551) · PCA 0.878 + 0.085</td></tr>
<tr><td style="white-space:nowrap">1-4</td><td>“plotly로 Length2 · Height · Width 3D 산점도를 그려 줘. 색은 무리, 모양은 Species.”</td><td>마우스로 돌려 보면 같은 색 안에 여러 모양이 섞여 있음</td></tr>
</tbody></table></div>
<div class="recap"><b>막히면 이 한 줄을 —</b> “이 오류가 났어. 원인을 쉬운 말로 설명하고, 고친 코드를 처음부터 끝까지 다시 줘.” + 오류 메시지 전체. AI가 쓴 코드라도 <b>실행해서 나온 숫자만</b> 믿습니다.</div>
</div></section>'''],
duel=dict(q='크기 숫자 여섯 개 vs 모양 비율 두 개',
 intro='가렸던 품종과 가장 가깝게 묶는 쪽은? 두 팀이 넣을 숫자를 고르고, 같은 K-Means(k = 3)로 묶은 뒤 품종과의 일치도(ARI)로 판정합니다.',
 fly_pick='모양 비율 두 개 (높이 ÷ 몸길이, 두께 ÷ 몸길이)', fly_line='품종은 크기보다 체형이 다르지. 크기를 지운 숫자를 넣을래.',
 robo_pick='크기 숫자 여섯 개 전부', robo_line='숫자는 많을수록 좋아! 여섯 개를 다 넣으면 정보도 여섯 배!',
 metric='품종과의 일치도 ARI (1 = 완전히 같음, 이 페이지에서 직접 실행)', fly_who='발표: 시아 · 모아', robo_who='발표: 하루 · 주판봇',
 run='return {fly:0.589,robo:0.136,flyTxt:"0.589",roboTxt:"0.136"};',
 announce='return "모양 비율 두 개 <b>0.589</b>, 크기 숫자 여섯 개 <b>0.136</b>. 숫자는 세 배 많았지만 일치도는 4분의 1이었어요.";',
 verdict='return "초파리팀 승. 단, 주판봇팀의 무리가 틀린 것은 아닙니다 — 크기를 물었으니 크기로 답했고, 소 · 중 · 대 가격표에는 그쪽이 맞습니다. 비지도 학습의 승패는 “무엇을 원했나”가 정합니다.";'),
summary='''<p style="font-size:14px;color:#5b6874">모든 숫자는 무게 0g 1마리를 뺀 158마리, 표준화한 값, K-Means n_init=10 · random_state=42로 이 페이지를 만들 때 직접 실행한 결과입니다.</p>
<div class="tbl"><table><thead><tr><th>무엇을</th><th>어떻게</th><th>결과</th><th>한 줄 평</th></tr></thead><tbody>
<tr><td>크기 6개 · 표준화 없이</td><td>K-Means k = 3</td><td>93 · 40 · 25마리, ARI 0.09</td><td>무게 띠로만 갈림</td></tr>
<tr><td>크기 6개 · 표준화</td><td>K-Means k = 3</td><td>30 · 66 · 62마리 (평균 39 · 213 · 775g), ARI 0.14</td><td>소 · 중 · 대</td></tr>
<tr><td>모양 비율 2개</td><td>K-Means k = 3</td><td>ARI <b>0.59</b> — 농어 56마리가 한 무리</td><td>체형으로 묶임</td></tr>
<tr><td>k 고르기</td><td>k = 2 ~ 8</td><td>실루엣 최고 k = 2 (0.551), 팔꿈치 흐릿</td><td>점수 + 쓰임새로 결정</td></tr>
<tr><td>PCA</td><td>6개 → 2개</td><td>87.8% + 8.5% = <b>96.3%</b></td><td>PC1 = 크기, PC2 = 체형</td></tr></tbody></table></div>
<div class="cards"><div><b>오늘의 세 줄</b>① 거리를 재기 전에 표준화 ② 무엇으로 묶을지·몇 무리로 나눌지는 사람이 정한다 ③ PCA는 가장 넓게 퍼진 방향부터 새 축으로</div><div><b>흔한 실수 다섯</b>표준화 안 함 · 0g 같은 기록 방치 · 무리 번호를 이름으로 착각 · k를 정답으로 착각 · 품종 열까지 넣고 묶기</div></div>''',
outro=[('doc','verdict','오늘의 세 줄: ① 거리를 재기 전에 잣대를 맞춘다 ② 무엇으로, 몇 무리로 묶을지는 사람이 정한다 ③ PCA는 가장 많이 담는 방향부터 줄인다.'),
       ('robo','blush','숫자를 많이 넣으면 이기는 줄 알았는데… 크기만 여섯 번 말한 거였네.'),
       ('fly','coffee','품종을 가렸는데도 모양을 넣으니까 품종이 보였지. 질문을 고르는 게 사람 몫이야.'),
       ('sia','proud','K-Means가 일곱 번 만에 멈추는 걸 직접 넘겨 보니까 “수렴”이 무슨 말인지 알겠어요.'),
       ('asst','proud','저는 PCA 두 축이 96%라는 게 제일 신기했어요. 숫자 네 개를 버려도 거의 그대로라니!')],
next_note='<p class="recap"><b>다음 층 —</b> 13층에서는 정답도 무리도 없이, <b>해 보고 받은 점수(보상)</b>로 배우는 강화학습을 봅니다. 매대 세 곳과 배달 로봇이 기다립니다.</p>',
gloss={'비지도 학습':('비지도 학습','용어','정답(레이블) 열 없이 데이터 사이의 구조(무리, 축)를 찾는 학습.','unsupervised-learning','lv1'),
 '표준화':('표준화','용어','값에서 평균을 빼고 표준편차로 나눠 평균 0, 크기 1 안팎으로 맞추는 것. 단위가 다른 열을 같은 잣대로 다루게 한다.','standardization','lv1'),
 '거리':('거리','용어','두 기록의 숫자 차이를 제곱해 더하고 제곱근을 씌운 값(유클리드 거리). 작을수록 비슷하다.','distance','lv1'),
 'K-Means':('K-Means','용어','중심 k개를 놓고, 가장 가까운 중심에 배정하고, 중심을 무리 평균으로 옮기기를 반복해 무리를 찾는 방법.','k-means','lv2'),
 '중심':('중심','용어','무리의 대표 점. 무리 안 기록들의 평균 자리.','centroid','lv2'),
 '수렴':('수렴','용어','반복해도 결과가 더 바뀌지 않는 상태. K-Means에서는 배정이 더 바뀌지 않을 때.','convergence','lv2'),
 '교차표':('교차표','용어','두 기준(예: 품종 × 무리)으로 개수를 센 표.','crosstab','lv3'),
 'ARI':('ARI','약어','Adjusted Rand Index. 두 나누기가 얼마나 같은지 — 1이면 같고 0이면 우연 수준.','adjusted-rand-index','lv3'),
 'inertia':('inertia','용어','무리 안 기록들과 중심 사이 거리 제곱의 합. 작을수록 촘촘하지만 k가 늘면 언제나 줄어든다.','inertia','lv4'),
 '엘보':('엘보','용어','k를 늘릴 때 inertia가 크게 줄다가 완만해지는 “팔꿈치” 지점. k 후보를 고르는 그림 방법.','elbow-method','lv4'),
 '실루엣 점수':('실루엣 점수','용어','내 무리와는 가깝고 옆 무리와는 먼 정도(−1 ~ 1). 높을수록 잘 갈림.','silhouette-score','lv4'),
 'PCA':('PCA','약어','주성분 분석. 데이터가 가장 넓게 퍼진 방향부터 새 축으로 잡아 숫자 개수를 줄이는 방법.','pca','lv5'),
 '주성분':('주성분','용어','PCA가 만든 새 축. PC1이 가장 많은 정보를 담는다.','principal-component','lv5'),
 '설명된 분산 비율':('설명된 분산 비율','용어','새 축 하나가 전체 흩어짐 중 몇 %를 담는지.','explained-variance-ratio','lv5')},
facts=[('F01','무게 0g 1마리를 뺀 158마리, 숫자 6개 표준화 후 K-Means(k = 3): 30 · 66 · 62마리, 평균 39 · 213 · 775g','재현 확인','fish','lv2','n_init=10, random_state=42'),
       ('F02','표준화 없이 K-Means(k = 3): 93 · 40 · 25마리(평균 150 · 587 · 1,037g), 품종 ARI 0.09','재현 확인','fish','lv1','scikit-learn 1.9.1'),
       ('F03','품종과의 일치도 ARI: 크기 6개 0.136 → 모양 비율 2개 0.589','재현 확인','fish','lv3','adjusted_rand_score'),
       ('F04','k = 2 ~ 8 실루엣 0.551 · 0.445 · 0.439 · 0.438 · 0.497 · 0.461 · 0.461, inertia 344 → 61','재현 확인','fish','lv4','표준화한 숫자 6개'),
       ('F05','PCA 설명된 분산 비율 0.878 · 0.085 · 0.020 · 0.016 · 0.000 · 0.000, PC1 계수 0.34 ~ 0.43','재현 확인','fish','lv5','표준화한 숫자 6개'),
       ('F06','K-Means 한 단계씩 위젯: 시작 위치에서 색이 바뀐 물고기 24 → 11 → 6 → 1 → 1 → 0, 최종 30 · 66 · 62마리','재현 확인','fish','lv2','numpy로 직접 반복')],
refs=[dict(id='deck1214',title='12~14층 통합 실습 — 비지도 학습 · 강화학습 · 베이지안과 언어 모델 (강의 슬라이드, 한국어 · 中文)',by='안상선',issued={'date-parts':[[2026,12,3]]},URL='https://github.com/adminmrobo/python_machine_learning_lab/tree/main/slides'),
      dict(id='fish',title='Fish Catch 데이터 fishcatch (이 저장소 data/fishmarket_practice.csv, 159마리 · 7품종)',by='Journal of Statistics Education 데이터 보관소 — 원자료: Brofeldt, 핀란드 랭겔매베시 호수 어획 조사(1917)',URL='https://jse.amstat.org/datasets/fishcatch.txt'),
      dict(id='sklearn',title='scikit-learn: KMeans, PCA, silhouette_score, adjusted_rand_score',by='scikit-learn developers',URL='https://scikit-learn.org/stable/'),
      dict(id='syllabus',title='강의계획서 — 파이썬머신러닝 (EB24220-02)',by='안상선')],
models=['모든 숫자는 data/fishmarket_practice.csv(무게 0g 1마리 제외 158마리)로 이 페이지를 만들 때 직접 실행한 값입니다.','K-Means 한 단계씩 위젯은 numpy로 같은 계산을 반복한 기록이며, 그림은 PCA 두 축 위에 그렸습니다(계산은 숫자 여섯 개).','표준화 전후 그림은 무게와 두께 두 축만 그렸고, 무리는 숫자 여섯 개로 나눈 결과입니다.'],
js=r'''
var L=LAB,$=L.$,D=__D12__,FF=function(){return getComputedStyle(document.body).fontFamily;};
var CC=['#13733a','#1e55c8','#a35c00'],CN=['작은 무리','중간 무리','큰 무리'];
var SPC={Bream:['도미','#1e55c8'],Parkki:['파르키','#0b7a86'],Perch:['농어','#13733a'],Pike:['강꼬치고기','#9b3fb5'],Roach:['로치','#e8833a'],Smelt:['빙어','#c9302c'],Whitefish:['백어','#8a5a2b']};
function frame(c,W,H,x0,x1,y0,y1,xl,yl,fx,fy){var X=function(v){return 46+(v-x0)/(x1-x0)*(W-58);},Y=function(v){return H-26-(v-y0)/(y1-y0)*(H-40);};
 c.strokeStyle='#9aa5b1';c.beginPath();c.moveTo(46,H-26);c.lineTo(W-8,H-26);c.moveTo(46,10);c.lineTo(46,H-26);c.stroke();c.fillStyle='#5b6874';c.font='12px '+FF();
 c.textAlign='right';c.fillText(xl,W-8,H-8);c.textAlign='left';c.fillText(yl,50,20);return [X,Y];}
/* 1 — 표준화 전후 */
var sMode='std';
function stdDraw(){var cv=$('#stdCv');if(!cv)return;var F=L.fit(cv),c=F.c,W=F.W,H=F.H;c.clearRect(0,0,W,H);
 var A=D.w12_std,xy=frame(c,W,H,0,1700,1,8.4,'무게 (g) →','두께 (cm)'),lab=A[sMode];
 for(var i=0;i<A.w.length;i++){c.fillStyle=CC[lab[i]];c.globalAlpha=.8;c.beginPath();c.arc(xy[0](A.w[i]),xy[1](A.wd[i]),4,0,7);c.fill();}c.globalAlpha=1;
 var n=[0,0,0],sw=[0,0,0],sd=[0,0,0];for(i=0;i<lab.length;i++){n[lab[i]]++;sw[lab[i]]+=A.w[i];sd[lab[i]]+=A.wd[i];}
 c.font='12px '+FF();c.textAlign='left';for(var k=0;k<3;k++){c.fillStyle=CC[k];c.fillRect(W-150,14+k*18,10,10);c.fillStyle='#16212b';c.fillText(CN[k]+' '+n[k]+'마리',W-134,23+k*18);}
 $('#stdOut').innerHTML=(sMode==='raw'?'<b>표준화 전</b> — 경계가 거의 세로선입니다. 무게만 보고 나눴습니다. ':'<b>표준화 후</b> — 여섯 숫자가 함께 거리에 들어갔지만, 여전히 크기 순서로 나뉩니다. ')+[0,1,2].map(function(k){return CN[k]+' '+n[k]+'마리(평균 '+Math.round(sw[k]/n[k])+'g · 두께 '+(sd[k]/n[k]).toFixed(1)+'cm)';}).join(' · ')+(sMode==='raw'?'. 품종 일치도 ARI 0.09':'. 품종 일치도 ARI 0.14');}
function stdSet(m){sMode=m;$('#sRaw').classList.toggle('primary',m==='raw');$('#sStd').classList.toggle('primary',m==='std');$('#sRaw').setAttribute('aria-pressed',m==='raw');$('#sStd').setAttribute('aria-pressed',m==='std');stdDraw();}
$('#sRaw').onclick=function(){stdSet('raw');};$('#sStd').onclick=function(){stdSet('std');};stdDraw();window.addEventListener('resize',stdDraw);
/* 2 — K-Means 한 단계씩 */
var KM=D.w12_km,ks=-1;
function kmDraw(){var cv=$('#kmCv');if(!cv)return;var F=L.fit(cv),c=F.c,W=F.W,H=F.H;c.clearRect(0,0,W,H);
 var xy=frame(c,W,H,-4.5,6.9,-2.6,1.9,'PC1 (전체 크기) →','PC2 (체형)'),st=ks>=0?KM.steps[ks]:null;
 for(var i=0;i<KM.z.length;i++){c.fillStyle=st?CC[st.lab[i]]:'#9aa5b1';c.globalAlpha=.8;c.beginPath();c.arc(xy[0](KM.z[i][0]),xy[1](KM.z[i][1]),4,0,7);c.fill();}c.globalAlpha=1;
 var cs=st?st.c:KM.steps[0].c;cs.forEach(function(p,k){var x=xy[0](p[0]),y=xy[1](p[1]);c.strokeStyle='#16212b';c.lineWidth=7;c.beginPath();c.moveTo(x-9,y-9);c.lineTo(x+9,y+9);c.moveTo(x+9,y-9);c.lineTo(x-9,y+9);c.stroke();c.strokeStyle=st?CC[k]:'#ffffff';c.lineWidth=4;c.stroke();c.lineWidth=1;});
 var rd=Math.floor(ks/2)+1,msg;
 if(ks<0)msg='시작: 중심(✕) 세 개를 아무 데나 놓았습니다. “한 단계”를 누르세요.';
 else if(st.ph==='a')msg='<b>라운드 '+rd+' · ① 줄 세우기</b> — 물고기마다 가장 가까운 중심의 색을 받습니다.'+(st.ch===null?' (첫 배정)':' 색이 바뀐 물고기 <b>'+st.ch+'마리</b>.')+(st.ch===0?' <b>아무도 안 바뀜 → 끝(수렴)</b>.':'');
 else msg='<b>라운드 '+rd+' · ② 중심 옮기기</b> — ✕를 그 색 물고기들의 평균 자리로 옮깁니다.';
 if(st){var n=[0,0,0];st.lab.forEach(function(l){n[l]++;});msg+='<br>지금 무리: '+n.map(function(v,k){return CN[k]+' '+v;}).join(' · ');}
 $('#kmOut').innerHTML=msg;$('#kmNext').disabled=ks>=KM.steps.length-1;}
$('#kmNext').onclick=function(){if(ks<KM.steps.length-1){ks++;kmDraw();}};$('#kmReset').onclick=function(){ks=-1;kmDraw();};$('#kmEnd').onclick=function(){ks=KM.steps.length-1;kmDraw();};
kmDraw();window.addEventListener('resize',kmDraw);
/* 3 — 교차표 */
var CT=D.w12_ct,ctMode='size',SH=['보통 몸','가늘고 긴 몸','높은 몸'];
function ctDraw(){var m=CT[ctMode],cols=ctMode==='size'?CN:SH;
 $('#ctT').innerHTML='<thead><tr><th>품종</th>'+cols.map(function(c){return '<th>'+c+'</th>';}).join('')+'<th>합</th></tr></thead><tbody>'+CT.sp.map(function(s,i){var r=m[i],mx=Math.max.apply(null,r),t=r.reduce(function(a,b){return a+b;},0);return '<tr><td>'+SPC[s][0]+'</td>'+r.map(function(v){return '<td'+(v===mx&&v>0?' style="background:#e6eefb;font-weight:700"':'')+'>'+v+'</td>';}).join('')+'<td>'+t+'</td></tr>';}).join('')+'</tbody>';
 $('#ctOut').innerHTML=ctMode==='size'?'크기로 묶음 — 품종 일치도 ARI <b>0.136</b>. 빙어 14마리는 모두 “작은 무리”, 농어 56마리는 세 무리에 흩어졌습니다(10 · 27 · 19).':'모양으로 묶음 — 품종 일치도 ARI <b>0.589</b>. 농어 56마리가 모두 한 무리, 도미 35 · 파르키 11은 “높은 몸”, 강꼬치고기 17 · 빙어 13은 “가늘고 긴 몸”.';
 $('#ctSize').classList.toggle('primary',ctMode==='size');$('#ctShape').classList.toggle('primary',ctMode==='shape');$('#ctSize').setAttribute('aria-pressed',ctMode==='size');$('#ctShape').setAttribute('aria-pressed',ctMode==='shape');}
$('#ctSize').onclick=function(){ctMode='size';ctDraw();};$('#ctShape').onclick=function(){ctMode='shape';ctDraw();};ctDraw();
/* 4 — k 고르기 */
function kDraw(){var k=+$('#kR').value,cv=$('#kCv');if(!cv)return;$('#kV').textContent=k;var K=D.w12_k,F=L.fit(cv),c=F.c,W=F.W,H=F.H;c.clearRect(0,0,W,H);c.font='12px '+FF();
 var bw=(W-90)/K.k.length,Yi=function(v){return H-28-v/360*(H-50);},Ys=function(v){return H-28-(v-0.3)/0.3*(H-50);};
 K.k.forEach(function(kk,i){var x=50+i*bw,on=kk===k;c.fillStyle=on?'#1e55c8':'#c9d7f2';c.fillRect(x+bw*.2,Yi(K.inertia[i]),bw*.6,H-28-Yi(K.inertia[i]));c.fillStyle='#16212b';c.textAlign='center';c.fillText('k='+kk,x+bw/2,H-10);if(on)c.fillText(Math.round(K.inertia[i]),x+bw/2,Yi(K.inertia[i])-4);});
 c.strokeStyle='#e8833a';c.lineWidth=3;c.beginPath();K.k.forEach(function(kk,i){var x=50+i*bw+bw/2;i?c.lineTo(x,Ys(K.sil[i])):c.moveTo(x,Ys(K.sil[i]));});c.stroke();c.lineWidth=1;
 K.k.forEach(function(kk,i){var x=50+i*bw+bw/2;c.fillStyle=kk===k?'#a35c00':'#e8833a';c.beginPath();c.arc(x,Ys(K.sil[i]),kk===k?6:4,0,7);c.fill();});
 c.textAlign='right';c.fillStyle='#1e55c8';c.fillText('■ inertia (작을수록 촘촘)',W-10,16);c.fillStyle='#e8833a';c.fillText('● 실루엣 (높을수록 잘 갈림)',W-10,32);
 var i=k-2;$('#kOut').innerHTML='k = '+k+' → inertia <b>'+K.inertia[i]+'</b> · 실루엣 <b>'+K.sil[i].toFixed(3)+'</b>'+(k===2?' — 실루엣이 가장 높습니다(작은 물고기 vs 큰 물고기).':k===3?' — 소 · 중 · 대 가격표에 맞는 수. 실루엣은 2보다 낮습니다.':k===6?' — 실루엣이 한 번 더 올라가는 곳.':k===8?' — inertia는 가장 작지만, 무리가 너무 잘게 쪼개졌습니다.':'');}
$('#kR').oninput=kDraw;kDraw();window.addEventListener('resize',kDraw);
/* 5 — PCA */
var pcMode='cl';
function pcDraw(){var cv=$('#pcCv');if(!cv)return;var P=D.w12_pca,F=L.fit(cv),c=F.c,W=F.W,H=F.H;c.clearRect(0,0,W,H);
 var xy=frame(c,W,H,-4.5,6.9,-2.6,1.9,'PC1 (전체 크기, 87.8%) →','PC2 (체형, 8.5%)');
 for(var i=0;i<P.z.length;i++){c.fillStyle=pcMode==='cl'?CC[P.cl[i]]:SPC[P.sp[i]][1];c.globalAlpha=.85;c.beginPath();c.arc(xy[0](P.z[i][0]),xy[1](P.z[i][1]),4,0,7);c.fill();}c.globalAlpha=1;
 var bx=W-170;c.font='11px '+FF();c.fillStyle='#16212b';c.textAlign='left';c.fillText('축마다 담은 정보',bx,16);
 P.evr.forEach(function(v,k){c.fillStyle=k<2?'#1e55c8':'#c9d1d9';c.fillRect(bx+k*26,74-v*56,18,v*56);c.fillStyle='#5b6874';c.fillText('PC'+(k+1),bx+k*26-1,88);});
 if(pcMode==='sp'){var ks=Object.keys(SPC);ks.forEach(function(s,k){c.fillStyle=SPC[s][1];c.fillRect(56+(k%4)*84,30+Math.floor(k/4)*16,9,9);c.fillStyle='#16212b';c.fillText(SPC[s][0],68+(k%4)*84,38+Math.floor(k/4)*16);});}
 else CN.forEach(function(n,k){c.fillStyle=CC[k];c.fillRect(56+k*84,30,9,9);c.fillStyle='#16212b';c.fillText(n,68+k*84,38);});
 $('#pcOut').innerHTML=pcMode==='cl'?'무리 색 — 세 무리가 <b>가로(PC1, 전체 크기)</b> 방향으로 나뉩니다. K-Means가 크기로 묶었다는 뜻입니다.':'품종 색 — 도미·파르키는 <b>위쪽(PC2 큼 = 몸이 높음)</b>, 강꼬치고기·빙어는 아래쪽에 모입니다. 품종을 가르는 정보는 PC2에 있습니다.';
 $('#pcCl').classList.toggle('primary',pcMode==='cl');$('#pcSp').classList.toggle('primary',pcMode==='sp');$('#pcCl').setAttribute('aria-pressed',pcMode==='cl');$('#pcSp').setAttribute('aria-pressed',pcMode==='sp');}
$('#pcCl').onclick=function(){pcMode='cl';pcDraw();};$('#pcSp').onclick=function(){pcMode='sp';pcDraw();};pcDraw();window.addEventListener('resize',pcDraw);
'''
)
PAGE['js'] = PAGE['js'].replace('__D12__', json.dumps(_D, ensure_ascii=False, separators=(',', ':')))

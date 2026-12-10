#!/usr/bin/env python3
# 15층 키트 — "앱 만들기 프롬프트"대로 만든 독립 HTML 앱 예시 (한국어 · 中文)
#   python3 build/final_app.py   →  final_project_kit/w15_app_example_ko.html · _zh.html
# 외부 라이브러리 · 글꼴 · 인터넷 없이 파일 하나로 돌아간다. 맨 위 MAKER 자리에 만든 사람을 적는다.
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); KIT = os.path.join(ROOT, 'final_project_kit')
APP = json.load(open(os.path.join(KIT, 'app_data.json'), encoding='utf-8'))

L = {
'ko': dict(lang='ko', title='물고기 판별기', sub='몸길이 · 높이 · 두께를 넣으면 품종과 무게를 어림합니다',
  maker_tag='만든 사람', maker_empty='이름을 적어 주세요 — 파일 맨 위 MAKER 자리', card='제작자 카드',
  f_name='이름', f_id='학번', f_dept='학과', f_course='과목', f_date='만든 날', f_contact='연락처', f_ai='AI 도움',
  inp='① 물고기 재기', l2='몸길이 Length2 (꼬리 갈라진 곳까지, cm)', l3='전체 길이 Length3 (꼬리 끝까지, cm)', h='몸 높이 Height (cm)', w='몸 두께 Width (cm)',
  presets='예시 물고기', res='② 결과', sp='품종 예측', wt='무게 예측', simi='닮은 정도', formula='부피 공식',
  out='입력한 값이 학습한 물고기의 범위 밖입니다. 예측을 믿기 어렵습니다.', bad='Length3(꼬리 끝)는 Length2(갈라진 곳)보다 길어야 합니다.',
  map='③ 모양 지도 — 몸 높이 비율 × 꼬리 비율', mapx='몸 높이 ÷ 몸길이', mapy='꼬리 끝 ÷ 갈라진 곳', me='내 물고기',
  about='④ 이 앱의 모델', a1='품종: 모양 비율 세 개(높이 · 두께 · 꼬리)가 가장 닮은 품종 평균을 고릅니다 — 시험용 40마리 정확도 {acc}',
  a2='무게: 무게 ≈ {k} × (길이 × 높이 × 두께) + {b} — R² {r2}, 평균 오차 {mae} g', a3='데이터: Fish Market {rows}마리 (무게 0g 1줄 제외) · 파이썬 머신러닝 연구소 15층 실습 키트',
  foot='파이썬 머신러닝 연구소 15층 실습 키트', note='수업용 예측 도구입니다. 실제 거래·판정에 쓰지 마세요.', print='인쇄 · PDF로 저장', unit='g', best='가장 닮은 품종',
  sp_names=dict(Bream='도미', Parkki='파르키', Perch='농어', Pike='강꼬치고기', Roach='로치', Smelt='빙어', Whitefish='백어'),
  MAKER=dict(name='', id='', dept='', course='파이썬 머신러닝 (기말 프로젝트)', date='2026-12-10', contact='', aiHelp='생성형 AI(앱 코드 초안) · 숫자는 Colab에서 직접 계산')),
'zh': dict(lang='zh-CN', title='鱼类识别器', sub='输入体长 · 高度 · 厚度，估算品种和重量',
  maker_tag='制作者', maker_empty='请填写姓名 — 文件最上面的 MAKER 栏', card='制作者卡片',
  f_name='姓名', f_id='学号', f_dept='专业', f_course='课程', f_date='制作日期', f_contact='联系方式', f_ai='AI 协助',
  inp='① 测量鱼', l2='体长 Length2（到尾鳍分叉处，cm）', l3='全长 Length3（到尾鳍末端，cm）', h='身体高度 Height（cm）', w='身体厚度 Width（cm）',
  presets='示例鱼', res='② 结果', sp='品种预测', wt='重量预测', simi='相似程度', formula='体积公式',
  out='输入值超出了学习过的鱼的范围。预测难以相信。', bad='Length3（尾鳍末端）应该比 Length2（分叉处）长。',
  map='③ 形状地图 — 身体高度比例 × 尾巴比例', mapx='身体高度 ÷ 体长', mapy='尾鳍末端 ÷ 分叉处', me='我的鱼',
  about='④ 这个应用的模型', a1='品种：选出三个形状比例（高度 · 厚度 · 尾巴）最像的品种平均 — 考试用 40 条准确率 {acc}',
  a2='重量：重量 ≈ {k} × (长度 × 高度 × 厚度) + {b} — R² {r2}，平均误差 {mae} g', a3='数据：Fish Market {rows} 条（去掉重量 0g 的 1 行）· Python机器学习研究所 15楼实践工具包',
  foot='Python机器学习研究所 15楼实践工具包', note='这是课堂用的预测工具。请不要用于实际交易或判定。', print='打印 · 保存为 PDF', unit='g', best='最像的品种',
  sp_names=dict(Bream='鲷鱼', Parkki='帕尔基鱼', Perch='鲈鱼', Pike='白斑狗鱼', Roach='拟鲤', Smelt='胡瓜鱼', Whitefish='白鲑'),
  MAKER=dict(name='', id='', dept='', course='Python 机器学习（期末项目）', date='2026-12-10', contact='', aiHelp='生成式 AI（应用代码草稿）· 数字在 Colab 中亲自计算')),
}
PRESETS = [('Bream', 33.0, 38.5, 14.94, 5.20), ('Pike', 43.0, 45.8, 7.79, 5.13), ('Smelt', 11.8, 13.1, 2.21, 1.17), ('Perch', 25.6, 27.0, 6.56, 4.24)]

TPL = r'''<!DOCTYPE html>
<html lang="__LANG__">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="author" content="">
<style>
:root{--ink:#1f2a2e;--mut:#5b6874;--blue:#1e55c8;--teal:#0f9d8a;--amb:#d98e22;--line:#d9e2ea;--soft:#f4f8fb}
*{box-sizing:border-box}body{margin:0;background:#fff;color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI","Malgun Gothic","Microsoft YaHei",sans-serif}
header{padding:22px 20px 14px;border-bottom:1px solid var(--line);display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;max-width:1080px;margin:auto}
h1{margin:0;font-size:26px}h1 small{display:block;font-size:14px;color:var(--mut);font-weight:400}
.badge{border:2px solid var(--blue);border-radius:999px;padding:6px 14px;font-weight:700;color:var(--blue);background:#eef3fd}
.badge.empty{border-color:#c0392b;color:#c0392b;background:#fdecea}
main{max-width:1080px;margin:auto;padding:16px 20px 30px;display:grid;grid-template-columns:1fr 1fr;gap:18px}
section{border:1px solid var(--line);border-radius:14px;padding:16px 18px;background:#fff}section.wide{grid-column:1/-1}
h2{font-size:18px;margin:0 0 10px}
.row{margin:10px 0}.row label{display:block;font-size:14px;color:var(--mut)}
.row .in{display:flex;gap:10px;align-items:center}.row input[type=range]{flex:1}.row input[type=number]{width:96px;font-size:16px;padding:5px 8px;border:1px solid var(--line);border-radius:8px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}button{font:inherit;cursor:pointer;border:1px solid var(--line);background:var(--soft);border-radius:10px;padding:6px 12px}button:hover{border-color:var(--blue)}
.big{font-size:30px;font-weight:800;margin:2px 0}.big.sp{color:var(--blue)}.big.wt{color:var(--teal)}
.bars div{display:grid;grid-template-columns:92px 1fr 52px;gap:8px;align-items:center;font-size:14px;margin:4px 0}.bars i{display:block;height:12px;background:#e6edf5;border-radius:6px;overflow:hidden}.bars s{display:block;height:100%;background:var(--blue)}
.warn{display:none;margin-top:10px;padding:8px 12px;border-radius:10px;background:#fbf1df;color:#8a5a00;font-size:14px}.warn.on{display:block}
.mut{color:var(--mut);font-size:14px}canvas{width:100%;height:auto;display:block}
.maker dl{display:grid;grid-template-columns:110px 1fr;gap:4px 12px;margin:0}.maker dt{color:var(--mut)}.maker dd{margin:0;font-weight:600}
footer{max-width:1080px;margin:auto;padding:14px 20px 30px;border-top:1px solid var(--line);color:var(--mut);font-size:14px;display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between}
@media (max-width:760px){main{grid-template-columns:1fr}}
@media print{button,.chips,input[type=range]{display:none}section{break-inside:avoid}}
</style>
</head>
<body>
<header>
  <h1>🐟 __TITLE__<small>__SUB__</small></h1>
  <span class="badge" id="makerBadge"></span>
</header>
<main>
  <section>
    <h2>__INP__</h2>
    <div class="row"><label for="l2">__L2__</label><div class="in"><input type="range" id="l2r" step="0.1"><input type="number" id="l2" step="0.1"></div></div>
    <div class="row"><label for="l3">__L3__</label><div class="in"><input type="range" id="l3r" step="0.1"><input type="number" id="l3" step="0.1"></div></div>
    <div class="row"><label for="h">__H__</label><div class="in"><input type="range" id="hr" step="0.01"><input type="number" id="h" step="0.01"></div></div>
    <div class="row"><label for="w">__W__</label><div class="in"><input type="range" id="wr" step="0.01"><input type="number" id="w" step="0.01"></div></div>
    <div class="mut">__PRESETS__</div><div class="chips" id="presets"></div>
    <div class="warn" id="warn"></div>
  </section>
  <section aria-live="polite">
    <h2>__RES__</h2>
    <div class="mut">__SP__ · __BEST__</div><div class="big sp" id="spOut">—</div>
    <div class="mut">__SIMI__</div><div class="bars" id="bars"></div>
    <div class="mut" style="margin-top:12px">__WT__ (__FORMULA__)</div><div class="big wt" id="wtOut">—</div>
    <div class="mut" id="wtHow"></div>
  </section>
  <section class="wide">
    <h2>__MAP__</h2>
    <canvas id="map" width="1000" height="420" role="img" aria-label="__MAP__"></canvas>
  </section>
  <section>
    <h2>__ABOUT__</h2>
    <p id="a1"></p><p id="a2"></p><p class="mut" id="a3"></p><p class="mut">__NOTE__</p>
    <button type="button" onclick="window.print()">__PRINT__</button>
  </section>
  <section class="maker">
    <h2>__CARD__</h2>
    <dl id="makerCard"></dl>
  </section>
</main>
<footer><span id="footMaker"></span><span>__A3SHORT__</span></footer>
<script>
/* ───── 만든 사람 · 制作者 — 이 부분만 고치세요 / 只改这一栏 ───── */
const MAKER = __MAKER__;
/* ───── Colab에서 만든 app_data.json을 그대로 붙여 넣은 자리 / 原样粘贴 Colab 生成的 app_data.json ───── */
const APP_DATA = __APP__;

const T = __T__;
const NAMES = __NAMES__;
const PRESETS = __PRESETS_JS__;
const COLORS = {Bream:"#1e55c8",Parkki:"#0b7a86",Perch:"#13733a",Pike:"#9b3fb5",Roach:"#e8833a",Smelt:"#c9302c",Whitefish:"#8a5a2b"};
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));

/* 만든 사람 표시: 머리 배지 · 제작자 카드 · 바닥글 · 탭 제목 · author 메타 */
const who = MAKER.name && MAKER.name.trim();
$("makerBadge").textContent = who ? T.maker_tag + " · " + MAKER.name + (MAKER.id ? " (" + MAKER.id + ")" : "") : T.maker_empty;
$("makerBadge").classList.toggle("empty", !who);
const rows = [["f_name","name"],["f_id","id"],["f_dept","dept"],["f_course","course"],["f_date","date"],["f_contact","contact"],["f_ai","aiHelp"]];
$("makerCard").innerHTML = (who ? "" : "<dt>" + T.f_name + "</dt><dd style='color:#c0392b'>" + T.maker_empty + "</dd>") + rows.filter(r => MAKER[r[1]]).map(r => "<dt>" + T[r[0]] + "</dt><dd>" + esc(MAKER[r[1]]) + "</dd>").join("") || "<dd>" + T.maker_empty + "</dd>";
$("footMaker").textContent = "© " + (MAKER.date || "").slice(0, 4) + " " + (who ? MAKER.name : "—") + (MAKER.course ? " · " + MAKER.course : "");
if (who) { document.title = T.title + " — " + MAKER.name; document.querySelector('meta[name="author"]').content = MAKER.name; }

/* 입력란 연결 */
const R = APP_DATA.input_range_cm;
const fields = [["l2","Length2"],["l3","Length3"],["h","Height"],["w","Width"]];
fields.forEach(([id, col]) => {
  const n = $(id), r = $(id + "r");
  r.min = R[col][0]; r.max = R[col][1];
  r.addEventListener("input", () => { n.value = r.value; update(); });
  n.addEventListener("input", () => { r.value = n.value; update(); });
});
PRESETS.forEach(p => {
  const b = document.createElement("button"); b.type = "button"; b.textContent = NAMES[p[0]];
  b.onclick = () => setFish(p[1], p[2], p[3], p[4]); $("presets").appendChild(b);
});
function setFish(l2, l3, h, w) { [["l2",l2],["l3",l3],["h",h],["w",w]].forEach(([id, v]) => { $(id).value = v; $(id + "r").value = v; }); update(); }

const S = APP_DATA.shape_rule, F = APP_DATA.weight_formula;
function update() {
  const l2 = +$("l2").value, l3 = +$("l3").value, h = +$("h").value, w = +$("w").value;
  const warn = [];
  if (!(l2 > 0 && l3 > 0 && h > 0 && w > 0)) return;
  if (l3 <= l2) warn.push(T.bad);
  if (fields.some(([id, col]) => +$(id).value < R[col][0] || +$(id).value > R[col][1])) warn.push(T.out);
  $("warn").innerHTML = warn.join("<br>"); $("warn").classList.toggle("on", warn.length > 0);

  /* 품종: 비율 세 개 → 표준화 → 가장 가까운 품종 평균 */
  const ratio = [h / l2, w / l2, l3 / l2];
  const z = ratio.map((v, i) => (v - S.mean[i]) / S.scale[i]);
  const dist = S.centers.map(c => Math.sqrt(c.reduce((s, v, i) => s + (z[i] - v) ** 2, 0)));
  const sim = dist.map(d => Math.exp(-d * d / 2)); const tot = sim.reduce((a, b) => a + b, 0);
  const order = S.species.map((s, i) => [s, sim[i] / tot]).sort((a, b) => b[1] - a[1]);
  $("spOut").textContent = NAMES[order[0][0]] + " (" + order[0][0] + ")";
  $("bars").innerHTML = order.map(([s, p]) => "<div><span>" + NAMES[s] + "</span><i><s style='width:" + (p * 100).toFixed(1) + "%;background:" + COLORS[s] + "'></s></i><b>" + Math.round(p * 100) + "%</b></div>").join("");

  /* 무게: 부피 공식 */
  const vol = l2 * h * w, wt = Math.max(0, F.k * vol + F.b);
  $("wtOut").textContent = Math.round(wt).toLocaleString() + " " + T.unit;
  $("wtHow").textContent = F.k + " × (" + l2 + " × " + h + " × " + w + ") + " + F.b + " = " + Math.round(wt) + " " + T.unit + "  (± " + F.mae_g + " " + T.unit + ")";
  draw(ratio);
}

/* 모양 지도: 품종 평균(원래 비율로 되돌림)과 내 물고기 */
function draw(r) {
  const cv = $("map"), g = cv.getContext("2d"), W = cv.width, H = cv.height, P = 60;
  const cx = S.centers.map(c => c[0] * S.scale[0] + S.mean[0]), cy = S.centers.map(c => c[2] * S.scale[2] + S.mean[2]);
  const x0 = 0.1, x1 = 0.5, y0 = 1.0, y1 = 1.2;
  const X = v => P + 10 + (Math.min(Math.max(v, x0), x1) - x0) / (x1 - x0) * (W - 2 * P - 10);
  const Y = v => H - P + 10 - (Math.min(Math.max(v, y0), y1) - y0) / (y1 - y0) * (H - 2 * P);
  g.clearRect(0, 0, W, H); g.font = "15px system-ui, sans-serif"; g.strokeStyle = "#d9e2ea"; g.fillStyle = "#5b6874";
  for (let i = 0; i <= 4; i++) { const xv = x0 + (x1 - x0) * i / 4, yv = y0 + (y1 - y0) * i / 4;
    g.beginPath(); g.moveTo(X(xv), P - 10); g.lineTo(X(xv), H - P + 10); g.stroke(); g.fillText(xv.toFixed(2), X(xv) - 14, H - P + 30);
    g.beginPath(); g.moveTo(P, Y(yv)); g.lineTo(W - P, Y(yv)); g.stroke(); g.fillText(yv.toFixed(2), 8, Y(yv) + 5); }
  g.fillText(T.mapx + " →", W - P - 150, H - 8); g.fillText("↑ " + T.mapy, P - 40, P - 30);
  S.species.forEach((s, i) => { g.fillStyle = COLORS[s]; g.beginPath(); g.arc(X(cx[i]), Y(cy[i]), 11, 0, 7); g.fill(); g.fillText(NAMES[s], X(cx[i]) + 15, Y(cy[i]) + 5); });
  g.fillStyle = "#111"; g.beginPath(); const sx = X(r[0]), sy = Y(r[2]);
  for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? 7 : 16; g.lineTo(sx + rr * Math.cos(a), sy + rr * Math.sin(a)); }
  g.closePath(); g.fill(); g.fillText(T.me, sx + 18, sy - 12);
}

$("a1").textContent = T.a1.replace("{acc}", (S.accuracy * 100).toFixed(1) + "%");
$("a2").textContent = T.a2.replace("{k}", F.k).replace("{b}", F.b).replace("{r2}", F.r2).replace("{mae}", F.mae_g);
$("a3").textContent = T.a3.replace("{rows}", APP_DATA.data.rows);
setFish(PRESETS[0][1], PRESETS[0][2], PRESETS[0][3], PRESETS[0][4]);
</script>
</body>
</html>
'''

for lg, d in L.items():
    keys = ['maker_tag', 'maker_empty', 'f_name', 'f_id', 'f_dept', 'f_course', 'f_date', 'f_contact', 'f_ai', 'out', 'bad', 'mapx', 'mapy', 'me', 'a1', 'a2', 'a3', 'unit', 'title']
    h = TPL
    for k in ['title', 'sub', 'inp', 'l2', 'l3', 'h', 'w', 'presets', 'res', 'sp', 'best', 'simi', 'wt', 'formula', 'map', 'about', 'note', 'print', 'card']:
        h = h.replace('__%s__' % k.upper(), d[k])
    h = h.replace('__LANG__', d['lang']).replace('__A3SHORT__', d['foot'])
    h = h.replace('__MAKER__', json.dumps(d['MAKER'], ensure_ascii=False, indent=2))
    h = h.replace('__APP__', json.dumps(APP, ensure_ascii=False))
    h = h.replace('__T__', json.dumps({k: d[k] for k in keys}, ensure_ascii=False))
    h = h.replace('__NAMES__', json.dumps(d['sp_names'], ensure_ascii=False)).replace('__PRESETS_JS__', json.dumps(PRESETS))
    assert '__' not in h.replace('__proto__', ''), [x for x in h.split('__')[1::2]][:5]
    open(os.path.join(KIT, 'w15_app_example_%s.html' % lg), 'w', encoding='utf-8').write(h)
    print('ok', lg, len(h))

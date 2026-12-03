#!/usr/bin/env python3
# 12~14층 그림을 OpenAI 이미지 API(GPT Image)로 만드는 스크립트.
#
#   pip install openai pillow
#   export OPENAI_API_KEY=sk-...           (Windows PowerShell: $env:OPENAI_API_KEY="sk-...")
#   python3 docs/image_prompts_w12_14/gen_images.py --dry-run            # 보낼 내용만 확인 (요금 없음)
#   python3 docs/image_prompts_w12_14/gen_images.py --only cover_12      # 한 장만 만들기
#   python3 docs/image_prompts_w12_14/gen_images.py --kind cover         # 표지 4장
#   python3 docs/image_prompts_w12_14/gen_images.py                      # 23장 모두
#   python3 docs/image_prompts_w12_14/gen_images.py --install            # out/의 PNG를 사이트 자리(assets/img)에 WebP로 넣기
#   python3 docs/image_prompts_w12_14/gen_images.py --install --from out.zip   # 꾸러미(make_package.py)로 만들어 돌려받은 out 폴더·zip 넣기
#   python3 build/build.py                                               # 사이트 다시 만들기
#
# 원본 PNG는 docs/image_prompts_w12_14/out/ 에 저장되고, 이미 있으면 건너뜁니다(--force로 다시 만듦).
# 캐릭터 참고 그림(build/sprites)과 첫 화면 표지(assets/img/cover_index.webp)를 함께 보내 얼굴·옷·화풍을 맞춥니다(--no-refs로 끔).
import argparse, base64, io, json, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, 'out')
SPR = os.path.join(ROOT, 'build', 'sprites')
REF_FACE = {'doc': 'doc_e08', 'asst': 'asst_e13', 'fly': 'fly_e10', 'robo': 'robo_e13', 'sia': 'sia_e13', 'moa': 'moa_e13', 'x1': 'x1_e13', 'x2': 'x2_e13', 'x3': 'x3_e13'}
TARGET = {'cover': (1920, 1080), 'ill': (1200, 800), 'scene': (1200, 800)}
ASK = {'cover': ['2048x1152', '1536x1024'], 'ill': ['1536x1024'], 'scene': ['1536x1024']}  # 앞 크기가 안 되면 다음 크기로


def rule(kind):
    f = '00_COMMON_RULE_cover.txt' if kind == 'cover' else '00_COMMON_RULE_3x2.txt'
    return open(os.path.join(HERE, f), encoding='utf-8').read().strip()


def ref_files(p, use_refs):
    from PIL import Image
    if not use_refs: return []
    files = []
    for who in p['refs']:
        name = REF_FACE.get(who)
        cand = [os.path.join(SPR, who, name + ext) for ext in ('.webp', '.png')] if name else []
        src = next((c for c in cand if os.path.exists(c)), None)
        if not src:
            d = os.path.join(SPR, who)
            src = os.path.join(d, sorted(os.listdir(d))[0]) if os.path.isdir(d) else None
        if not src: continue
        im = Image.open(src).convert('RGBA'); im = im.resize((im.width * 4, im.height * 4), Image.NEAREST)
        bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im)
        b = io.BytesIO(); bg.convert('RGB').save(b, 'PNG'); b.name = who + '.png'; files.append(b)
    cov = os.path.join(ROOT, 'assets', 'img', 'cover_index.webp')
    if os.path.exists(cov):
        im = Image.open(cov).convert('RGB'); im.thumbnail((1536, 1536)); b = io.BytesIO(); im.save(b, 'PNG'); b.name = 'style_cover_index.png'; files.append(b)
    return files[:16]


def full_prompt(p, has_refs):
    head = rule(p['kind'])
    if has_refs:
        head += ('\nReference images: the small sprites are the exact character designs (match faces, hair, outfits, colors); '
                 'the last image is the series cover for overall style only — draw finer pixels than it, do not copy its composition.')
    return head + '\n\n' + p['prompt']


def generate(client, p, model, quality, use_refs):
    refs = ref_files(p, use_refs)
    prompt = full_prompt(p, bool(refs))
    last = None
    for size in ASK[p['kind']]:
        try:
            if refs:
                for r in refs: r.seek(0)
                res = client.images.edit(model=model, image=refs, prompt=prompt, size=size, quality=quality)
            else:
                res = client.images.generate(model=model, prompt=prompt, size=size, quality=quality)
            return base64.b64decode(res.data[0].b64_json), size
        except Exception as e:  # 크기를 지원하지 않으면 다음 크기로
            last = e
            msg = str(e).lower()
            if 'size' in msg or 'dimension' in msg or 'resolution' in msg: continue
            raise
    raise last


def install(p, src_dir=None):
    from PIL import Image
    d0 = src_dir or OUT
    src = next((os.path.join(d0, p['id'] + e) for e in ('.png', '.webp') if os.path.exists(os.path.join(d0, p['id'] + e))), None)
    if not src: return False
    im = Image.open(src).convert('RGB'); tw, th = TARGET[p['kind']]
    r = tw / th; w, h = im.size
    if w / h > r: nw = int(h * r); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = int(w / r); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    if p['kind'] == 'cover':
        d = os.path.join(ROOT, 'assets', 'img')
        im.resize((tw, th), Image.LANCZOS).save(os.path.join(d, p['id'] + '.webp'), 'WEBP', quality=88, method=6)
        im.resize((2048, 1152), Image.LANCZOS).save(os.path.join(d, p['id'] + '@2x.webp'), 'WEBP', quality=88, method=6)
        og = im.resize((960, 540), Image.LANCZOS).quantize(colors=128, method=Image.MEDIANCUT)
        og.save(os.path.join(d, 'og', p['id'] + '.png'), optimize=True)
    else:
        d = os.path.join(ROOT, 'assets', 'img', p['kind'])
        os.makedirs(d, exist_ok=True)
        im.resize((tw, th), Image.LANCZOS).save(os.path.join(d, p['id'] + '.webp'), 'WEBP', quality=88, method=6)
    return True


def main():
    ap = argparse.ArgumentParser(description='12~14층 그림 만들기 (OpenAI GPT Image)')
    ap.add_argument('--only', nargs='*', help='만들 그림 id (예: cover_12 ill_13_1)')
    ap.add_argument('--kind', choices=['cover', 'ill', 'scene'], help='종류만 골라 만들기')
    ap.add_argument('--model', default=os.environ.get('OPENAI_IMAGE_MODEL', 'gpt-image-2'), help='이미지 모델 이름 (기본 gpt-image-2, 계정에서 쓸 수 있는 GPT Image 모델로 바꿀 수 있음)')
    ap.add_argument('--quality', default='high', help='high · medium · low')
    ap.add_argument('--no-refs', action='store_true', help='캐릭터 참고 그림을 보내지 않음 (generations 엔드포인트)')
    ap.add_argument('--force', action='store_true', help='out/에 이미 있어도 다시 만들기')
    ap.add_argument('--dry-run', action='store_true', help='API를 부르지 않고 보낼 내용만 출력')
    ap.add_argument('--install', action='store_true', help='out/의 PNG·WebP를 assets/img에 WebP로 넣기 (API 안 부름)')
    ap.add_argument('--from', dest='src', help='--install과 함께: 돌려받은 out 폴더나 out zip 경로 (꾸러미 방식)')
    a = ap.parse_args()
    P = json.load(open(os.path.join(HERE, 'prompts.json'), encoding='utf-8'))
    P = [p for p in P if (not a.only or p['id'] in a.only) and (not a.kind or p['kind'] == a.kind)]
    if a.install:
        src = a.src
        if src and src.lower().endswith('.zip'):
            import zipfile, tempfile
            tmp = tempfile.mkdtemp(); zipfile.ZipFile(src).extractall(tmp)
            hit = [r for r, _, fs in os.walk(tmp) if any(f.startswith(('cover_', 'ill_', 'scene_')) for f in fs)]
            src = hit[0] if hit else tmp
        for p in P: print(('설치  ' if install(p, src) else '없음  ') + p['id'])
        print('다음: python3 build/build.py'); return
    os.makedirs(OUT, exist_ok=True)
    if a.dry_run:
        for p in P:
            refs = ref_files(p, not a.no_refs)
            print('=' * 70, '\n%s  (%s, 요청 크기 %s, 참고 그림 %d장)\n' % (p['id'], p['kind'], ' → '.join(ASK[p['kind']]), len(refs)))
            print(full_prompt(p, bool(refs)))
        return
    if not os.environ.get('OPENAI_API_KEY'): sys.exit('OPENAI_API_KEY 환경 변수를 먼저 설정하세요.')
    from openai import OpenAI
    client = OpenAI()
    for p in P:
        dst = os.path.join(OUT, p['id'] + '.png')
        if os.path.exists(dst) and not a.force: print('건너뜀', p['id'], '(이미 있음 — --force로 다시)'); continue
        t = time.time()
        try:
            data, size = generate(client, p, a.model, a.quality, not a.no_refs)
        except Exception as e:
            print('실패', p['id'], '—', str(e)[:300]); continue
        open(dst, 'wb').write(data)
        print('완료', p['id'], size, '%.0f초' % (time.time() - t), '→', os.path.relpath(dst, ROOT))
    print('다음: --install 로 사이트 자리에 넣고 python3 build/build.py')


if __name__ == '__main__':
    main()

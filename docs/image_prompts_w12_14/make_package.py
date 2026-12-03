#!/usr/bin/env python3
# 12~14층 그림 23장의 GPT 이미지 API 작업 꾸러미(zip)를 만든다 — 회원님 컴퓨터에서 gpt_images.py로 실행하는 방식.
#   python3 docs/image_prompts_w12_14/make_package.py [출력 zip 경로]
# 꾸러미: 00_안내.txt · gpt_images.py · jobs.jsonl · refs/(캐릭터 참고 그림 + 시리즈 화풍 참고 그림)
# 돌려받은 out/ 폴더(또는 zip)는 gen_images.py --install --from <경로> 로 사이트에 넣는다.
import io, json, os, shutil, sys, zipfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SPR = os.path.join(ROOT, 'build', 'sprites')
FACE = {'doc': 'doc_e08', 'asst': 'asst_e13', 'fly': 'fly_e10', 'robo': 'robo_e13', 'sia': 'sia_e13', 'moa': 'moa_e13',
        'x1': 'x1_e13', 'x2': 'x2_e13', 'x3': 'x3_e13'}
WHO = {  # 연구소 식구의 생김새 — build/sprites 와 회원님 캐릭터 시트 기준
    'doc': 'the Doctor (adult male scientist in his thirties, dark charcoal spiky hair with a white streak at the front, thick black eyebrows, teal rectangular glasses), wearing white lab coat over a black vest, white shirt and black tie',
    'asst': 'Assistant Haru (adult lab assistant in her twenties, long straight pink hair with navy streaks and exactly one thick navy streak down the center of the bangs, exactly two round hair buns on top, small ahoge, big blue eyes), wearing lavender hoodie with white drawstrings over a white t-shirt, open white knee-length lab coat',
    'fly': 'the Fruit-fly researcher (tiny cartoon fruit fly, large red compound eyes, retro dark blue helmet with a yellow-white stripe, colorful dangling cables, tiny white lab coat, translucent wings; the smallest character)',
    'robo': 'Abacus Bot (boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes, short antenna topped with a red-brown abacus bead, gray segmented arms, small tank treads, holding a wooden abacus)',
    'sia': 'Intern Sia (adult intern in her twenties, long straight jet-black hair, no hair accessories at all, gray eyes, small silver stud earrings), wearing charcoal-black long-sleeved ankle-length maid dress, large gray bow at the collar, long white frilled apron',
    'moa': "Intern Moa (adult intern in her twenties, long ash-beige wavy hair, exactly one white frilled headband and one white ribbon over her left ear (on the viewer's right), amber eyes), wearing camel knit cardigan over a white blouse, red and navy plaid bow tie, white frilled apron, long navy skirt",
    'x1': 'X1 (mysterious all-black silhouette girl with a ponytail and a big pink bow, only small pink cheeks visible)',
    'x2': 'X2 (mysterious all-black silhouette figure with a beret, wavy hair and round teal glasses, small pink cheeks)',
    'x3': 'X3 (mysterious all-black hooded figure with cat ears on the hood, white dot eyes, small pink cheeks, two yellow drawstring bells)',
}
STYLE = ('16-bit RPG style pixel art with clearly visible square pixels, limited palette, bold dark outline, 2–3 tone shading; '
         'no smooth gradients. Bright daytime research building, clean white walls and white background, pale sky-blue accents.')
HEAD = {'cover': 'Website cover illustration, wide 16:9.', 'ill': 'Illustration, landscape 3:2.', 'scene': 'Illustration, landscape 3:2.'}
SIZE = {'cover': '1536x864', 'ill': '1536x1024', 'scene': '1536x1024'}
USE = {'cover': '표지', 'ill': '일러스트', 'scene': '단계 장면'}
STYLE_REF = {'cover': ('assets/img/cover_11.webp', 'style_ref_cover_11.png'),
             'ill': ('assets/img/ill/ill_11_1.webp', 'style_ref_ill_11_1.png'),
             'scene': ('assets/img/scene/scene_11_lv1.webp', 'style_ref_scene_11_lv1.png')}


def scene_text(p):
    s = p['prompt'].split('\n3:2 landscape')[0].strip()
    return s


def prompt(p, soft=False):
    k = p['kind']
    lines = [HEAD[k], 'Art style (required): ' + (STYLE if not soft else STYLE.split(' Bright')[0])]
    if not soft:
        lines.append("Match the attached references' colors and proportions in this pixel style; the last reference is the series style only, do not copy its composition.")
    lines.append("Keep each lab character's look from the attached character sprites (face, hair, colors, outfit).")
    lines.append('Scene: ' + scene_text(p))
    lines.append('Characters: ' + '; '.join(WHO[w] for w in p['refs'] if w in WHO) + '.')
    if not soft:
        lines.append('Height order: Doctor >= Haru > Abacus Bot > Fruit fly. Do not add a white robot. Keep faces and hands clear, nobody cropped.')
    lines.append('A friendly, wholesome scene. No text, letters, numbers or logos in the image.')
    return '\n'.join(lines)


def sprite_png(who):
    d = os.path.join(SPR, who)
    src = next((os.path.join(d, FACE[who] + e) for e in ('.webp', '.png') if os.path.exists(os.path.join(d, FACE[who] + e))), None)
    src = src or os.path.join(d, sorted(os.listdir(d))[0])
    im = Image.open(src).convert('RGBA')
    f = max(1, 512 // max(im.size))
    im = im.resize((im.width * f, im.height * f), Image.NEAREST)
    bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im)
    b = io.BytesIO(); bg.convert('RGB').save(b, 'PNG'); return b.getvalue()


def main():
    dst = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'pyml_w12_14_GPT_23.zip')
    P = json.load(open(os.path.join(HERE, 'prompts.json'), encoding='utf-8'))
    jobs, refs = [], {}
    for p in P:
        r = ['%s.png' % w for w in p['refs']]
        for w in p['refs']: refs.setdefault('%s.png' % w, lambda w=w: sprite_png(w))
        src, name = STYLE_REF[p['kind']]
        if p['id'] == 'cover_index': src, name = 'assets/img/cover_index.webp', 'style_ref_cover_index.png'
        refs.setdefault(name, lambda src=src: (lambda im, b: (im.thumbnail((768, 768)), im.save(b, 'PNG'), b.getvalue())[2])(Image.open(os.path.join(ROOT, src)).convert('RGB'), io.BytesIO()))
        part = 0 if p['id'] == 'cover_index' else int(p['id'].split('_')[1])
        jobs.append({'key': p['id'], 'use': USE[p['kind']], 'part': part, 'alt': p['alt'], 'size': SIZE[p['kind']],
                     'refs': r + [name], 'after': None, 'prompt': prompt(p), 'prompt_soft': prompt(p, True)})
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('jobs.jsonl', ''.join(json.dumps(j, ensure_ascii=False) + '\n' for j in jobs))
        z.write(os.path.join(HERE, 'gpt_images.py'), 'gpt_images.py')
        z.writestr('00_안내.txt', open(os.path.join(HERE, '00_안내_꾸러미.txt'), encoding='utf-8').read())
        for n, f in sorted(refs.items()): z.writestr('refs/' + n, f())
    print(dst, len(jobs), '장 · 참고 그림', len(refs), '개')


if __name__ == '__main__':
    main()

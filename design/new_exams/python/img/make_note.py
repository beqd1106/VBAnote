# FE の紺のノート画像から、Python 基礎用（Pythonらしい青・ラベル Py）を作る
#   python design/new_exams/python/img/make_note.py   （VBAnote 直下で実行）
import colorsys, os, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

SRC = 'App/Assets.xcassets/ExamNote_fe.imageset/exam_fe@{s}x.png'
DST = 'App/Assets.xcassets/ExamNote_python.imageset/exam_python@{s}x.png'
FONT = 'C:/Windows/Fonts/segoeuib.ttf'
TEXT = 'Py'
INK = (82, 94, 130, 255)


def hsv(p):
    return colorsys.rgb_to_hsv(p[0] / 255, p[1] / 255, p[2] / 255)


def hull(pts):
    pts = sorted(set(pts))
    cross = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for q in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], q) <= 0: lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], q) <= 0: up.pop()
        up.append(q)
    return lo[:-1] + up[:-1]


def make(scale):
    im = Image.open(SRC.format(s=scale)).convert('RGBA'); w, h = im.size; px = im.load()
    # 白い札・下線・文字（FE）の位置を測る
    lab = [(x, y) for y in range(h) for x in range(w)
           if px[x, y][3] > 200 and hsv(px[x, y])[1] < 0.08 and hsv(px[x, y])[2] > 0.9]
    lx0, lx1 = min(p[0] for p in lab), max(p[0] for p in lab)
    ly0, ly1 = min(p[1] for p in lab), max(p[1] for p in lab)
    m = max(2, (lx1 - lx0) // 16)
    und = [y for y in range(ly0, ly1) for x in range(lx0 + m, lx1 - m)
           if 0.08 < hsv(px[x, y])[0] < 0.2 and hsv(px[x, y])[1] > 0.4]
    uy = min(und) if und else ly1
    dark = [(x, y) for y in range(ly0 + m, uy - 1) for x in range(lx0 + m, lx1 - m)
            if max(px[x, y][:3]) < 200 and 0.5 < hsv(px[x, y])[0] < 0.75]
    tx0, tx1 = min(p[0] for p in dark), max(p[0] for p in dark)
    ty0, ty1 = min(p[1] for p in dark), max(p[1] for p in dark)
    bg = px[lx0 + (lx1 - lx0) // 8, ly0 + (ly1 - ly0) // 4]

    # 札の形（凸包を1画素内側へ）
    mask = Image.new('L', (w, h), 0)
    ImageDraw.Draw(mask).polygon(hull(lab), fill=255)
    mask = mask.filter(ImageFilter.MinFilter(3)); mp = mask.load()

    # 表紙の紺 → Azure の青（彩度に応じてなめらかに。白い札はほぼ変わらない）
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0: continue
            hh, s, v = hsv((r, g, b))
            if 0.5 < hh < 0.75 and s > 0.03 and not mp[x, y]:
                t = min(1.0, max(0.0, (s - 0.05) / 0.3))
                rr, gg, bb = colorsys.hsv_to_rgb(0.575, min(1, s * 1.3), min(1, v + 0.08 * (1 - v)))
                px[x, y] = (int(r + (rr * 255 - r) * t), int(g + (gg * 255 - g) * t), int(b + (bb * 255 - b) * t), a)

    # 札の中の文字（FE）だけを札の色で消す
    for y in range(ty0 - 1, ty1 + 2):
        for x in range(tx0 - 1, tx1 + 2):
            if mp[x, y]: px[x, y] = bg

    # 新しい文字を別の層に描き、FE と同じように斜めにして札の形で切り抜いて重ねる
    layer = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dl = ImageDraw.Draw(layer)
    size = int((ty1 - ty0) * 1.05)
    while True:
        f = ImageFont.truetype(FONT, size); tb = dl.textbbox((0, 0), TEXT, font=f)
        if tb[2] - tb[0] <= (lx1 - lx0) * 0.78: break
        size -= 1
    cx = (lx0 + lx1) / 2; cy = (ty0 + ty1) / 2
    dl.text((cx - (tb[0] + tb[2]) / 2, cy - (tb[1] + tb[3]) / 2), TEXT, font=f, fill=INK)
    sh = 0.2
    layer = layer.transform((w, h), Image.AFFINE, (1, sh, -sh * cy, 0, 1, 0), resample=Image.BICUBIC)
    layer.putalpha(ImageChops.multiply(layer.getchannel('A'), mask))
    im.alpha_composite(layer)
    im.save(DST.format(s=scale))


os.makedirs('App/Assets.xcassets/ExamNote_python.imageset', exist_ok=True)
for s in (2, 3): make(s)
c = json.load(open('App/Assets.xcassets/ExamNote_fe.imageset/Contents.json'))
for i in c['images']:
    if 'filename' in i: i['filename'] = i['filename'].replace('exam_fe', 'exam_python')
json.dump(c, open('App/Assets.xcassets/ExamNote_python.imageset/Contents.json', 'w'), indent=2)
print('ok')

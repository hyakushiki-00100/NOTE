#!/usr/bin/env python3
"""note カバー生成(1280x670・ブランド3色・IPA明朝)。

使い方:
  python3 scripts/covers.py wabisabi
  python3 scripts/covers.py sekki <slug>     # 例: risshu(data/sekki_schedule.tsv を参照)

ブランド3色: 背景 #F7F5F0 / 文字 #2B2B28 / アクセント #2C3E50。
フォントは IPA明朝(なければ IPAゴシックに自動フォールバック)。
"""
import math, os, sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 670
BG = (247, 245, 240)
INK = (43, 43, 40)
ACCENT = (44, 62, 80)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FONT_CANDIDATES = [
    "/usr/share/fonts/opentype/ipafont-mincho/ipam.ttf",   # IPA明朝(第一候補)
    "/usr/share/fonts/truetype/fonts-japanese-mincho.ttf",
    "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf",   # ゴシック(代替)
    "/usr/share/fonts/truetype/fonts-japanese-gothic.ttf",
]

def _font_path():
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return p
    raise SystemExit("日本語フォントが見つかりません(IPA明朝を推奨: apt-get install -y fonts-ipafont-mincho)")

FONT = _font_path()

def font(sz):
    return ImageFont.truetype(FONT, sz)

def draw_spaced(d, text, x, y, f, fill, spacing):
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        bb = d.textbbox((0, 0), ch, font=f)
        x += (bb[2] - bb[0]) + spacing
    return x

def _save(img, name):
    out = os.path.join(ROOT, "covers", name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out)
    assert Image.open(out).size == (W, H), "サイズが 1280x670 でない"
    print("saved", out, Image.open(out).size)
    return out

# ---- 侘び寂び(有料・単発): 同心円 + わずかな非対称 ----
def wabisabi():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cx, cy = 965, 300
    d.arc([cx-195, cy-195, cx+195, cy+195], start=-58, end=232, fill=INK, width=2)
    d.ellipse([cx-128, cy-128, cx+128, cy+128], outline=INK, width=2)
    d.ellipse([cx-62, cy-62, cx+62, cy+62], outline=ACCENT, width=2)
    d.ellipse([cx+150-11, cy+150-11, cx+150+11, cy+150+11], fill=ACCENT)
    draw_spaced(d, "侘び寂び", 118, 214, font(140), INK, 22)
    d.line([(126, 404), (300, 404)], fill=ACCENT, width=3)
    d.text((126, 436), "欠けたところに、光がたまる", font=font(42), fill=INK)
    return _save(img, "wabisabi_cover.png")

# ---- 守破離(有料・単発): 型の三段階を幾何学で(守=完全 / 破=欠け / 離=痕跡) ----
def _square(d, cx, cy, s, **kw):
    d.rectangle([cx-s, cy-s, cx+s, cy+s], **kw)

def shuhari():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cy, s = 300, 66
    xs = [795, 965, 1135]
    # 守: 完全な四角(型そのまま)
    _square(d, xs[0], cy, s, outline=INK, width=2)
    # 破: 上辺の中央が開き、外れた一片がずれて置かれる
    d.line([(xs[1]-s, cy-s), (xs[1]-22, cy-s)], fill=INK, width=2)
    d.line([(xs[1]+22, cy-s), (xs[1]+s, cy-s)], fill=INK, width=2)
    d.line([(xs[1]+s, cy-s), (xs[1]+s, cy+s)], fill=INK, width=2)
    d.line([(xs[1]+s, cy+s), (xs[1]-s, cy+s)], fill=INK, width=2)
    d.line([(xs[1]-s, cy+s), (xs[1]-s, cy-s)], fill=INK, width=2)
    d.line([(xs[1]-20, cy-s-16), (xs[1]+20, cy-s-16)], fill=ACCENT, width=4)  # 外れた一片
    # 離: 四隅の痕跡だけ残り、中心に芯(本を忘るな)
    c = 20
    for dx, dy in [(-s, -s), (s, -s), (s, s), (-s, s)]:
        x0, y0 = xs[2]+dx, cy+dy
        d.line([(x0 - (c if dx > 0 else -c), y0), (x0, y0)], fill=INK, width=2)
        d.line([(x0, y0 - (c if dy > 0 else -c)), (x0, y0)], fill=INK, width=2)
    d.ellipse([xs[2]-9, cy-9, xs[2]+9, cy+9], fill=ACCENT)
    # タイトル
    draw_spaced(d, "守破離", 118, 214, font(140), INK, 22)
    d.line([(126, 404), (300, 404)], fill=ACCENT, width=3)
    d.text((126, 436), "型を守り、破り、そして離れる", font=font(42), fill=INK)
    return _save(img, "shuhari_cover.png")

# ---- ネガティブ・ケイパビリティ(有料・単発): 閉じない円 + 宙吊りの点 ----
def negcap():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cx, cy, r = 1018, 300, 170
    # 閉じない円(下部に開き=結論を出さない)
    d.arc([cx-r, cy-r, cx+r, cy+r], start=110, end=430, fill=INK, width=2)
    # 宙吊りの点(未解決を、閉じずに抱える)
    d.ellipse([cx-11, cy-11, cx+11, cy+11], fill=ACCENT)
    # 見出し(長い語なので和文フレーズを主役、概念名を副題)
    draw_spaced(d, "わからなさに耐える", 118, 244, font(72), INK, 5)
    d.line([(126, 366), (300, 366)], fill=ACCENT, width=3)
    d.text((126, 398), "ネガティブ・ケイパビリティ", font=font(38), fill=INK)
    return _save(img, "negcap_cover.png")

# ---- 大器晩成(有料・単発): 外へ開き続ける渦巻き(完成点を持たない成長) ----
def taikibansei():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cx, cy = 995, 335
    # 中心の小さな種(始点)
    d.ellipse([cx-6, cy-6, cx+6, cy+6], fill=ACCENT)
    # 外へ開き続ける渦巻き(閉じずに終わる=完成点を持たない)
    import math as _m
    pts = []
    turns = 2.6
    steps = 260
    for i in range(steps + 1):
        t = i / steps
        theta = t * turns * 2 * _m.pi
        r = 10 + t * 190
        pts.append((cx + r * _m.sin(theta), cy - r * _m.cos(theta)))
    d.line(pts, fill=INK, width=2, joint="curve")
    # 渦の先端(まだ閉じていない=成長の途中)をアクセントで示す
    ex, ey = pts[-1]
    d.ellipse([ex-7, ey-7, ex+7, ey+7], fill=ACCENT)
    # タイトル
    draw_spaced(d, "大器晩成", 118, 214, font(120), INK, 20)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "大器は、完成しない", font=font(42), fill=INK)
    return _save(img, "taikibansei_cover.png")

# ---- 悠々自適(有料・単発): 自分のペースで進む、緩やかに蛇行する一本の道 ----
def yuyujiteki():
    import math as _m
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    x0, x1 = 800, 1190
    cy = 335
    pts = []
    steps = 200
    for i in range(steps + 1):
        t = i / steps
        x = x0 + t * (x1 - x0)
        y = cy + 95 * _m.sin(t * 2.3 * _m.pi) * (0.35 + 0.65 * t)
        pts.append((x, y))
    d.line(pts, fill=INK, width=2, joint="curve")
    # 道の途中で、急がず休む点(自分の適でとどまる場所。終点でも起点でもない)
    rx, ry = pts[int(steps * 0.62)]
    d.ellipse([rx-8, ry-8, rx+8, ry+8], fill=ACCENT)
    # タイトル
    draw_spaced(d, "悠々自適", 118, 214, font(120), INK, 20)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "自分の適を、自分で決める", font=font(38), fill=INK)
    return _save(img, "yuyujiteki_cover.png")

# ---- 知足(有料・単発): 縁ちょうどまで満ちた器(こぼれず、涸れず) ----
def chisoku():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cx, cy, r = 980, 330, 160
    rim_y = cy - 18
    # 器(下半分の弧。上端が縁)
    d.arc([cx-r, cy-r, cx+r, cy+r], start=0, end=180, fill=INK, width=2)
    d.line([(cx-r, cy), (cx-r, rim_y)], fill=INK, width=2)
    d.line([(cx+r, cy), (cx+r, rim_y)], fill=INK, width=2)
    # 水面(縁ちょうど。こぼれず、涸れず)
    d.line([(cx-r, rim_y), (cx+r, rim_y)], fill=ACCENT, width=3)
    d.ellipse([cx-6, rim_y-6, cx+6, rim_y+6], fill=ACCENT)
    # タイトル
    draw_spaced(d, "知足", 118, 214, font(150), INK, 26)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "吾、唯だ足るを知る", font=font(40), fill=INK)
    return _save(img, "chisoku_cover.png")

# ---- 塞翁が馬(有料・単発): 禍福が糾える、二本の縒れた線 ----
def saiougauma():
    import math as _m
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    x0, x1 = 800, 1190
    cy = 335
    amp = 78
    steps = 220
    pts_a, pts_b = [], []
    for i in range(steps + 1):
        t = i / steps
        x = x0 + t * (x1 - x0)
        phase = t * 3.4 * _m.pi
        pts_a.append((x, cy + amp * _m.sin(phase)))
        pts_b.append((x, cy + amp * _m.sin(phase + _m.pi)))
    d.line(pts_a, fill=INK, width=2, joint="curve")
    d.line(pts_b, fill=ACCENT, width=2, joint="curve")
    # 交差点(福と禍が入れ替わる瞬間)
    for i in range(1, 4):
        cxp = x0 + (x1 - x0) * (i / 4)
        cyp = cy
        d.ellipse([cxp-4, cyp-4, cxp+4, cyp+4], fill=INK)
    # タイトル
    draw_spaced(d, "塞翁が馬", 118, 214, font(110), INK, 18)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "禍福は、糾える縄の如し", font=font(38), fill=INK)
    return _save(img, "saiougauma_cover.png")

# ---- 序破急(有料・単発): 拍の密度が変わる目盛り(序=無拍節 / 破=拍子 / 急=詰まる。配分1:3:1) ----
def johakyu():
    import math as _m
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    x0, x1 = 792, 1192
    base = 340
    span = x1 - x0
    jo_end = x0 + span * 0.2          # 序 = 1/5
    ha_end = x0 + span * 0.8          # 破 = 3/5
    # 序: 拍を刻まない(ゆるやかな波線のみ)
    wave = []
    steps = 60
    for i in range(steps + 1):
        t = i / steps
        x = x0 + t * (jo_end - x0)
        wave.append((x, base - 14 * _m.sin(t * 2 * _m.pi)))
    d.line(wave, fill=INK, width=2, joint="curve")
    # 破: 等間隔の拍(構造が入り、いちばん長い)
    for i in range(7):
        x = jo_end + (ha_end - jo_end) * (i / 6)
        d.line([(x, base - 30), (x, base + 30)], fill=INK, width=2)
    d.line([(jo_end, base), (ha_end, base)], fill=INK, width=1)
    # 急: 拍が詰まり、加速して切れる
    n = 9
    for i in range(n):
        t = i / (n - 1)
        x = ha_end + (x1 - ha_end) * (t ** 1.6)
        d.line([(x, base - 30), (x, base + 30)], fill=ACCENT, width=2)
    d.line([(ha_end, base), (x1, base)], fill=ACCENT, width=1)
    # 区間ラベル
    fs = font(26)
    d.text((x0 + (jo_end - x0) / 2 - 13, base + 56), "序", font=fs, fill=INK)
    d.text((jo_end + (ha_end - jo_end) / 2 - 13, base + 56), "破", font=fs, fill=INK)
    d.text((ha_end + (x1 - ha_end) / 2 - 13, base + 56), "急", font=fs, fill=ACCENT)
    # タイトル
    draw_spaced(d, "序破急", 118, 214, font(140), INK, 22)
    d.line([(126, 404), (300, 404)], fill=ACCENT, width=3)
    d.text((126, 436), "時間の、重心をどこに置くか", font=font(38), fill=INK)
    return _save(img, "johakyu_cover.png")

# ---- 初心忘るべからず(有料・単発): 消えない基準線と、三つの起点 ----
def shoshin():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    x0, x1 = 800, 1190
    base = 430          # 未熟だった地点 = ものさしの原点
    step = 58
    # 基準線(破線): 消さずに残す「未熟だった自分」
    x = x0
    while x < x1:
        d.line([(x, base), (min(x + 11, x1), base)], fill=INK, width=1)
        x += 20
    # 三段の階段(段階ごとに上がる)。各段の始点が「初心」
    seg = (x1 - x0) / 3.4
    starts = []
    px, py = x0, base
    for i in range(3):
        y = base - step * i
        starts.append((px, y))
        d.line([(px, y), (px + seg, y)], fill=INK, width=2)     # その段を進む
        nx = px + seg
        ny = y - step
        if i < 2:
            d.line([(nx, y), (nx, ny)], fill=INK, width=2)       # 次の段へ上がる
        else:
            # 老後の初心: まだ続いている(閉じない)
            d.line([(nx, y), (nx, ny + 14)], fill=INK, width=2)
        px, py = nx, ny
    # 三つの初心(起点)をアクセントで示す
    for (sx, sy) in starts:
        d.ellipse([sx - 7, sy - 7, sx + 7, sy + 7], fill=ACCENT)
    # 基準線から現在地までの落差(ものさし)
    lastx = starts[-1][0] + seg
    d.line([(lastx, base), (lastx, base - step * 2)], fill=ACCENT, width=1)
    # タイトル
    draw_spaced(d, "初心", 118, 214, font(150), INK, 26)
    d.line([(126, 404), (300, 404)], fill=ACCENT, width=3)
    d.text((126, 436), "未熟だった自分を、捨てない", font=font(38), fill=INK)
    return _save(img, "shoshin_cover.png")

# ---- 推敲(有料・単発): 「推す」(一方向)と「敲く」(往復する迷い)の対比、そして一点の決着 ----
def suikou():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    x0 = 800
    y_push, y_knock = 260, 420
    length = 300
    # 推す: 迷いのない一方向の直線
    d.line([(x0, y_push), (x0 + length, y_push)], fill=INK, width=2)
    d.polygon([(x0 + length, y_push), (x0 + length - 14, y_push - 8),
               (x0 + length - 14, y_push + 8)], fill=INK)
    # 敲く: 同じ地点への往復(迷い)を繰り返す
    kx = x0
    n = 5
    step = length / n
    for i in range(n):
        top = y_knock - 22 if i % 2 == 0 else y_knock
        bot = y_knock
        d.line([(kx, bot), (kx, top)], fill=ACCENT, width=2)
        d.line([(kx, top), (kx + step, bot if i % 2 == 0 else top - 22)], fill=ACCENT, width=1)
        kx += step
    d.line([(x0, y_knock), (x0 + length, y_knock)], fill=ACCENT, width=1)
    # 決着の点(韓愈の一言が置かれた場所)
    d.ellipse([x0 + length + 30 - 7, (y_push + y_knock) // 2 - 7,
               x0 + length + 30 + 7, (y_push + y_knock) // 2 + 7], fill=INK)
    # ラベル
    fs = font(24)
    d.text((x0 - 58, y_push - 14), "推", font=fs, fill=INK)
    d.text((x0 - 58, y_knock - 14), "敲", font=fs, fill=ACCENT)
    # タイトル
    draw_spaced(d, "推敲", 118, 214, font(150), INK, 26)
    d.line([(126, 404), (300, 404)], fill=ACCENT, width=3)
    d.text((126, 436), "一字に、驢馬を止める", font=font(38), fill=INK)
    return _save(img, "suikou_cover.png")

# ---- 明鏡止水(有料・単発): 水面(鏡)を挟んで上下対称に映る円 = 曇りのない反映 ----
def meikyoshisui():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cx, cy = 965, 300
    r = 78
    gap = 34
    # 水面(鏡の面): 一本の水平線
    d.line([(cx - 190, cy), (cx + 190, cy)], fill=ACCENT, width=2)
    # 上: 実像(曇りのない鏡に映すもの)
    d.ellipse([cx - r, cy - gap - 2 * r, cx + r, cy - gap], outline=INK, width=2)
    d.ellipse([cx - 24, cy - gap - r - 24, cx + 24, cy - gap - r + 24], fill=ACCENT)
    # 下: 寸分違わぬ反映(止水に映る姿)
    d.ellipse([cx - r, cy + gap, cx + r, cy + gap + 2 * r], outline=INK, width=2)
    d.ellipse([cx - 24, cy + gap + r - 24, cx + 24, cy + gap + r + 24], fill=ACCENT)
    # タイトル
    draw_spaced(d, "明鏡止水", 118, 214, font(100), INK, 16)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "止まっているものだけが、映す", font=font(36), fill=INK)
    return _save(img, "meikyoshisui_cover.png")

# ---- 面南見北斗(有料・単発): 南を向く矢印の先、あるはずのない北斗七星 ----
def mennankenhokuto():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cx = 965
    horizon_y = 300
    # 地平線(向きの基準)
    d.line([(cx - 190, horizon_y), (cx + 190, horizon_y)], fill=INK, width=1)
    # 下: 南を向く矢印(南=下方向)
    d.line([(cx, horizon_y + 14), (cx, horizon_y + 96)], fill=INK, width=2)
    d.polygon([(cx, horizon_y + 112), (cx - 10, horizon_y + 90), (cx + 10, horizon_y + 90)], fill=INK)
    d.text((cx - 10, horizon_y + 118), "南", font=font(26), fill=INK)
    # 上: あるはずのない北斗七星(柄杓形の七星、アクセント色)
    dipper = [(cx - 150, horizon_y - 70), (cx - 108, horizon_y - 84), (cx - 66, horizon_y - 78),
              (cx - 38, horizon_y - 52), (cx - 2, horizon_y - 40), (cx + 30, horizon_y - 62),
              (cx + 56, horizon_y - 100)]
    d.line(dipper, fill=ACCENT, width=2)
    for (px, py) in dipper:
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=ACCENT)
    # タイトル
    draw_spaced(d, "面南見北斗", 118, 214, font(82), INK, 14)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "答えは、前提の外にある", font=font(36), fill=INK)
    return _save(img, "mennankenhokuto_cover.png")

# ---- 冷暖自知(有料・単発): 器の中の水面、内側にしか波紋は見えない ----
def reidanjichi():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cx = 965
    top_y, bot_y = 190, 400
    top_hw, bot_hw = 105, 68
    # 器(コップ)の輪郭
    d.line([(cx - top_hw, top_y), (cx - bot_hw, bot_y)], fill=INK, width=2)
    d.line([(cx + top_hw, top_y), (cx + bot_hw, bot_y)], fill=INK, width=2)
    d.line([(cx - bot_hw, bot_y), (cx + bot_hw, bot_y)], fill=INK, width=2)
    # 水面(縁のすぐ下)
    water_y = top_y + 28
    water_hw = top_hw - (top_hw - bot_hw) * (water_y - top_y) / (bot_y - top_y)
    d.line([(cx - water_hw, water_y), (cx + water_hw, water_y)], fill=INK, width=1)
    # 水面の波紋(内側にいる者にしか見えない、という比喩)
    for r in (14, 30, 46):
        d.arc([cx - r, water_y - r * 0.35, cx + r, water_y + r * 0.35], start=200, end=340, fill=ACCENT, width=2)
    # 器の外、届かない場所に置かれた「冷」「暖」の文字(外からは分からない)
    d.text((cx - top_hw - 64, top_y - 6), "冷", font=font(30), fill=INK)
    d.text((cx + top_hw + 24, top_y - 6), "暖", font=font(30), fill=INK)
    # タイトル
    draw_spaced(d, "冷暖自知", 118, 214, font(100), INK, 16)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "飲んだ人にしか、わからない", font=font(36), fill=INK)
    return _save(img, "reidanjichi_cover.png")

# ---- 啐啄同時(有料・単発): 殻の同じ一点を、内側(啐)と外側(啄)から同時に指す ----
def sottakudouji():
    import math as _m
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cx, cy, rx, ry = 965, 320, 118, 150
    # 卵(殻)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=INK, width=2)
    # 殻の上の一点(右上、ここで内と外が出会う)
    a = _m.radians(-40)
    px, py = cx + rx * _m.cos(a), cy + ry * _m.sin(a)
    # ひび(その一点から走る短い折れ線)
    crack = [(px - 44, py - 14), (px - 26, py + 8), (px - 12, py - 6), (px - 2, py + 14), (px + 10, py + 2)]
    d.line(crack, fill=INK, width=2)
    # 内側からの啐: 殻の内側、同じ一点に向かう線と点
    ix, iy = cx + (rx - 78) * _m.cos(a), cy + (ry - 78) * _m.sin(a)
    d.line([(ix, iy), (px - 6 * _m.cos(a), py - 6 * _m.sin(a))], fill=ACCENT, width=2)
    d.ellipse([ix - 6, iy - 6, ix + 6, iy + 6], fill=ACCENT)
    # 外側からの啄: 殻の外、同じ一点を指す楔(くさび)形
    ox, oy = cx + (rx + 62) * _m.cos(a), cy + (ry + 62) * _m.sin(a)
    tip = (px + 6 * _m.cos(a), py + 6 * _m.sin(a))
    nx, ny = -_m.sin(a), _m.cos(a)
    d.polygon([tip, (ox + 9 * nx, oy + 9 * ny), (ox - 9 * nx, oy - 9 * ny)], fill=INK)
    # タイトル
    draw_spaced(d, "啐啄同時", 118, 214, font(100), INK, 16)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "内と外が、同じ瞬間に", font=font(36), fill=INK)
    return _save(img, "sottakudouji_cover.png")

# ---- 無事是貴人(有料・単発): 足された線(造作)が一本ずつ薄れて消え、平らな一本と一点が残る ----
def bujikorekinin():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    x0, x1, base = 770, 1170, 360
    # 平常: 一本の水平線
    d.line([(x0, base), (x1, base)], fill=INK, width=2)
    # 造作: 左側に立つ縦の線。右へ行くほど短く、薄くなって消える
    n = 7
    for i in range(n):
        t = i / (n - 1)
        x = x0 + 18 + i * 30
        h = int(120 * (1 - 0.82 * t))
        mix = 0.15 + 0.8 * t  # 0→濃い, 1→背景に近い
        col = tuple(int(INK[k] * (1 - mix) + BG[k] * mix) for k in range(3))
        d.line([(x, base - h), (x, base - 2)], fill=col, width=3)
    # 残る一点
    d.ellipse([x1 - 60 - 8, base - 44 - 8, x1 - 60 + 8, base - 44 + 8], fill=ACCENT)
    # タイトル
    draw_spaced(d, "無事是貴人", 118, 214, font(86), INK, 14)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "但だ、造作すること莫れ", font=font(36), fill=INK)
    return _save(img, "bujikorekinin_cover.png")

# ---- 前後際断(有料・単発): 薪と灰がそれぞれ自分の台(法位)に立ち、あいだに際(すきま)がある ----
def zengosaidan():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    base = 380
    # 前: 薪(横たわる細長い矩形)と、その台
    lx0, lx1 = 790, 930
    d.line([(lx0 - 10, base), (lx1 + 10, base)], fill=INK, width=2)
    d.rectangle([lx0, base - 36, lx1, base - 6], outline=INK, width=2)
    d.ellipse([lx1 - 14, base - 36, lx1 + 14, base - 6], outline=INK, width=2)
    # 後: 灰(低い小山と細かな点)と、その台
    ax0, ax1 = 1030, 1170
    d.line([(ax0 - 10, base), (ax1 + 10, base)], fill=INK, width=2)
    d.arc([ax0, base - 40, ax1, base + 40], start=180, end=360, fill=ACCENT, width=2)
    for i, (px, py) in enumerate([(1060, base - 12), (1085, base - 22), (1100, base - 9),
                                  (1118, base - 18), (1138, base - 10), (1076, base - 6)]):
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=ACCENT)
    # 際: 二つの台のあいだの、細い縦の切れ目
    gx = (lx1 + 10 + ax0 - 10) // 2
    d.line([(gx, base - 70), (gx, base + 30)], fill=ACCENT, width=1)
    # タイトル
    draw_spaced(d, "前後際断", 118, 214, font(100), INK, 16)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "薪は薪の位、灰は灰の位", font=font(36), fill=INK)
    return _save(img, "zengosaidan_cover.png")

# ---- 柔軟心(有料・単発): 握りしめた小さな環と、上向きにひらいた大きな弧(手のひら)と一点 ----
def nyunanshin():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # 握りしめた手: 小さく閉じた二重の環
    fx, fy = 820, 330
    d.ellipse([fx - 30, fy - 30, fx + 30, fy + 30], outline=INK, width=2)
    d.ellipse([fx - 14, fy - 14, fx + 14, fy + 14], outline=INK, width=2)
    # ひらいた手のひら: 上向きの浅い弧
    cx, cy, rx, ry = 1060, 300, 130, 90
    d.arc([cx - rx, cy - ry, cx + rx, cy + ry], start=15, end=165, fill=INK, width=2)
    # 手のひらに載る一点
    d.ellipse([cx - 9, cy + 50, cx + 9, cy + 68], fill=ACCENT)
    # 二つのあいだの、ほどけていく点線
    for x in range(fx + 50, cx - rx - 10, 16):
        d.line([(x, fy), (x + 6, fy)], fill=ACCENT, width=2)
    # タイトル
    draw_spaced(d, "柔軟心", 118, 214, font(120), INK, 22)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "握りしめた手を、ひらく", font=font(36), fill=INK)
    return _save(img, "nyunanshin_cover.png")

# ---- 莫妄想(有料・単発): 重なり合う波線(物語)を一本の縦線で切り、その先には直線(事実)が一本だけ ----
def makumouzou():
    import math as _m
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    x0, cut, x1, cy = 770, 1000, 1180, 330
    # 物語: 振幅と位相の違う波線を何本も重ねる(左側)
    for k in range(6):
        amp = 14 + k * 7
        ph = k * 0.9
        col = tuple(int(INK[i] * (0.35 + 0.1 * k) + BG[i] * (0.65 - 0.1 * k)) for i in range(3))
        pts = [(x, cy + amp * _m.sin((x - x0) / 22.0 + ph)) for x in range(x0, cut - 8, 3)]
        d.line(pts, fill=col, width=1)
    # 一言: 縦の一本線
    d.line([(cut, cy - 95), (cut, cy + 95)], fill=ACCENT, width=3)
    # 事実: 右側に一本の直線だけ
    d.line([(cut + 20, cy), (x1, cy)], fill=INK, width=2)
    # タイトル
    draw_spaced(d, "莫妄想", 118, 214, font(120), INK, 22)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "事実に、物語を足さない", font=font(36), fill=INK)
    return _save(img, "makumouzou_cover.png")

# ---- 水月空華(有料・単発): 水面の上の月と、さざ波に崩れる水月、空に浮かぶ五点の花 ----
def suigetsukuuge():
    import math as _m
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cx, water = 975, 340
    r = 46
    # 月(上)
    d.ellipse([cx - r, water - 150 - r, cx + r, water - 150 + r], outline=INK, width=2)
    # 水面
    d.line([(cx - 200, water), (cx + 200, water)], fill=INK, width=1)
    # 水月: 横向きの短い線の重なりで、さざ波に崩れた月を描く
    for i, dy in enumerate(range(18, 18 + 2 * r, 9)):
        half = int(_m.sqrt(max(r * r - (dy - 18 - r) ** 2, 0)))
        if half < 6:
            continue
        shift = (8 if i % 2 == 0 else -8)
        d.line([(cx - half + shift, water + dy), (cx + half + shift, water + dy)], fill=ACCENT, width=2)
    # 空華: 何もない空に浮かぶ五点の花
    fx, fy, fr = cx + 150, water - 210, 16
    for k in range(5):
        a = _m.radians(-90 + k * 72)
        px, py = fx + fr * _m.cos(a), fy + fr * _m.sin(a)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=ACCENT)
    # タイトル
    draw_spaced(d, "水月空華", 118, 214, font(100), INK, 16)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "消えると知って、手を尽くす", font=font(36), fill=INK)
    return _save(img, "suigetsukuuge_cover.png")

# ---- 吹毛剣(有料・単発): 刃に触れた一本の毛が二つに分かれ、下に砥石が置かれる ----
def suimouken():
    import math as _m
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # 刃: 右上がりの細い長い線(刃先側)と、背の平行線
    x0, y0, x1, y1 = 760, 420, 1170, 230
    d.line([(x0, y0), (x1, y1)], fill=INK, width=3)
    d.line([(x0 + 4, y0 + 14), (x1 - 30, y1 + 26)], fill=INK, width=1)
    # 柄
    d.line([(x0 - 70, y0 + 32), (x0, y0)], fill=INK, width=9)
    # 吹かれて刃に触れ、二つに分かれた毛
    mx, my = 1000, 309
    def hair(pts):
        d.line(pts, fill=ACCENT, width=2)
    hair([(mx - 64, my - 96), (mx - 44, my - 66), (mx - 26, my - 38), (mx - 10, my - 14)])
    hair([(mx + 6, my + 12), (mx + 20, my + 40), (mx + 30, my + 74), (mx + 34, my + 106)])
    # 砥石
    d.rectangle([800, 500, 1100, 528], outline=INK, width=2)
    d.line([(820, 514), (1080, 514)], fill=ACCENT, width=1)
    # タイトル
    draw_spaced(d, "吹毛剣", 118, 214, font(104), INK, 20)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "使ったら、すぐ研ぐ", font=font(36), fill=INK)
    return _save(img, "suimouken_cover.png")

# ---- 惺惺着(有料・単発): 開いた目と、左から届く呼びかけ・右へ返る応答の波 ----
def seiseijaku():
    import math as _m
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cx, cy = 960, 330
    # 目: 上下二本の弧で開いた目の輪郭
    w, h = 150, 62
    top = [(cx + w * _m.cos(_m.radians(a)), cy - h * _m.sin(_m.radians(a))) for a in range(0, 181, 3)]
    bot = [(cx + w * _m.cos(_m.radians(a)), cy + h * _m.sin(_m.radians(a))) for a in range(0, 181, 3)]
    d.line(top, fill=INK, width=2)
    d.line(bot, fill=INK, width=2)
    # 瞳(醒めている一点)
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=INK, width=2)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=ACCENT)
    # 呼びかけ(左)と応答(右)の弧
    for i, rr in enumerate((40, 62, 84)):
        lx = cx - w - 30
        d.arc([lx - rr, cy - rr, lx + rr, cy + rr], 140, 220, fill=ACCENT, width=2)
        rx = cx + w + 30
        d.arc([rx - rr, cy - rr, rx + rr, cy + rr], -40, 40, fill=INK, width=1 if i else 2)
    # タイトル
    draw_spaced(d, "惺惺着", 118, 214, font(104), INK, 20)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "目を覚ましておれ", font=font(36), fill=INK)
    return _save(img, "seiseijaku_cover.png")

# ---- 一行三昧(有料・単発): 何度も途切れながら、一本にまっすぐ通る線 ----
def ichigyozanmai():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    y = 335
    xs = [(700, 790), (812, 880), (902, 1010), (1032, 1080), (1102, 1190)]
    for a, b in xs:
        d.line([(a, y), (b, y)], fill=INK, width=3)
    # 途切れ目に入る短い割り込み(上下の小さな縦線)
    for i, (a, b) in enumerate(xs[:-1]):
        gx = (b + xs[i + 1][0]) // 2
        dy = -26 if i % 2 == 0 else 26
        d.line([(gx, y + dy - 12), (gx, y + dy + 12)], fill=ACCENT, width=2)
    # 線の下に、まっすぐ通る細い一本(直心)
    d.line([(700, y + 70), (1190, y + 70)], fill=ACCENT, width=1)
    # タイトル
    draw_spaced(d, "一行三昧", 118, 214, font(100), INK, 16)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "途切れても、まっすぐに", font=font(36), fill=INK)
    return _save(img, "ichigyozanmai_cover.png")

# ---- 遍界不曽蔵(有料・単発): 等しく並ぶ粒の中に、はじめから混じっている一粒 ----
def henkaifusanzou():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    x0, y0, step, rad = 790, 185, 60, 11
    for row in range(6):
        for col in range(7):
            x, y = x0 + col * step, y0 + row * step
            box = [x - rad, y - rad, x + rad, y + rad]
            if (row, col) == (3, 4):
                d.ellipse(box, fill=ACCENT)
            else:
                d.ellipse(box, outline=INK, width=2)
    # タイトル(五文字のため一段小さく)
    draw_spaced(d, "遍界不曽蔵", 118, 222, font(92), INK, 12)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "全部、棚にあります", font=font(36), fill=INK)
    return _save(img, "henkaifusanzou_cover.png")

# ---- 温故知新(有料・単発): 古い円環を尋ね直し、そこから新しい一本が分かれ出る ----
def onkochishin():
    import math as _m
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cx, cy, r = 900, 330, 150
    # 故: 古い円環(尋ね直す対象)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=2)
    # 探り直す起点(円周上の一点。中心から見て右斜め上の方向)
    a0 = _m.radians(-25)
    sx, sy = cx + r * _m.cos(a0), cy + r * _m.sin(a0)
    d.ellipse([sx - 7, sy - 7, sx + 7, sy + 7], fill=INK)
    # 新: 中心から起点を通り、そのまま外側へ抜ける一本の直線(知新・師となって手渡す先)
    ex, ey = cx + 280 * _m.cos(a0), cy + 280 * _m.sin(a0)
    d.line([(sx, sy), (ex, ey)], fill=ACCENT, width=2)
    d.polygon([(ex, ey), (ex - 12 * _m.cos(a0) + 7 * _m.sin(a0), ey - 12 * _m.sin(a0) - 7 * _m.cos(a0)),
               (ex - 12 * _m.cos(a0) - 7 * _m.sin(a0), ey - 12 * _m.sin(a0) + 7 * _m.cos(a0))], fill=ACCENT)
    # タイトル
    draw_spaced(d, "温故知新", 118, 214, font(100), INK, 16)
    d.line([(126, 372), (300, 372)], fill=ACCENT, width=3)
    d.text((126, 404), "以て、師と為るべし", font=font(38), fill=INK)
    return _save(img, "onkochishin_cover.png")

# ---- 二十四節気シリーズ(無料・連載): シリーズ見出し + 24分割の年輪 ----
CYCLE = ["立春","雨水","啓蟄","春分","清明","穀雨","立夏","小満","芒種","夏至","小暑","大暑",
         "立秋","処暑","白露","秋分","寒露","霜降","立冬","小雪","大雪","冬至","小寒","大寒"]

def _load_schedule():
    rows = {}
    with open(os.path.join(ROOT, "data", "sekki_schedule.tsv"), encoding="utf-8") as fh:
        for line in fh:
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            c = line.rstrip("\n").split("\t")
            # slug, 節気, よみ, 概算日, カバー一言, 季節メモ
            rows[c[0]] = {"term": c[1], "yomi": c[2], "date": c[3], "phrase": c[4]}
    return rows

def sekki(slug):
    row = _load_schedule()[slug]
    term, yomi, phrase = row["term"], row["yomi"], row["phrase"]
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # シリーズ帯(侘び寂びには無い差別化)
    d.line([(70, 74), (1210, 74)], fill=ACCENT, width=2)
    draw_spaced(d, "二十四節気", 70, 92, font(34), ACCENT, 10)
    d.text((70, 150), "── 季節のことば", font=font(24), fill=INK)
    # 24分割の年輪(立春を上、時計回り。該当節気をアクセント)
    cx, cy = 980, 360
    R_out, R_in, R_hi = 182, 150, 128
    d.ellipse([cx-R_out, cy-R_out, cx+R_out, cy+R_out], outline=INK, width=1)
    idx = CYCLE.index(term)
    for i in range(24):
        th = math.radians(i * 15)
        sx, sy = cx + R_in*math.sin(th), cy - R_in*math.cos(th)
        ex, ey = cx + R_out*math.sin(th), cy - R_out*math.cos(th)
        if i == idx:
            hx, hy = cx + R_hi*math.sin(th), cy - R_hi*math.cos(th)
            d.line([(hx, hy), (ex, ey)], fill=ACCENT, width=5)
            d.ellipse([ex-9, ey-9, ex+9, ey+9], fill=ACCENT)
        else:
            d.line([(sx, sy), (ex, ey)], fill=INK, width=2)
    # 節気名(主役)
    draw_spaced(d, term, 74, 300, font(150), INK, 20)
    d.line([(80, 496), (250, 496)], fill=ACCENT, width=3)
    d.text((80, 522), f"{yomi} ── {phrase}", font=font(36), fill=INK)
    return _save(img, f"sekki_{slug}_cover.png")

def main(argv):
    if len(argv) >= 2 and argv[1] == "wabisabi":
        wabisabi()
    elif len(argv) >= 2 and argv[1] == "shuhari":
        shuhari()
    elif len(argv) >= 2 and argv[1] == "negcap":
        negcap()
    elif len(argv) >= 2 and argv[1] == "taikibansei":
        taikibansei()
    elif len(argv) >= 2 and argv[1] == "yuyujiteki":
        yuyujiteki()
    elif len(argv) >= 2 and argv[1] == "chisoku":
        chisoku()
    elif len(argv) >= 2 and argv[1] == "saiougauma":
        saiougauma()
    elif len(argv) >= 2 and argv[1] == "johakyu":
        johakyu()
    elif len(argv) >= 2 and argv[1] == "shoshin":
        shoshin()
    elif len(argv) >= 2 and argv[1] == "suikou":
        suikou()
    elif len(argv) >= 2 and argv[1] == "onkochishin":
        onkochishin()
    elif len(argv) >= 2 and argv[1] == "meikyoshisui":
        meikyoshisui()
    elif len(argv) >= 2 and argv[1] == "mennankenhokuto":
        mennankenhokuto()
    elif len(argv) >= 2 and argv[1] == "reidanjichi":
        reidanjichi()
    elif len(argv) >= 2 and argv[1] == "sottakudouji":
        sottakudouji()
    elif len(argv) >= 2 and argv[1] == "bujikorekinin":
        bujikorekinin()
    elif len(argv) >= 2 and argv[1] == "zengosaidan":
        zengosaidan()
    elif len(argv) >= 2 and argv[1] == "nyunanshin":
        nyunanshin()
    elif len(argv) >= 2 and argv[1] == "makumouzou":
        makumouzou()
    elif len(argv) >= 2 and argv[1] == "suigetsukuuge":
        suigetsukuuge()
    elif len(argv) >= 2 and argv[1] == "suimouken":
        suimouken()
    elif len(argv) >= 2 and argv[1] == "seiseijaku":
        seiseijaku()
    elif len(argv) >= 2 and argv[1] == "ichigyozanmai":
        ichigyozanmai()
    elif len(argv) >= 2 and argv[1] == "henkaifusanzou":
        henkaifusanzou()
    elif len(argv) >= 3 and argv[1] == "sekki":
        sekki(argv[2])
    else:
        raise SystemExit(__doc__)

if __name__ == "__main__":
    main(sys.argv)

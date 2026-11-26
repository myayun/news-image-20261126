#!/usr/bin/env python3
"""Build the news-image-20261126 entry image.

Deterministic: Pillow only, no network, no randomness, no timestamps.
Output: entry_v1.png, exactly 1024x1024, PNG, at most 1 MiB.
All facts come from NEWS_BRIEF.md in this folder.
"""
import io
import os

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.expanduser("~/workspace/makefun-news-image-20261126")
ILL_DIR = os.path.join(BASE, "assets", "illustrations")
OUT = os.path.join(BASE, "entry_v1.png")
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

W = H = 1024
MARGIN = 28
CW = W - 2 * MARGIN  # 968 content width
MAX_BYTES = 1048576

NAVY = (22, 35, 63)
CREAM = (251, 248, 241)
INK = (26, 26, 26)
BODY = (60, 60, 60)
MUTED = (90, 90, 90)
RED = (185, 28, 28)
GREEN = (30, 122, 52)
GOLD = (232, 184, 75)
RULE = (216, 210, 196)
WHITE = (255, 255, 255)


def font(bold, size):
    return ImageFont.truetype(FONT_B if bold else FONT_R, size)


def crop_fill(path, box_w, box_h, quantize_colors=None):
    """Center-crop an image to the box aspect ratio, then resize to the box."""
    im = Image.open(path).convert("RGB")
    target_ratio = box_w / box_h
    iw, ih = im.size
    if iw / ih > target_ratio:
        new_w = int(ih * target_ratio)
        x0 = (iw - new_w) // 2
        im = im.crop((x0, 0, x0 + new_w, ih))
    else:
        new_h = int(iw / target_ratio)
        y0 = (ih - new_h) // 2
        im = im.crop((0, y0, iw, y0 + new_h))
    im = im.resize((box_w, box_h), Image.LANCZOS)
    if quantize_colors:
        im = im.quantize(colors=quantize_colors, method=Image.MEDIANCUT).convert("RGB")
    return im


def line_h(fnt, spacing=1.18):
    asc, desc = fnt.getmetrics()
    return int((asc + desc) * spacing)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap. Returns a list of lines that each fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if not cur or draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_w, fill, spacing=1.18):
    lh = line_h(fnt, spacing)
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def draw_brief(draw, lead, rest, x, y, max_w, f_bold, f_reg, spacing=1.18):
    """Draw one sidebar brief: bold navy lead-in, then regular text, word-wrapped."""
    segs = [(w, f_bold, NAVY) for w in lead.split()] + [
        (w, f_reg, INK) for w in rest.split()
    ]
    lines, cur, cur_w = [], [], 0.0
    for word, f, fill in segs:
        ww = draw.textlength(word, font=f)
        add = ww if not cur else draw.textlength(" ", font=f) + ww
        if cur and cur_w + add > max_w:
            lines.append(cur)
            cur, cur_w = [(word, f, fill)], ww
        else:
            cur.append((word, f, fill))
            cur_w += add
    if cur:
        lines.append(cur)
    lh = line_h(f_reg, spacing)
    for ln in lines:
        cx = x
        for i, (word, f, fill) in enumerate(ln):
            draw.text((cx, y), word, font=f, fill=fill)
            cx += draw.textlength(word, font=f)
            if i < len(ln) - 1:
                cx += draw.textlength(" ", font=f)
        y += lh
    return y


def build(quantize_colors=None):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # --- Masthead (navy band) ---
    d.rectangle([0, 0, W, 98], fill=NAVY)
    d.rectangle([0, 98, W, 102], fill=RED)
    d.text((MARGIN, 12), "Thursday 26 November 2026", font=font(True, 46), fill=WHITE)
    d.text((MARGIN, 70), "WORLD NEWS IN ONE IMAGE", font=font(True, 18), fill=GOLD)

    y0 = 112
    lead_x, lead_w = MARGIN, 632
    side_x, side_w = 676, 320

    # --- Lead block ---
    lead_img = crop_fill(os.path.join(ILL_DIR, "lead.png"), lead_w, 256, quantize_colors)
    img.paste(lead_img, (lead_x, y0))
    d.rectangle([lead_x, y0, lead_x + lead_w - 1, y0 + 256 - 1], outline=RULE, width=1)
    y = y0 + 256 + 10
    y = draw_wrapped(
        d, "TRUMP'S TARIFF BLITZ HITS 14 ECONOMIES", font(True, 35),
        lead_x, y, lead_w, INK, spacing=1.12,
    )
    y += 2
    y = draw_wrapped(
        d,
        "Washington proposes country-specific tariffs on 14 partners after an "
        "eight-month probe \u2014 proposed only, not yet in effect.",
        font(False, 18), lead_x, y, lead_w, BODY, spacing=1.18,
    )
    y += 6
    stats = [
        ("14", "ECONOMIES HIT"),
        ("35%", "VIETNAM (MAX)"),
        ("25%", "INDIA (MAX)"),
        ("20%", "CHINA (MAX)"),
    ]
    f_num, f_lab = font(True, 36), font(True, 13)
    cell_w = lead_w // 4
    for i, (num, lab) in enumerate(stats):
        cx = lead_x + i * cell_w
        d.text((cx, y), num, font=f_num, fill=RED)
        d.text((cx, y + line_h(f_num, 1.0)), lab, font=f_lab, fill=MUTED)
    lead_end = y + line_h(f_num, 1.0) + line_h(f_lab, 1.0)

    # --- Sidebar: THE DAY IN BRIEF ---
    sy = y0
    d.text((side_x, sy), "THE DAY IN BRIEF", font=font(True, 19), fill=NAVY)
    sy += line_h(font(True, 19), 1.1) + 2
    d.line([(side_x, sy), (side_x + side_w, sy)], fill=RULE, width=2)
    sy += 6
    briefs = [
        ("AI SELLOFF",
         "Nasdaq near bear market; Nvidia \u22123.9% to $149.30; S&P Global may cut its rating."),
        ("UKRAINE",
         "Five Russian jets hit at Savasleyka; Kyiv struck by ballistic missiles."),
        ("IRAN",
         "US tells citizens to leave as war fears grow."),
        ("SPACE",
         "FCC approves SpaceX plan for 1M orbital-data-center satellites."),
        ("NORTH KOREA",
         "Kim vows wider tactical nuclear deployment; Swiss diplomat expelled."),
        ("THANKSGIVING",
         "Macy's postpones 100th parade for first time over storm winds."),
        ("COLOMBIA",
         "Police free 76 supermarket hostages after 17-hour siege in Cartagena."),
        ("FOOTBALL",
         "Liverpool beat Club Brugge 3-0 in the Champions League."),
    ]
    f_bb, f_br = font(True, 14), font(False, 14)
    for lead, rest in briefs:
        sy = draw_brief(d, lead, rest, side_x, sy, side_w, f_bb, f_br)
        sy += 7
    side_end = sy - 7

    # vertical rule between lead and sidebar
    d.line([(668, y0), (668, max(lead_end, side_end))], fill=RULE, width=2)

    # --- Hero cards ---
    hy = max(lead_end, side_end) + 12
    d.line([(MARGIN, hy - 8), (W - MARGIN, hy - 8)], fill=RULE, width=2)
    card_w = (CW - 2 * 14) // 3
    heroes = [
        ("hero-cairo.png",
         "TANKER FIRE KILLS 31 ON CAIRO RING ROAD",
         "Fuel tanker overturned and burst into flames on the ring road; about 21 hurt.",
         "BBC \u2014 26 NOV"),
        ("hero-refinery.png",
         "HOUTHIS ATTACK SAUDI PORTS, RAS TANURA REFINERY",
         "Saudi Arabia downed drones and missiles; wealth-fund tower strike injured 11.",
         "AL JAZEERA \u2014 26 NOV"),
        ("hero-tiangong.png",
         "FIRST PAKISTANI ASTRONAUT ON TIANGONG",
         "Muhammad Zeeshan Ali \u2014 first foreign national on China's station.",
         "GUARDIAN \u2014 26 NOV"),
    ]
    f_hh, f_hl, f_src = font(True, 19), font(False, 14), font(True, 12)
    hero_end = hy
    for i, (fn, head, line, src) in enumerate(heroes):
        cx = MARGIN + i * (card_w + 14)
        im = crop_fill(os.path.join(ILL_DIR, fn), card_w, 108, quantize_colors)
        img.paste(im, (cx, hy))
        d.rectangle([cx, hy, cx + card_w - 1, hy + 108 - 1], outline=RULE, width=1)
        cy = hy + 108 + 7
        cy = draw_wrapped(d, head, f_hh, cx, cy, card_w, INK, spacing=1.12)
        cy += 2
        cy = draw_wrapped(d, line, f_hl, cx, cy, card_w, BODY, spacing=1.15)
        cy += 4
        d.text((cx, cy), src, font=f_src, fill=RED)
        cy += line_h(f_src, 1.0)
        hero_end = max(hero_end, cy)

    # --- Markets strip: WEDNESDAY'S CLOSE ---
    my = hero_end + 10
    d.line([(MARGIN, my - 7), (W - MARGIN, my - 7)], fill=RULE, width=2)
    d.text((MARGIN, my), "WEDNESDAY'S CLOSE", font=font(True, 16), fill=NAVY)
    my += line_h(font(True, 16), 1.1) + 6
    markets = [
        ("S&P 500", "7,182.78", "\u22120.25%", False),
        ("Nasdaq", "23,585.80", "\u22120.62%", False),
        ("Dow", "50,182.95", "+0.33%", True),
        ("FTSE 100", "10,426.94", "\u22120.38%", False),
        ("Gold", "$3,549.00", "\u22120.36%", False),
        ("Brent", "$90.31", "\u22121.19%", False),
        ("EUR/USD", "1.0975", None, None),
        ("Bitcoin", "$59,598", "\u22120.91%", False),
    ]
    f_mn, f_mv, f_mc = font(True, 13), font(True, 16), font(True, 12)
    mcell_w = CW // 4
    for idx, (name, val, chg, up) in enumerate(markets):
        r, c = divmod(idx, 4)
        cx = MARGIN + c * mcell_w
        baseline = my + r * 26 + 18
        x = cx
        d.text((x, baseline), name, font=f_mn, fill=MUTED, anchor="ls")
        x += d.textlength(name, font=f_mn) + 8
        d.text((x, baseline), val, font=f_mv, fill=INK, anchor="ls")
        x += d.textlength(val, font=f_mv) + 7
        if chg:
            d.text((x, baseline), chg, font=f_mc, fill=GREEN if up else RED, anchor="ls")
    market_end = my + 2 * 26

    # --- Footer ---
    fy = market_end + 10
    d.line([(MARGIN, fy), (W - MARGIN, fy)], fill=RULE, width=2)
    foot = "The world's news of Thursday 26 November 2026."
    f_foot = font(False, 15)
    tw = d.textlength(foot, font=f_foot)
    d.text(((W - tw) / 2, fy + 8), foot, font=f_foot, fill=MUTED)

    return img


def main():
    data = None
    for qc in (None, 256, 160, 96):
        img = build(qc)
        buf = io.BytesIO()
        img.save(buf, format="PNG", optimize=True)
        data = buf.getvalue()
        if len(data) <= MAX_BYTES:
            with open(OUT, "wb") as f:
                f.write(data)
            print(f"saved {OUT}: {len(data)} bytes (quantize={qc})")
            return
    with open(OUT, "wb") as f:
        f.write(data)
    print(f"WARNING: wrote {len(data)} bytes, still over {MAX_BYTES}")


if __name__ == "__main__":
    main()

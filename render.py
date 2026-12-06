#!/usr/bin/env python3
"""News Image 5 December 2026 — v4 "300px-first photo-front-page".

Builds entry.png (1024x1024) from the real photos in photos/ plus
typeset text. No network. Deterministic: same inputs -> same bytes.

Layout (1024x1024, paper #FBFAF3):
  masthead  | lead photo 976x280 (F-16) with headline band
  4 photos 235x150 (Kyiv, Gambia, Riyadh, Abu Dhabi) + big captions
  10 text briefs, 2 columns x 5 rows
  1-line footer (date proof + sources)
Minimum text size anywhere: 13 px. No text smaller than that exists.

The output file is named entry.png but holds JPEG bytes, which the
competition rules explicitly allow ("a PNG or a JPEG, told apart by
its first bytes; the name stays entry.png either way") and which keeps
the photo-heavy page under the 1 MiB limit.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (251, 250, 243)
INK = (17, 17, 17)
RED = (163, 18, 18)
GREY = (90, 88, 80)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(draw, text, fnt, max_w, max_lines):
    """Greedy word wrap. Raises if text needs more than max_lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if not cur:
                raise ValueError(f"single word too wide: {w!r}")
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        raise ValueError(f"text needs {len(lines)} lines (max {max_lines}): {text!r}")
    return lines


def cover(im, tw, th, fy=0.5, fx=0.5):
    """Resize + centre-crop to exactly tw x th, focus point (fx, fy)."""
    im = im.convert("RGB")
    w, h = im.size
    scale = max(tw / w, th / h)
    nw, nh = int(round(w * scale)), int(round(h * scale))
    im = im.resize((nw, nh), Image.LANCZOS)
    cx = int(fx * nw - tw / 2)
    cy = int(fy * nh - th / 2)
    cx = max(0, min(nw - tw, cx))
    cy = max(0, min(nh - th, cy))
    return im.crop((cx, cy, cx + tw, cy + th))


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "entry.png")
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)
    MX = 24                      # side margin
    CW = W - 2 * MX              # 976 content width

    # ---- masthead ----
    d.line([(MX, 12), (W - MX, 12)], fill=INK, width=3)
    mast = font(SERIF_B, 62)
    t = "THE WORLD TODAY"
    d.text(((W - d.textlength(t, font=mast)) / 2, 20), t, font=mast, fill=INK)
    date_f = font(SANS_B, 21)
    t = "SATURDAY, 5 DECEMBER 2026"
    d.text(((W - d.textlength(t, font=date_f)) / 2, 90), t, font=date_f, fill=INK)
    d.line([(MX, 118), (W - MX, 118)], fill=INK, width=2)

    # ---- lead photo: F-16, full width, headline band overlaid ----
    lead = cover(Image.open(os.path.join(HERE, "photos", "f16.jpg")), CW, 280, fy=0.55)
    page.paste(lead, (MX, 126))
    band = Image.new("RGBA", (CW, 82), (0, 0, 0, 208))
    page.paste(band, (MX, 324), band)
    d = ImageDraw.Draw(page)
    hl = font(SANS_B, 30)
    d.text((MX + 16, 332), "F-16 DOWN NEAR HORMUZ", font=hl, fill=(255, 255, 255))
    sub = font(SANS_R, 18)
    d.text((MX + 16, 368), "Pilot rescued by drone boat as U.S. probes friendly fire",
           font=sub, fill=(235, 235, 235))

    # ---- 4 photo stories ----
    photos = [
        ("kyiv.jpg", 0.5, 0.45, "UKRAINE", "12 KILLED, DAM HIT",
         "25 cruise missiles, 123 drones fired at Kyiv and the Kaniv dam"),
        ("barrow.jpg", 0.5, 0.40, "THE GAMBIA", "BARROW SEEKS 3RD TERM",
         "1,146,474 voters cast marbles in a tense presidential poll"),
        ("riyadh.jpg", 0.5, 0.5, "SAUDI ARABIA", "HOUTHI MISSILE DOWNED",
         "Saudi defences destroy a ballistic missile aimed at Riyadh"),
        ("hadjar.jpg", 0.5, 0.5, "ABU DHABI", "HADJAR'S FIRST POLE",
         "Red Bull rookie fastest in Abu Dhabi qualifying, 1:23.956"),
    ]
    PW, PH, GAP = 235, 150, 12
    kick_f, head_f, det_f = font(SANS_B, 13), font(SANS_B, 19), font(SANS_R, 14)
    y_photo, y_kick = 422, 578
    for i, (fname, fx, fy, kick, head, det) in enumerate(photos):
        x = MX + i * (PW + GAP)
        im = cover(Image.open(os.path.join(HERE, "photos", fname)), PW, PH, fy=fy, fx=fx)
        page.paste(im, (x, y_photo))
        d.text((x, y_kick), kick, font=kick_f, fill=RED)
        for j, ln in enumerate(fit_lines(d, head, head_f, PW, 2)):
            d.text((x, 596 + j * 22), ln, font=head_f, fill=INK)
        for j, ln in enumerate(fit_lines(d, det, det_f, PW, 2)):
            d.text((x, 642 + j * 17), ln, font=det_f, fill=(40, 40, 40))

    # ---- briefs ----
    d.line([(MX, 690), (W - MX, 690)], fill=INK, width=2)
    bh = font(SANS_B, 17)
    d.text((MX, 698), "THE DAY IN BRIEF", font=bh, fill=INK)
    briefs = [
        ("REKO DIQ: SIEGE ENDS, 8 HOSTAGES DEAD",
         "Pakistani forces free 1,000+ workers; all 7 attackers killed"),
        ("FORT HOOD: HASAN EXECUTED BY FIRING SQUAD",
         "First U.S. military execution since 1961; dead at 1:17 p.m. CT"),
        ("FUJIAN TUNNEL FIRE KILLS 26",
         "Truck blaze traps a bus in the Jikeng tunnel; 10 more hurt"),
        ("DOHA FORUM: GUTERRES BLASTS GAZA POLICY",
         "UN chief calls Gaza \u2018collective punishment\u2019 at Doha Forum"),
        ("GAZA FORCE COULD ENTER IN 30\u201360 DAYS",
         "Ceasefire \u2018barely holding\u2019; troops could deploy in 30\u201360 days"),
        ("BITCOIN CRASHES BELOW $50,000",
         "First time since August 2024; $3.6bn liquidated in a day"),
        ("TIANWEN-2 SAMPLES ASTEROID",
         "China\u2019s probe touches Kamo\u2019oalewa at 11:59 a.m. Beijing time"),
        ("CHELSEA THRASH LIVERPOOL 3\u20130",
         "Caicedo, Emegha and Estevao score; Barcola sent off"),
        ("SPICEJET GROUNDS ALL SCHEDULED FLIGHTS",
         "Cash-strapped carrier halts flying 5\u201310 Dec; charters continue"),
        ("GOLD NEARS $3,800 AN OUNCE",
         "Spot gold $3,795 on Saturday, up 1.9% as war fears rise"),
    ]
    bhl_f, bdt_f = font(SANS_B, 16), font(SANS_R, 14)
    col_w, col_x = 464, [MX, MX + 488]
    for i, (head, det) in enumerate(briefs):
        x = col_x[i % 2]
        y = 728 + (i // 2) * 46
        hl_lines = fit_lines(d, head, bhl_f, col_w, 1)
        d.text((x, y), hl_lines[0], font=bhl_f, fill=INK)
        dt_lines = fit_lines(d, det, bdt_f, col_w, 1)
        d.text((x, y + 19), dt_lines[0], font=bdt_f, fill=(40, 40, 40))

    # ---- footer: one-line date proof ----
    d.line([(MX, 972), (W - MX, 972)], fill=INK, width=2)
    ft = font(SANS_R, 13)
    t = ("Every story above happened or was first reported Saturday 5 December 2026"
         "  \u00b7  Sources: Reuters, AP, AFP, Xinhua, CNSA, Formula 1")
    if d.textlength(t, font=ft) > CW:
        raise ValueError("footer too wide")
    d.text(((W - d.textlength(t, font=ft)) / 2, 982), t, font=ft, fill=GREY)

    page.save(out_path, format="JPEG", quality=90, optimize=True)
    size = os.path.getsize(out_path)
    print(f"wrote {out_path}: {size} bytes")
    if size > 1048576:
        raise SystemExit("entry over 1 MiB!")


if __name__ == "__main__":
    main()

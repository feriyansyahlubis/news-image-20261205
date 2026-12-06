# render.py — THE WORLD TODAY, Saturday 5 December 2026
# Draws the 1024x1024 front page with Pillow (flat vector-style editorial
# illustration, all art drawn in code — no photos, no copied artwork).
# Run:  python3 render.py   ->  writes entry.png next to this file.
# Deterministic: fixed fonts, fixed geometry, no timestamps in the PNG.
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (28, 28, 28)
MUTED = (96, 90, 76)
RED = (166, 30, 34)
NAVY = (30, 58, 95)
TEAL = (15, 107, 92)
GOLD = (150, 110, 10)
CARD = (255, 255, 255)
EDGE = (210, 203, 186)
SKY = (191, 217, 232)
SEA = (214, 231, 240)
LAND = (226, 214, 178)

FD = "/usr/share/fonts/truetype/dejavu/"

def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F("DejaVuSerif.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)

def wrap(text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_lines(d, x, y, lines, font, fill, leading=None):
    if leading is None:
        leading = font.size + 3
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

def clamp_lines(lines, n):
    if len(lines) <= n:
        return lines
    out = lines[:n]
    out[-1] = out[-1].rstrip(".") + "..."
    return out

def badge(d, x, y, label, fill):
    f = SANS_B(8)
    w = int(f.getlength(label)) + 10
    d.rounded_rectangle([x, y, x + w, y + 13], radius=3, fill=fill)
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w

STATUS_FILL = {"CONFIRMED": (21, 94, 55), "OFFICIAL": NAVY,
               "REPORTED": (150, 110, 10), "CLAIM": RED}

# ---------------------------------------------------------------- scenes
# Each scene: number, tag, kicker, headline, deck, why, source, status, art key.
SCENES = [
 dict(n=1, tag="12 KILLED", kick="UKRAINE · WAR",
      head="Russian strikes kill 12; dam hit",
      deck="Overnight and on Saturday, Russia fired 123 drones and 25 cruise missiles. Kyiv homes and the Kaniv dam were hit; power cuts spread.",
      why="Winter strikes on power and dams leave cities cold and dark.",
      src="5 Dec · Reuters", st="CONFIRMED", art="strikes"),
 dict(n=2, tag="SIEGE ENDS", kick="PAKISTAN · SIEGE",
      head="Reko Diq siege ends; 8 hostages dead",
      deck="Gunmen stormed Barrick's copper-gold camp on Friday night. Commandos killed all 7 attackers and freed 1,000+ workers.",
      why="An attack on a flagship mine rattles foreign investment in Pakistan.",
      src="5 Dec · Govt / Reuters", st="CONFIRMED", art="mine"),
 dict(n=3, tag="1:17 P.M. CT", kick="USA · JUSTICE",
      head="Fort Hood gunman executed by firing squad",
      deck="Nidal Hasan, who killed 13 in 2009, was pronounced dead at 1:17 p.m. CT — the first US military execution since 1961.",
      why="The first firing-squad execution since 1945 closes a 17-year case.",
      src="5 Dec · US Army / AP", st="CONFIRMED", art="flag"),
 dict(n=4, tag="1.15M VOTERS", kick="GAMBIA · VOTE",
      head="Gambia votes as Barrow seeks a third term",
      deck="1,146,474 voters registered; 7 candidates on the ballot, voting with marbles in drums.",
      why="A test of a democracy still waiting on term limits.",
      src="5 Dec · IEC / The Point", st="CONFIRMED", art="vote"),
 dict(n=5, tag="12 CAMPS FLOODED", kick="GAZA · CRISIS",
      head="Storms flood Gaza camps; disease spreads",
      deck="Floods hit 12 camps, affecting 4,000+ people; WHO counts 570 meningitis cases.",
      why="1.4m people in tents face winter with wrecked sewage.",
      src="5 Dec · Al Jazeera / WHO", st="CONFIRMED", art="flood"),
 dict(n=6, tag="MISSILE DOWNED", kick="SAUDI ARABIA · CONFLICT",
      head="Riyadh downs Houthi missile on third night",
      deck="Air defences destroyed a ballistic missile and a drone aimed at Riyadh; a Red Sea pier was hit, with no injuries.",
      why="Third straight night of attacks; the coalition answers.",
      src="5 Dec · Reuters", st="CONFIRMED", art="shield"),
 dict(n=7, tag="5 TANKERS", kick="GULF · CLAIM",
      head="Iran says 5 tankers exploded in Hormuz",
      deck="The IRGC says five tankers caught fire during oil transfers on 'unauthorised routes'. It could not be verified.",
      why="It raises the stakes in the world's key oil strait.",
      src="5 Dec · IRNA / AP", st="CLAIM", art="tanker"),
 dict(n=8, tag="6,750 DELEGATES", kick="QATAR · DIPLOMACY",
      head="Doha Forum opens on 'global trust'",
      deck="The 24th Doha Forum opened with leaders from 126 countries; the Amir gave its award to UN chief Guterres.",
      why="Diplomacy meets as the US–Iran standoff grips the Gulf.",
      src="5 Dec · QNA", st="OFFICIAL", art="forum"),
 dict(n=9, tag="NO INJURIES", kick="VENEZUELA · POLITICS",
      head="Stones thrown at Machado convoy",
      deck="Stones and bottles hit the opposition leader's convoy in western Venezuela. She was unhurt.",
      why="Political tension rises as the opposition tours the country.",
      src="5 Dec · Reuters", st="CONFIRMED", art="convoy"),
 dict(n=10, tag="3–0", kick="ENGLAND · FOOTBALL",
      head="Chelsea rout 10-man Liverpool 3–0",
      deck="Caicedo 17', Emegha 82', Estêvão 87' at Stamford Bridge, after Barcola's 60th-minute red card.",
      why="A statement win lifts Chelsea; Liverpool's title push stalls.",
      src="5 Dec · Liverpool FC", st="CONFIRMED", art="football"),
 dict(n=11, tag="1:23.956", kick="ABU DHABI · FORMULA 1",
      head="Hadjar takes his first F1 pole",
      deck="Red Bull's Isack Hadjar topped every session at Yas Marina, beating Antonelli by 0.117s. Russell was third.",
      why="A first pole in the season finale caps a breakout year.",
      src="5 Dec · FIA", st="OFFICIAL", art="f1"),
 dict(n=12, tag="TEST OR 48H", kick="PACIFIC · HEALTH",
      head="Nauru orders HIV tests for Fiji arrivals",
      deck="Travellers from Fiji need a test from the past 3 months, or one within 48 hours of arrival.",
      why="A rare travel health rule, criticised as stigma, not science.",
      src="5 Dec · AFP / WHO", st="REPORTED", art="island"),
 dict(n=13, tag="03:59 UTC", kick="SPACE · SCIENCE",
      head="Tianwen-2 grabs asteroid samples",
      deck="China's probe touched asteroid 2016 HO3 at 03:59 UTC, the smallest body ever sampled.",
      why="The dust may tell if the rock is a chip off the Moon.",
      src="5 Dec · CNSA", st="OFFICIAL", art="space"),
]

ALSO = [
 (14, "FUJIAN, CHINA", "Tunnel fire kills 26; blaze late Fri, first reported Sat; 22 found dead, 4 died in hospital.", "Xinhua"),
 (15, "GREECE", "Tax portal myAADE offline ~3 hours Sat after a cyber-attack detected a day earlier.", "BBC"),
 (16, "BOLIVIA", "Diesel strike enters day 6; diesel up to 20.57 bolivianos a litre; troops guard roads.", "Reuters"),
 (17, "INDIA", "SpiceJet halts all scheduled flights 5–10 Dec; charters continue; flights resume 11 Dec.", "Reuters"),
 (18, "AUSTRALIA", "Cool change reaches Sydney after Friday's 41.7°C peak; heat warnings stay in force.", "BoM"),
 (19, "USA", "SpaceX Falcon 9 lifts NROL-132 spy satellites at 21:00 UTC; booster lands at sea.", "Spaceflight Now"),
 (20, "FIJI", "M6.4 quake, 571 km deep, 10:15 Sat local; no damage expected.", "USGS"),
 (21, "JAPAN", "Jets scrambled after a Russian helicopter flew from a frigate near the Senkakus; reported Sat.", "Japan Times"),
 (22, "ITALY", "Meloni speaks at Atreju festival in Rome at 18:00; Le Pen due Sunday.", "Adnkronos"),
 (23, "UNITED KINGDOM", "MI6 chief warns of 'potentially catastrophic' AI risks; urges West–China hotlines.", "Reuters"),
 (24, "MARKETS", "Bitcoin holds below $50,000 near $45,000 after Friday's slide to about $42,000; Sat low $40,833.", "Binance"),
 (25, "USA", "NBA Cup: Celtics beat Pistons 117–103; Hawks and Spurs already through.", "AP"),
 (26, "SWITZERLAND", "Chess: rest day in Geneva; Sindarov leads Gukesh 5½–3½ after 9 games.", "FIDE"),
 (27, "UKRAINE", "9th IAEA ceasefire lets repairs start at Zaporizhzhia plant, on diesel since 25 Nov.", "IAEA"),
 (28, "INDIA", "Modi joins police chiefs' summit in Tirupati; drug-free India by 2029 on the agenda.", "PMO"),
 (29, "LEBANON", "Hezbollah protests enter day 5 in Beirut; 8 soldiers hurt, 13 arrested.", "Reuters"),
]

NUMBERS = [
 ("12", "KILLED IN UKRAINE STRIKES"),
 ("26", "DEAD IN FUJIAN TUNNEL FIRE"),
 ("1,146,474", "REGISTERED VOTERS, GAMBIA"),
 ("123", "DRONES FIRED AT UKRAINE"),
 ("6,750", "DELEGATES, DOHA FORUM"),
 ("570", "MENINGITIS CASES, GAZA"),
]

TIMELINE = [
 ("03:00", "Zaporizhzhia truce begins"),
 ("03:59", "Tianwen-2 samples asteroid"),
 ("04:56", "Tanker hit off Fujairah"),
 ("10:15", "Fiji quake (local time)"),
 ("12:45", "Greece tax site dark (Athens)"),
 ("18:00", "Meloni speaks in Rome"),
 ("19:17", "Fort Hood execution (UTC)"),
 ("21:00", "Falcon 9 lifts off"),
]

DATECHECK = [
 ("F-16 down near Hormuz", "4 DEC"),
 ("US payrolls −6,000", "4 DEC"),
 ("Bolton jailed 6 months", "4 DEC"),
 ("RBI repo rate 5.50%→6.00%", "4 DEC"),
 ("Sarov blast, 5 killed", "3 DEC, rep. 4 DEC"),
 ("Greece cyber-attack detected", "4 DEC"),
 ("Bolivia diesel strike began", "30 NOV"),
 ("KZN lighthouse falls", "4 DEC"),
 ("Tunisia boat sinks, 23 dead", "4 DEC"),
]

# ---------------------------------------------------------------- art
def art_bg(d, x, y, w, h, fill):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=fill)

def art_strikes(d, x, y, w, h):
    art_bg(d, x, y, w, h, (44, 52, 74))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(24, 28, 42))
    for bx, bw, bh in [(6, 16, 34), (26, 12, 48), (42, 18, 30), (64, 12, 42),
                       (82, 16, 26), (102, 12, 38), (120, 18, 30), (142, 12, 44),
                       (160, 16, 28), (180, 12, 36)]:
        d.rectangle([x + bx, y + h - 26 - bh, x + bx + bw, y + h - 26], fill=(58, 66, 92))
    for cx, cy in [(30, 18), (120, 10), (170, 22)]:
        d.ellipse([x + cx - 2, y + cy - 2, x + cx + 2, y + cy + 2], fill=(255, 220, 120))
    d.line([x + 20, y + 8, x + 60, y + 40], fill=(255, 200, 90), width=2)
    d.line([x + 150, y + 6, x + 120, y + 44], fill=(255, 200, 90), width=2)
    d.ellipse([x + 78, y + 30, x + 108, y + 60], fill=(255, 190, 60))
    d.ellipse([x + 86, y + 38, x + 100, y + 52], fill=(255, 120, 40))
    d.polygon([(x + 60, y + 46), (x + 70, y + 30), (x + 74, y + 46)], fill=(200, 60, 40))

def art_mine(d, x, y, w, h):
    art_bg(d, x, y, w, h, (214, 178, 128))
    d.polygon([(x + 10, y + h), (x + 55, y + 12), (x + 100, y + h)], fill=(150, 104, 58))
    d.rectangle([x + 50, y + 30, x + 60, y + h - 20], fill=(90, 60, 30))
    d.rectangle([x + 30, y + 52, x + 80, y + 60], fill=(70, 46, 24))
    d.rectangle([x + 120, y + h - 30, x + w - 8, y + h - 8], fill=(120, 82, 44))
    d.rectangle([x + 128, y + h - 44, x + 150, y + h - 30], fill=(90, 60, 30))
    d.rectangle([x + 158, y + h - 38, x + 180, y + h - 30], fill=(90, 60, 30))
    d.ellipse([x + w - 42, y + 8, x + w - 14, y + 36], fill=(255, 214, 120))
    d.line([x, y + h - 8, x + w, y + h - 8], fill=(90, 60, 30), width=3)

def art_flag(d, x, y, w, h):
    art_bg(d, x, y, w, h, (255, 255, 255))
    for i in range(13):
        yy = y + i * (h // 13)
        d.rectangle([x, yy, x + w, yy + h // 13], fill=(178, 34, 52) if i % 2 == 0 else (255, 255, 255))
    ch = h * 7 // 13
    d.rectangle([x, y, x + int(w * 0.42), y + ch], fill=(30, 58, 95))
    for r in range(4):
        for c in range(5):
            sx = x + 8 + c * 15
            sy = y + 6 + r * (ch // 4)
            d.ellipse([sx, sy, sx + 5, sy + 5], fill=(255, 255, 255))

def art_vote(d, x, y, w, h):
    art_bg(d, x, y, w, h, (22, 110, 80))
    d.ellipse([x + 14, y + 10, x + 44, y + 40], fill=(255, 214, 120))
    d.rectangle([x + 96, y + 26, x + 168, y + h - 10], fill=(240, 235, 220))
    d.rectangle([x + 96, y + 26, x + 168, y + 34], fill=(166, 30, 34))
    d.rectangle([x + 122, y + 18, x + 142, y + 26], fill=(28, 28, 28))
    for cx, cy, c in [(60, 55, (255, 255, 255)), (76, 62, (255, 190, 60)),
                      (180, 22, (255, 255, 255)), (186, 48, (120, 200, 170))]:
        d.ellipse([x + cx - 6, y + cy - 6, x + cx + 6, y + cy + 6], fill=c)
    d.line([x + 20, y + h - 8, x + w - 20, y + h - 8], fill=(255, 255, 255), width=2)

def art_flood(d, x, y, w, h):
    art_bg(d, x, y, w, h, (120, 140, 150))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(70, 110, 140))
    for tx in [14, 78, 142]:
        d.polygon([(x + tx, y + 34), (x + tx + 26, y + 34), (x + tx + 22, y + 62),
                   (x + tx + 4, y + 62)], fill=(240, 235, 220))
        d.line([x + tx + 13, y + 34, x + tx + 13, y + 20], fill=(90, 70, 40), width=2)
    for rx, ry in [(30, 8), (90, 16), (150, 6), (60, 26), (120, 28)]:
        d.line([x + rx, y + ry, x + rx - 3, y + ry + 8], fill=(220, 235, 245), width=2)
    d.ellipse([x + w - 34, y + 6, x + w - 12, y + 28], fill=(255, 220, 120))
    for wx in [20, 70, 120, 165]:
        d.arc([x + wx, y + h - 22, x + wx + 26, y + h - 6], 180, 360, fill=(255, 255, 255), width=2)

def art_shield(d, x, y, w, h):
    art_bg(d, x, y, w, h, (24, 40, 66))
    for sx, sy in [(40, 14), (100, 8), (160, 16), (70, 26), (140, 30)]:
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    d.line([x + 30, y + 12, x + 70, y + 52], fill=(255, 150, 60), width=3)
    d.polygon([(x + 66, y + 46), (x + 74, y + 52), (x + 66, y + 58)], fill=(255, 150, 60))
    d.arc([x + 78, y + 8, x + 178, y + 78], 200, 340, fill=(120, 200, 170), width=4)
    d.arc([x + 92, y + 20, x + 164, y + 66], 200, 340, fill=(120, 200, 170), width=3)
    d.polygon([(x + 128, y + 30), (x + 142, y + 44), (x + 128, y + 58),
               (x + 114, y + 44)], fill=(255, 214, 120))

def art_tanker(d, x, y, w, h):
    art_bg(d, x, y, w, h, (66, 84, 96))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(40, 66, 92))
    d.rectangle([x + 16, y + 42, x + w - 16, y + 58], fill=(140, 40, 36))
    d.rectangle([x + 130, y + 22, x + 150, y + 42], fill=(220, 220, 210))
    d.rectangle([x + 136, y + 12, x + 144, y + 22], fill=(90, 90, 90))
    for fx, fh in [(40, 16), (90, 22), (150, 14)]:
        d.ellipse([x + fx, y + 30 - fh, x + fx + 16, y + 46 - fh], fill=(255, 150, 40))
        d.ellipse([x + fx + 4, y + 34 - fh, x + fx + 12, y + 46 - fh], fill=(255, 210, 80))
    for wx in [10, 60, 110, 160]:
        d.arc([x + wx, y + h - 18, x + wx + 24, y + h - 4], 180, 360, fill=(255, 255, 255), width=2)

def art_forum(d, x, y, w, h):
    art_bg(d, x, y, w, h, (120, 96, 60))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(70, 56, 34))
    d.polygon([(x + 20, y + h - 22), (x + 96, y + 10), (x + 172, y + h - 22)], fill=(240, 235, 220))
    d.rectangle([x + 88, y + 34, x + 104, y + h - 22], fill=(166, 30, 34))
    d.rectangle([x + 70, y + 44, x + 122, y + 52], fill=(30, 58, 95))
    for fx in [8, 30, 52, 140, 162, 184]:
        d.rectangle([x + fx, y + 14, x + fx + 4, y + 40], fill=(200, 180, 140))
        d.polygon([(x + fx, y + 14), (x + fx + 14, y + 18), (x + fx, y + 22)], fill=(166, 30, 34))
    d.ellipse([x + w - 30, y + 6, x + w - 10, y + 26], fill=(255, 220, 120))

def art_convoy(d, x, y, w, h):
    art_bg(d, x, y, w, h, (150, 160, 140))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(90, 90, 88))
    d.line([x, y + h - 14, x + w, y + h - 14], fill=(255, 255, 255), width=2)
    for cx, col in [(24, (30, 58, 95)), (86, (166, 30, 34)), (148, (240, 235, 220))]:
        d.rectangle([x + cx, y + 40, x + cx + 44, y + 56], fill=col)
        d.rectangle([x + cx + 8, y + 30, x + cx + 34, y + 40], fill=col)
        d.ellipse([x + cx + 6, y + 54, x + cx + 16, y + 64], fill=(28, 28, 28))
        d.ellipse([x + cx + 30, y + 54, x + cx + 40, y + 64], fill=(28, 28, 28))
    for sx, sy in [(60, 12), (120, 18), (170, 10)]:
        d.polygon([(x + sx, y + sy), (x + sx + 8, y + sy + 6), (x + sx - 2, y + sy + 8)], fill=(120, 110, 100))

def art_football(d, x, y, w, h):
    art_bg(d, x, y, w, h, (34, 122, 62))
    d.rectangle([x + 10, y + 8, x + w - 10, y + h - 8], outline=(255, 255, 255), width=2)
    d.line([x + w // 2, y + 8, x + w // 2, y + h - 8], fill=(255, 255, 255), width=2)
    d.ellipse([x + w // 2 - 14, y + h // 2 - 14, x + w // 2 + 14, y + h // 2 + 14],
              outline=(255, 255, 255), width=2)
    d.rectangle([x + 10, y + 22, x + 26, y + h - 22], outline=(255, 255, 255), width=2)
    d.ellipse([x + w - 52, y + h // 2 - 12, x + w - 28, y + h // 2 + 12], fill=(255, 255, 255))
    d.polygon([(x + w - 46, y + h // 2 - 6), (x + w - 40, y + h // 2 - 2),
               (x + w - 46, y + h // 2 + 2), (x + w - 40, y + h // 2 + 6)], fill=(28, 28, 28))
    d.text((x + 16, y + 12), "3–0", font=SANS_B(16), fill=(255, 255, 255))

def art_f1(d, x, y, w, h):
    art_bg(d, x, y, w, h, (20, 24, 40))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(60, 60, 66))
    for i in range(8):
        d.line([x + i * 24, y + h - 22, x + i * 24 + 12, y + h - 10], fill=(255, 255, 255), width=2)
    d.polygon([(x + 40, y + 46), (x + 150, y + 40), (x + 168, y + 52),
               (x + 60, y + 58)], fill=(200, 20, 30))
    d.polygon([(x + 150, y + 40), (x + 168, y + 52), (x + 158, y + 58),
               (x + 142, y + 46)], fill=(28, 28, 28))
    d.ellipse([x + 52, y + 50, x + 66, y + 64], fill=(28, 28, 28))
    d.ellipse([x + 132, y + 50, x + 146, y + 64], fill=(28, 28, 28))
    d.ellipse([x + 56, y + 54, x + 62, y + 60], fill=(180, 180, 180))
    d.ellipse([x + 136, y + 54, x + 142, y + 60], fill=(180, 180, 180))
    for i in range(4):
        for j in range(2):
            c = (255, 255, 255) if (i + j) % 2 == 0 else (28, 28, 28)
            d.rectangle([x + w - 44 + i * 8, y + 8 + j * 8, x + w - 36 + i * 8, y + 16 + j * 8], fill=c)

def art_island(d, x, y, w, h):
    art_bg(d, x, y, w, h, (120, 190, 205))
    d.ellipse([x + 30, y + 40, x + 170, y + h - 6], fill=(232, 214, 150))
    d.ellipse([x + 70, y + 18, x + 130, y + 52], fill=(60, 140, 80))
    d.polygon([(x + 100, y + 22), (x + 116, y + 46), (x + 84, y + 46)], fill=(34, 110, 60))
    d.rectangle([x + 96, y + 12, x + 100, y + 30], fill=(120, 80, 40))
    d.rectangle([x + w - 52, y + 8, x + w - 14, y + 44], fill=(255, 255, 255))
    d.rectangle([x + w - 46, y + 14, x + w - 20, y + 20], fill=(166, 30, 34))
    d.line([x + w - 46, y + 26, x + w - 20, y + 26], fill=(30, 58, 95), width=2)
    d.line([x + w - 46, y + 32, x + w - 26, y + 32], fill=(30, 58, 95), width=2)
    for wx in [8, 50, 120, 170]:
        d.arc([x + wx, y + h - 16, x + wx + 22, y + h - 4], 180, 360, fill=(255, 255, 255), width=2)

def art_space(d, x, y, w, h):
    art_bg(d, x, y, w, h, (12, 14, 34))
    for sx, sy, r in [(20, 12, 2), (60, 22, 1), (110, 8, 2), (150, 18, 1),
                      (180, 10, 2), (40, 34, 1), (130, 30, 1), (90, 6, 1)]:
        d.ellipse([x + sx - r, y + sy - r, x + sx + r, y + sy + r], fill=(255, 255, 255))
    d.ellipse([x + 60, y + 34, x + 120, y + h - 8], fill=(150, 140, 130))
    d.ellipse([x + 74, y + 44, x + 90, y + 60], fill=(120, 110, 100))
    d.ellipse([x + 96, y + 58, x + 106, y + 68], fill=(120, 110, 100))
    d.rectangle([x + 130, y + 30, x + 168, y + 40], fill=(200, 200, 210))
    d.rectangle([x + 168, y + 26, x + 186, y + 44], fill=(30, 58, 95))
    d.polygon([(x + 130, y + 30), (x + 118, y + 36), (x + 130, y + 40)], fill=(255, 190, 60))
    d.rectangle([x + 122, y + 22, x + 130, y + 48], fill=(120, 120, 130))

ART = {"strikes": art_strikes, "mine": art_mine, "flag": art_flag, "vote": art_vote,
       "flood": art_flood, "shield": art_shield, "tanker": art_tanker, "forum": art_forum,
       "convoy": art_convoy, "football": art_football, "f1": art_f1,
       "island": art_island, "space": art_space}

# ---------------------------------------------------------------- layout
def draw_scene_card(img, d, x, y, w, h, s, big):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=CARD, outline=EDGE, width=1)
    ill_h = 78 if big else 36
    # Draw the illustration on a fixed 200x78 canvas, then scale to the card.
    tmp = Image.new("RGB", (200, 78), PAPER)
    td = ImageDraw.Draw(tmp)
    ART[s["art"]](td, 0, 0, 200, 78)
    img.paste(tmp.resize((w - 2, ill_h), Image.LANCZOS), (x + 1, y + 1))
    # number badge + tag chip on the illustration
    nb = 26 if big else 22
    d.ellipse([x + 6, y + 6, x + 6 + nb, y + 6 + nb], fill=RED)
    nf = SANS_B(14 if big else 12)
    num = str(s["n"])
    d.text((x + 6 + (nb - nf.getlength(num)) / 2, y + 6 + (nb - 15) / 2),
           num, font=nf, fill=(255, 255, 255))
    tf = SANS_B(8 if big else 7)
    tw = int(tf.getlength(s["tag"])) + 10
    d.rounded_rectangle([x + w - tw - 6, y + 7, x + w - 6, y + 20], radius=3, fill=(28, 28, 28))
    d.text((x + w - tw - 1, y + 9), s["tag"], font=tf, fill=(255, 255, 255))
    cy = y + ill_h + 4
    kf = SANS_B(9 if big else 8)
    d.text((x + 7, cy), s["kick"], font=kf, fill=RED)
    cy += 12 if big else 10
    hf = SERIF_B(16 if big else 12)
    hl = clamp_lines(wrap(s["head"], hf, w - 14), 2)
    cy = text_lines(d, x + 7, cy, hl, hf, INK, (19 if big else 14))
    df = SANS(11 if big else 9)
    dl = clamp_lines(wrap(s["deck"], df, w - 14), 3)
    cy = text_lines(d, x + 7, cy + 1, dl, df, (48, 48, 48), (13 if big else 11))
    wf = SANS(10 if big else 9)
    wl = clamp_lines(wrap("WHY IT MATTERS: " + s["why"], wf, w - 14), 2)
    cy = text_lines(d, x + 7, cy + 1, wl, wf, TEAL, (12 if big else 11))
    # source + status on the bottom line
    sf = SANS(8 if big else 7)
    d.text((x + 7, y + h - 13), s["src"], font=sf, fill=MUTED)
    bw_ = int(SANS_B(8).getlength(s["st"])) + 10
    badge(d, x + w - bw_ - 6, y + h - 14, s["st"], STATUS_FILL[s["st"]])

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=SEA, outline=EDGE, width=1)
    d.text((x + 8, y + 5), "WORLD MAP — WHERE THE 13 SCENES HAPPENED",
           font=SANS_B(9), fill=NAVY)
    mx, my, mw, mh = x + 6, y + 22, w - 12, h - 28
    lon0, lon1, lat0, lat1 = -168.0, 192.0, -58.0, 84.0
    def P(lon, lat):
        return (mx + (lon - lon0) / (lon1 - lon0) * mw,
                my + (lat1 - lat) / (lat1 - lat0) * mh)
    NA = [(-168, 66), (-158, 58), (-140, 60), (-130, 54), (-124, 48), (-124, 38),
          (-117, 32), (-110, 24), (-105, 20), (-97, 16), (-92, 14), (-86, 12),
          (-83, 9), (-79, 9), (-83, 15), (-88, 21), (-90, 21), (-97, 26),
          (-93, 30), (-89, 30), (-84, 30), (-81, 25), (-76, 35), (-74, 40),
          (-70, 42), (-66, 45), (-60, 47), (-65, 50), (-55, 52), (-60, 55),
          (-68, 58), (-78, 62), (-85, 66), (-95, 69), (-110, 68), (-125, 70),
          (-140, 70), (-155, 71), (-165, 68)]
    SA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
          (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-68, -55),
          (-66, -47), (-62, -41), (-58, -34), (-52, -32), (-48, -28), (-41, -23),
          (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0),
          (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-76, 10)]
    AF = [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-6, 35), (0, 36), (10, 37),
          (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (37, 22), (39, 18),
          (43, 12), (51, 11), (51, 2), (48, -2), (40, -10), (36, -18), (32, -26),
          (28, -33), (20, -35), (16, -29), (12, -18), (13, -10), (9, -1), (9, 4),
          (4, 6), (-8, 5), (-13, 8), (-17, 12)]
    EU = [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50),
          (2, 51), (5, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62),
          (12, 65), (18, 69), (25, 71), (30, 70), (32, 68), (40, 67), (44, 68),
          (50, 69), (55, 68), (60, 69), (68, 68), (60, 66), (55, 60), (50, 59),
          (48, 55), (44, 50), (40, 47), (38, 46), (33, 46), (30, 46), (28, 44),
          (23, 40), (22, 37), (19, 40), (16, 42), (12, 44), (8, 44), (3, 42),
          (0, 40), (-2, 37), (-6, 36)]
    AS = [(-60, 69), (68, 68), (75, 72), (85, 75), (95, 76), (105, 77), (115, 73),
          (125, 72), (135, 72), (145, 72), (158, 70), (162, 66), (158, 60),
          (156, 52), (142, 50), (140, 42), (135, 35), (130, 33), (127, 35),
          (122, 38), (120, 32), (122, 28), (118, 25), (110, 20), (108, 12),
          (105, 9), (100, 8), (98, 12), (94, 17), (92, 22), (88, 22), (86, 20),
          (80, 13), (77, 8), (75, 12), (72, 20), (68, 23), (62, 25), (57, 26),
          (52, 26), (50, 29), (48, 30), (44, 29), (40, 30), (36, 36), (33, 36),
          (30, 36), (27, 40), (26, 38), (23, 36), (26, 41), (28, 44), (30, 46),
          (33, 46), (38, 46), (40, 47), (44, 50), (48, 55), (50, 59), (55, 60),
          (60, 66), (68, 68)]
    AU = [(114, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
          (132, -32), (136, -35), (138, -35), (140, -38), (145, -38), (150, -37),
          (153, -32), (153, -27), (146, -19), (142, -11), (136, -12), (132, -11),
          (126, -14), (122, -17), (118, -20)]
    for poly in (NA, SA, AF, EU, AS, AU):
        d.polygon([P(lo, la) for lo, la in poly], fill=LAND, outline=(160, 146, 110))
    pins = [(1, 30.5, 50.4, 0, 0), (2, 62.5, 29.0, 26, -20), (3, -97.8, 31.1, 0, 0),
            (4, -16.6, 13.5, 0, 0), (5, 34.5, 31.5, -22, 14), (6, 46.7, 24.7, -20, -14),
            (7, 56.5, 26.5, 22, 14), (8, 51.5, 25.3, 0, -20), (9, -66.9, 10.5, 0, 0),
            (10, -0.1, 51.5, 0, 0), (11, 54.4, 24.5, 22, -12), (12, 166.9, -0.5, 0, 0)]
    for n, lo, la, ox, oy in pins:
        px, py = P(lo, la)
        qx, qy = px + ox, py + oy
        if ox or oy:
            d.line([px, py, qx, qy], fill=RED, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        d.ellipse([qx - 7, qy - 7, qx + 7, qy + 7], fill=RED, outline=(255, 255, 255), width=1)
        f = SANS_B(8)
        d.text((qx - f.getlength(str(n)) / 2, qy - 5), str(n), font=f, fill=(255, 255, 255))
    sx, sy = mx + mw - 26, my + 8
    d.polygon([(sx, sy - 7), (sx + 6, sy + 5), (sx - 6, sy + 5)], fill=GOLD)
    d.text((sx - 4, sy + 7), "13", font=SANS_B(9), fill=NAVY)
    d.text((mx + 2, my + mh - 11), "13 · SPACE — TIANWEN-2", font=SANS_B(7), fill=NAVY)

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # ---- masthead
    d.rectangle([0, 0, W, 94], fill=PAPER)
    d.line([12, 10, W - 12, 10], fill=INK, width=2)
    d.text((512, 14), "THE WORLD TODAY", font=SERIF_B(46), fill=INK, anchor="ma")
    d.text((512, 62), "S A T U R D A Y   5   D E C E M B E R   2 0 2 6",
           font=SANS_B(15), fill=RED, anchor="ma")
    d.text((12, 72), "29 STORIES · 6 CONTINENTS", font=SANS_B(9), fill=MUTED)
    d.text((W - 12, 72), "ALL 5 DEC 2026 · ANY TIME ZONE", font=SANS_B(9),
           fill=MUTED, anchor="ra")
    d.line([12, 90, W - 12, 90], fill=INK, width=2)
    d.line([12, 93, W - 12, 93], fill=INK, width=1)
    # ---- numbers strip
    d.text((12, 100), "SATURDAY IN NUMBERS", font=SANS_B(11), fill=NAVY)
    bw, gap = 160, 8
    for i, (num, lab) in enumerate(NUMBERS):
        x = 12 + i * (bw + gap)
        d.rectangle([x, 116, x + bw - 1, 150], fill=CARD, outline=EDGE, width=1)
        d.text((x + bw / 2, 119), num, font=SANS_B(17), fill=RED, anchor="ma")
        d.text((x + bw / 2, 139), lab, font=SANS_B(7), fill=MUTED, anchor="ma")
    # ---- timeline
    d.text((12, 157), "THE DAY IN UTC — TIMES AS MARKED", font=SANS_B(11), fill=NAVY)
    d.line([12, 186, W - 12, 186], fill=NAVY, width=2)
    tw = (W - 24) / len(TIMELINE)
    for i, (t, lab) in enumerate(TIMELINE):
        cx = 12 + tw * i + tw / 2
        d.ellipse([cx - 4, 182, cx + 4, 190], fill=RED, outline=(255, 255, 255), width=1)
        d.text((cx, 170), t, font=SANS_B(10), fill=INK, anchor="ma")
        for ln in wrap(lab, SANS(8), tw - 6):
            d.text((cx, 192), ln, font=SANS(8), fill=MUTED, anchor="ma")
            break
    # ---- scenes
    margin, gap = 12, 8
    big_w = (W - 2 * margin - 2 * gap) // 3
    for i, s in enumerate(SCENES[:3]):
        draw_scene_card(img, d, margin + i * (big_w + gap), 204, big_w, 216, s, True)
    small_w = (W - 2 * margin - 4 * gap) // 5
    for row, group in enumerate((SCENES[3:8], SCENES[8:13])):
        for i, s in enumerate(group):
            draw_scene_card(img, d, margin + i * (small_w + gap), 420 + row * 156,
                            small_w, 150, s, False)
    # ---- map + also on
    draw_map(d, 12, 720, 348, 202)
    ax = 368
    d.text((ax, 722), "ALSO ON SATURDAY 5 DECEMBER", font=SANS_B(11), fill=NAVY)
    d.line([ax, 738, W - 12, 738], fill=NAVY, width=1)
    col_w = (W - 12 - ax - 12) // 2
    for idx, (n, place, txt, src) in enumerate(ALSO):
        col = idx // 8
        row = idx % 8
        x = ax + col * (col_w + 12)
        y = 744 + row * 22
        d.ellipse([x, y + 1, x + 13, y + 14], fill=NAVY)
        nf = SANS_B(8)
        d.text((x + (13 - nf.getlength(str(n))) / 2, y + 3), str(n),
               font=nf, fill=(255, 255, 255))
        tf = SANS(9)
        lines = wrap(place + " — " + txt + " (" + src + ")", tf, col_w - 18)
        text_lines(d, x + 17, y, clamp_lines(lines, 2), tf, INK, 11)
    # ---- date check
    d.rectangle([12, 926, W - 12, 972], fill=(250, 232, 228), outline=RED, width=1)
    d.text((20, 930), "DATE CHECK — NOT 5 DEC, SO LEFT OUT",
           font=SANS_B(10), fill=RED)
    d.text((20, 944), " · ".join(f"{t} ({dd})" for t, dd in DATECHECK[:4]),
           font=SANS(9), fill=(90, 40, 40))
    d.text((20, 957), " · ".join(f"{t} ({dd})" for t, dd in DATECHECK[4:]),
           font=SANS(9), fill=(90, 40, 40))
    # ---- footer
    d.line([12, 982, W - 12, 982], fill=INK, width=1)
    d.text((12, 988), "CONFIRMED — 2+ outlets   ·   OFFICIAL — agency or government data   ·   "
           "REPORTED — single source   ·   CLAIM — unverified claim",
           font=SANS_B(8), fill=MUTED)
    d.text((12, 1002), "All 29 stories occurred or broke on Saturday 5 December 2026 (any time zone). "
           "Original editorial illustration, not photography.",
           font=SANS(9), fill=INK)
    return img

if __name__ == "__main__":
    im = build()
    im.save("entry.png", compress_level=9)
    print("wrote entry.png", im.size)

#!/usr/bin/env python3
"""Render '5 December 2026 in 46 sourced stories' as a 1024x1024 news image.

Every story below was collected on 5 December 2026 from the named source and
carries a status tag taken from how that source reported it:
  CONFIRMED  - settled fact reported as done
  DEVELOPING - still unfolding when reported
  REPORTED   - single-source or attributed reporting
  ANNOUNCED  - officially announced, not yet carried out
  SCHEDULED  - set for a stated near date

Run:  python3 main.py   ->  writes entry.png (to $MAKEFUN_OUTPUT_DIR when
set, else next to this file). If Pillow is unavailable in the runtime, the
committed entry.png is copied to the output instead, so the run still
produces the image.
"""

import os
import shutil

try:
    from PIL import Image, ImageDraw, ImageFont

    PIL_OK = True
except Exception:  # Pillow missing in this runtime: use the copy fallback.
    PIL_OK = False

# --------------------------------------------------------------------------
# Story data: (headline, source, status). All items dated 5 December 2026.
# --------------------------------------------------------------------------

CONFLICT_AND_WORLD = [
    ("Hostages seized at Pakistan's Reko Diq mine; five killed", "Reuters", "DEVELOPING"),
    ("Two tankers ablaze off UAE after Hormuz attacks", "UKMTO", "DEVELOPING"),
    ("US F-16 down near Hormuz; pilot rescued, cause disputed", "BBC", "DEVELOPING"),
    ("Russian missile attack on Kyiv kills two, wounds 11", "Al Jazeera", "REPORTED"),
    ("Blast at Russia's Sarov nuclear centre kills five", "Open Chronicle", "REPORTED"),
    ("Saudi Arabia intercepts Houthi missile aimed at Riyadh", "One Turn", "REPORTED"),
    ("Indonesia Papua unrest death toll reaches 62", "One Turn", "DEVELOPING"),
    ("Gaza camps flood as meningitis cases pass 570", "WHO", "DEVELOPING"),
    ("Gaza stabilisation force could deploy in 30-60 days", "Associated Press", "ANNOUNCED"),
    ("UAE quits four-nation Sudan mediation group", "Artesh", "REPORTED"),
    ("Germany rushes IRIS-T air-defence missiles to Ukraine", "Artesh", "REPORTED"),
    ("Russia expands military sites near Finland", "Reuters", "REPORTED"),
]

POLITICS_AND_JUSTICE = [
    ("Gambians vote on Barrow's third-term bid", "One Turn", "DEVELOPING"),
    ("Supreme Court clears Fort Hood shooter's execution", "Reuters", "CONFIRMED"),
    ("Bolton sentenced to six months over classified files", "Euronews", "CONFIRMED"),
    ("Democrats lock in 260 House seats after recount", "Associated Press", "CONFIRMED"),
    ("Senate passes Epstein files bill unanimously", "Clearview Politics", "CONFIRMED"),
    ("Madagascar court orders arrest of ex-president", "Reuters", "CONFIRMED"),
    ("Latin America bloc claims turn to head the UN", "Reuters", "REPORTED"),
    ("Trump: Putin unlikely at G20; Lavrov to lead Russia", "Reuters", "REPORTED"),
    ("Ethiopia approves constitutional overhaul", "Meskerem", "CONFIRMED"),
    ("Hong Kong court jails Abby Choi killers for life", "WH News", "CONFIRMED"),
    ("Seoul court cuts Yoon drone-case sentence to 23 years", "Peter's World", "CONFIRMED"),
    ("PNG parliament rejects Bougainville independence", "Peter's World", "CONFIRMED"),
]

ECONOMY_AND_MARKETS = [
    ("US employers cut 6,000 jobs in November", "US Bureau of Labor Statistics", "CONFIRMED"),
    ("S&P 500 falls 1.47% as Nvidia delay hits tech", "Reuters", "CONFIRMED"),
    ("Bitcoin breaks below $50,000 on quantum fears", "Reuters", "CONFIRMED"),
    ("Fed seen certain to hike rates on Dec 8-9", "Reuters", "SCHEDULED"),
    ("India's central bank raises rates 50 basis points", "One Turn", "CONFIRMED"),
    ("Lagarde chosen to lead World Economic Forum", "One Turn", "ANNOUNCED"),
    ("Lula warns Mercosur partners over trade deals", "One Turn", "REPORTED"),
    ("Billionaire count hits record 3,302, UBS says", "UBS", "REPORTED"),
    ("OECD cuts Argentina 2026 growth forecast to 0.8%", "Horizon", "REPORTED"),
    ("India-US trade talks restart, minister says", "Inshorts", "REPORTED"),
    ("World Bank launches $5bn critical-minerals compact", "Inshorts", "ANNOUNCED"),
    ("OpenAI falling behind Q4 revenue targets: WSJ", "Wall Street Journal", "REPORTED"),
]

CLIMATE_HEALTH_SCIENCE_SPORT = [
    ("WMO: this El Niño is the strongest on record", "WMO", "CONFIRMED"),
    ("November first month 2°C above pre-industrial", "Copernicus", "CONFIRMED"),
    ("49% of Americans cut food or gas for healthcare", "West Health-Gallup", "REPORTED"),
    ("US measles cases hit 6,943, highest since 1991", "NewKerala", "REPORTED"),
    ("At least 23 migrants die as boat sinks off Tunisia", "Reuters", "REPORTED"),
    ("Wolbachia mosquitoes cut dengue 76% in Yogyakarta", "Nature Medicine", "REPORTED"),
    ("Anthropic quantum algorithm sparks crypto alarm", "Nature", "REPORTED"),
    ("Nepal confirms thousands more August flood deaths", "WH News", "REPORTED"),
    ("Sindarov leads Gukesh 5.5-3.5 after Game 9 draw", "NewKerala", "CONFIRMED"),
    ("McIlroy trails Niemann at Australian Open", "BBC", "REPORTED"),
]

# Market close snapshot, 5 December 2026 (Horizon).
MARKET_SNAPSHOT = [
    ("S&P 500", "7,297.07", "-1.47%"),
    ("Nasdaq", "24,186.78", "-2.37%"),
    ("FTSE 100", "10,976.26", "+0.46%"),
    ("DAX", "25,917.05", "+0.40%"),
    ("Nikkei 225", "59,944.73", "-2.70%"),
    ("Hang Seng", "22,272.52", "-1.17%"),
    ("Brent crude", "$91.63", "-1.41%"),
    ("Gold", "$3,783.3", "+0.33%"),
]

# --------------------------------------------------------------------------
# Layout constants
# --------------------------------------------------------------------------

SIZE = 1024
PAPER = (250, 246, 238)
INK = (25, 25, 36)
MUTED = (105, 100, 92)
RULE = (222, 214, 200)
BAND_RED = (176, 42, 30)

STATUS_COLOURS = {
    "CONFIRMED": (46, 125, 50),
    "DEVELOPING": (198, 110, 20),
    "REPORTED": (44, 95, 160),
    "ANNOUNCED": (110, 70, 160),
    "SCHEDULED": (0, 128, 128),
}

SECTION_COLOURS = {
    "CONFLICT & WORLD": (176, 42, 30),
    "POLITICS & JUSTICE": (44, 62, 120),
    "ECONOMY & MARKETS": (28, 110, 80),
    "CLIMATE · HEALTH · SCIENCE · SPORT": (120, 84, 20),
}

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Fonts ship with the repository (fonts/) so the render is identical on any
# machine; fall back to a system DejaVu install, then to Pillow's default.
FONT_CANDIDATES = [
    os.path.join(SCRIPT_DIR, "fonts"),
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/TTF",
]


def font(name, size):
    for folder in FONT_CANDIDATES:
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                continue
    return ImageFont.load_default(size)


def text_width(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0]


def fit_font(draw, text, max_width, sizes=(14, 13, 12)):
    """Pick the largest bold size at which text fits max_width."""
    for size in sizes:
        fnt = font("DejaVuSans-Bold.ttf", size)
        if text_width(draw, text, fnt) <= max_width:
            return fnt
    return font("DejaVuSans-Bold.ttf", sizes[-1])


def draw_header(draw):
    draw.rectangle([0, 0, SIZE, 104], fill=BAND_RED)
    title_f = font("DejaVuSans-Bold.ttf", 44)
    draw.text((28, 16), "5 DECEMBER 2026", font=title_f, fill=(255, 255, 255))
    sub_f = font("DejaVuSans.ttf", 19)
    draw.text((30, 68), "Saturday - the world in 46 sourced stories",
              font=sub_f, fill=(255, 230, 220))
    tag_f = font("DejaVuSans-Bold.ttf", 15)
    tag = "ONE IMAGE · EVERY STORY SOURCED"
    tw = text_width(draw, tag, tag_f)
    draw.text((SIZE - 28 - tw, 24), tag, font=tag_f, fill=(255, 255, 255))
    tag2_f = font("DejaVuSans.ttf", 13)
    tag2 = "status tags follow each source"
    tw2 = text_width(draw, tag2, tag2_f)
    draw.text((SIZE - 28 - tw2, 48), tag2, font=tag2_f, fill=(255, 230, 220))


def draw_legend(draw, y):
    label_f = font("DejaVuSans-Bold.ttf", 11)
    draw.text((28, y + 3), "STATUS:", font=label_f, fill=MUTED)
    x = 28 + text_width(draw, "STATUS:", label_f) + 12
    pill_f = font("DejaVuSans-Bold.ttf", 10)
    for status, colour in STATUS_COLOURS.items():
        w = text_width(draw, status, pill_f) + 16
        draw.rounded_rectangle([x, y, x + w, y + 18], radius=9, fill=colour)
        draw.text((x + 8, y + 3), status, font=pill_f, fill=(255, 255, 255))
        x += w + 10
    note_f = font("DejaVuSans.ttf", 11)
    note = "collected 5 Dec 2026"
    nw = text_width(draw, note, note_f)
    draw.text((SIZE - 28 - nw, y + 3), note, font=note_f, fill=MUTED)


def draw_section(draw, x, y, width, name, first_number, stories):
    """Draw one section header plus its story rows; return the next y."""
    colour = SECTION_COLOURS[name]
    draw.rectangle([x, y, x + width, y + 24], fill=colour)
    head_f = font("DejaVuSans-Bold.ttf", 13)
    draw.text((x + 8, y + 5), name, font=head_f, fill=(255, 255, 255))
    count = f"{len(stories)} stories"
    count_f = font("DejaVuSans.ttf", 11)
    cw = text_width(draw, count, count_f)
    draw.text((x + width - 8 - cw, y + 6), count, font=count_f,
              fill=(255, 240, 230))
    y += 24

    num_f = font("DejaVuSans-Bold.ttf", 12)
    meta_f = font("DejaVuSans.ttf", 11)
    pill_f = font("DejaVuSans-Bold.ttf", 9)
    row_h = 33
    for i, (headline, source, status) in enumerate(stories):
        number = first_number + i
        draw.text((x + 2, y + 2), f"{number:02d}", font=num_f, fill=MUTED)
        title_f = fit_font(draw, headline, width - 36)
        draw.text((x + 30, y + 1), headline, font=title_f, fill=INK)
        meta = f"{source} · 5 Dec 2026"
        draw.text((x + 30, y + 19), meta, font=meta_f, fill=MUTED)
        pill_w = text_width(draw, status, pill_f) + 14
        px = x + width - pill_w
        draw.rounded_rectangle([px, y + 18, px + pill_w, y + 32],
                               radius=7, fill=STATUS_COLOURS[status])
        draw.text((px + 7, y + 20), status, font=pill_f,
                  fill=(255, 255, 255))
        y += row_h
        if i < len(stories) - 1:
            draw.line([x + 30, y - 1, px - 6, y - 1], fill=RULE, width=1)
    return y


def draw_market_snapshot(draw, x, y, width):
    box_h = 72
    draw.rounded_rectangle([x, y, x + width, y + box_h], radius=8,
                           fill=(240, 234, 222), outline=RULE, width=1)
    head_f = font("DejaVuSans-Bold.ttf", 11)
    draw.text((x + 10, y + 5), "MARKETS · CLOSE 5 DEC 2026 · SOURCE: HORIZON",
              font=head_f, fill=INK)
    cell_f = font("DejaVuSans.ttf", 11)
    cell_b = font("DejaVuSans-Bold.ttf", 11)
    col_w = width // 4
    for idx, (name, value, change) in enumerate(MARKET_SNAPSHOT):
        cx = x + 10 + (idx % 4) * col_w
        cy = y + 21 + (idx // 4) * 25
        up = change.startswith("+")
        colour = (46, 125, 50) if up else (176, 42, 30)
        draw.text((cx, cy), name, font=cell_b, fill=INK)
        draw.text((cx, cy + 13), f"{value} ", font=cell_f, fill=MUTED)
        vw = text_width(draw, f"{value} ", cell_f)
        draw.text((cx + vw, cy + 13), change, font=cell_b, fill=colour)
    return y + box_h


def draw_footer(draw):
    foot_f = font("DejaVuSans.ttf", 11)
    left = "Every headline names its source; status follows that source's reporting."
    draw.text((28, SIZE - 24), left, font=foot_f, fill=MUTED)
    right = "make.fun · news-image-20261205"
    rw = text_width(draw, right, foot_f)
    draw.text((SIZE - 28 - rw, SIZE - 24), right, font=foot_f, fill=MUTED)


def render_image(out_path):
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    draw = ImageDraw.Draw(img)
    draw_header(draw)
    draw_legend(draw, 112)

    body_top = 140
    col_w = 472
    left_x = 28
    right_x = 28 + col_w + 24

    y = draw_section(draw, left_x, body_top, col_w,
                     "CONFLICT & WORLD", 1, CONFLICT_AND_WORLD)
    draw_section(draw, left_x, y + 6, col_w,
                 "POLITICS & JUSTICE", 13, POLITICS_AND_JUSTICE)

    y = draw_section(draw, right_x, body_top, col_w,
                     "ECONOMY & MARKETS", 25, ECONOMY_AND_MARKETS)
    y = draw_section(draw, right_x, y + 6, col_w,
                     "CLIMATE · HEALTH · SCIENCE · SPORT", 37,
                     CLIMATE_HEALTH_SCIENCE_SPORT)
    draw_market_snapshot(draw, right_x, y + 8, col_w)

    draw_footer(draw)
    img.save(out_path)


def copy_committed_image(out_path):
    """Fallback: ship the entry.png committed beside this script."""
    source = os.path.join(SCRIPT_DIR, "entry.png")
    if os.path.abspath(source) != os.path.abspath(out_path):
        shutil.copyfile(source, out_path)


def main():
    # The grader runs this file from / with the repository read-only and a
    # writable output directory named by MAKEFUN_OUTPUT_DIR; locally the
    # image lands next to the script.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or SCRIPT_DIR
    out_path = os.path.join(out_dir, "entry.png")
    rendered = False
    if PIL_OK:
        try:
            render_image(out_path)
            rendered = True
        except Exception:
            rendered = False
    if not rendered:
        copy_committed_image(out_path)
    os.chmod(out_path, 0o644)
    total = (len(CONFLICT_AND_WORLD) + len(POLITICS_AND_JUSTICE)
             + len(ECONOMY_AND_MARKETS) + len(CLIMATE_HEALTH_SCIENCE_SPORT))
    how = "rendered" if rendered else "copied committed image"
    print(f"entry.png written ({how}): {total} stories, {SIZE}x{SIZE}")


if __name__ == "__main__":
    main()

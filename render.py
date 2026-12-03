#!/usr/bin/env python3
"""Render the 3 December 2026 world-news front page (1024x1024 PNG).

Build-time source for the make.fun entry: the grader runs main.ts, which
copies the entry.png this script produces. Text is rendered with real
fonts (no generated lettering) so every word stays crisp and legible.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952

PAPER = (251, 248, 241)
INK = (20, 20, 20)
MUTED = (70, 66, 60)
RULE = (190, 182, 168)
NAVY = (23, 54, 93)
RED = (153, 27, 27)
GREEN = (22, 101, 52)
PURPLE = (91, 33, 182)
GOLD = (176, 141, 87)
CHIP_BG = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, text, f):
    return draw.textlength(text, font=f)


def wrap(draw, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, f) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, path, size, max_w, min_size=19):
    """Shrink a single-line font until the text fits max_w."""
    while size > min_size and text_w(draw, text, font(path, size)) > max_w:
        size -= 1
    return font(path, size), size


def draw_globe(draw, cx, cy, r, color):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=3)
    for frac in (0.45, 0.8):
        rx = r * frac
        draw.ellipse([cx - rx, cy - r, cx + rx, cy + r], outline=color, width=2)
    for frac in (-0.5, 0.0, 0.5):
        y = cy + r * frac
        half = (r * r - (r * frac) ** 2) ** 0.5
        draw.line([cx - half, y, cx + half, y], fill=color, width=2)


def section_header(draw, x, y, w, label, color):
    draw.rectangle([x, y, x + w, y + 30], fill=color)
    f = font(SANS_B, 20)
    draw.text((x + 12, y + 4), label, font=f, fill=(255, 255, 255))
    return y + 30


def draw_item(draw, x, y, w, tag, headline, summary, color):
    """One story: location tag + headline on one line, two-line summary."""
    tag_f = font(SANS_B, 15)
    tag_text = tag + "  ·  "
    draw.text((x, y + 6), tag_text, font=tag_f, fill=color)
    tag_w = text_w(draw, tag_text, tag_f)
    head_f, _ = fit_font(draw, headline, SERIF_B, 26, w - tag_w, min_size=18)
    assert text_w(draw, headline, head_f) <= w - tag_w, f"headline overflows: {headline}"
    draw.text((x + tag_w, y), headline, font=head_f, fill=INK)
    y += 31
    sum_f = font(SANS, 21)
    lines = wrap(draw, summary, sum_f, w)
    assert len(lines) <= 2, f"summary wraps to {len(lines)} lines: {summary}"
    for line in lines:
        draw.text((x, y), line, font=sum_f, fill=(45, 42, 38))
        y += 24
    y += 5
    draw.line([x, y, x + w, y], fill=RULE, width=1)
    return y + 7


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Masthead -------------------------------------------------------
    d.line([MARGIN, 20, W - MARGIN, 20], fill=INK, width=3)
    mast_f = font(SERIF_B, 56)
    mast = "THE WORLD TODAY"
    mw = text_w(d, mast, mast_f)
    d.text(((W - mw) / 2, 26), mast, font=mast_f, fill=INK)
    draw_globe(d, MARGIN + 30, 58, 26, NAVY)
    draw_globe(d, W - MARGIN - 30, 58, 26, NAVY)
    d.line([MARGIN, 94, W - MARGIN, 94], fill=GOLD, width=2)

    # --- Date band ------------------------------------------------------
    d.rectangle([MARGIN, 102, W - MARGIN, 142], fill=NAVY)
    band = "THURSDAY, 3 DECEMBER 2026  ·  WORLD NEWS IN ONE IMAGE"
    band_f, _ = fit_font(d, band, SANS_B, 26, CW - 24)
    bw = text_w(d, band, band_f)
    d.text(((W - bw) / 2, 109), band, font=band_f, fill=(255, 255, 255))

    # --- Lead story -----------------------------------------------------
    y = 156
    d.rectangle([MARGIN, y, MARGIN + 8, y + 238], fill=RED)
    lx = MARGIN + 20
    lw = CW - 20
    d.text((lx, y), "LEAD STORY  ·  UKRAINE & NATO  ·  KYIV / BRUSSELS",
           font=font(SANS_B, 20), fill=RED)
    y += 28
    lh_f = font(SERIF_B, 46)
    for line in ["Russian strikes kill", "at least 24 across Ukraine"]:
        assert text_w(d, line, lh_f) <= lw, f"lead line overflows: {line}"
        d.text((lx, y), line, font=lh_f, fill=INK)
        y += 48
    lead_sum = (
        "Attacks damaged Germany's embassy and Kyiv's National Opera. Ukraine hit "
        "back with hundreds of drones; Russia said 918 were downed. In Brussels, "
        "Rubio warned the war could spread; Poland urged NATO to shoot down "
        "Russian missiles over Ukraine."
    )
    ls_f = font(SANS, 22)
    lines = wrap(d, lead_sum, ls_f, lw)
    assert len(lines) <= 4, f"lead summary {len(lines)} lines"
    for line in lines:
        d.text((lx, y), line, font=ls_f, fill=(45, 42, 38))
        y += 26
    y += 6
    chips = ["24+ DEAD ACROSS UKRAINE", "918 DRONES RUSSIA SAYS DOWNED", "NATO: NO CONSENSUS YET"]
    chip_w = (lw - 20) // 3
    for i, chip in enumerate(chips):
        cx = lx + i * (chip_w + 10)
        d.rounded_rectangle([cx, y, cx + chip_w, y + 34], radius=8,
                            fill=CHIP_BG, outline=NAVY, width=2)
        cf, _ = fit_font(d, chip, SANS_B, 19, chip_w - 16, min_size=15)
        cw_ = text_w(d, chip, cf)
        d.text((cx + (chip_w - cw_) / 2, y + 7), chip, font=cf, fill=NAVY)
    y += 34
    lead_end = y
    print(f"lead ends at y={lead_end}")

    # --- Columns --------------------------------------------------------
    col_top = lead_end + 14
    col_w = (CW - 24) // 2
    x1, x2 = MARGIN, MARGIN + col_w + 24
    d.line([x1 + col_w + 12, col_top, x1 + col_w + 12, col_top + 540], fill=RULE, width=1)

    y = section_header(d, x1, col_top, col_w, "WORLD", NAVY)
    world = [
        ("BEIJING", "Kim and Xi pledge closer ties",
         "First North Korean state visit to China since 1982; Xi pledged steadfast support."),
        ("RIYADH", "Houthi debris injures four",
         "Debris from an intercepted Houthi missile hit an office tower in Saudi Arabia's capital."),
        ("CONGO", "Ebola vaccine trial begins",
         "First doses against the Bundibugyo strain, which has killed more than 6,000 people."),
        ("PORT MORESBY", "Bougainville bid rejected 81–25",
         "Parliament voted against ratifying the 2019 independence referendum."),
    ]
    for tag, head, summ in world:
        y = draw_item(d, x1, y + 4, col_w, tag, head, summ, NAVY)
    y = section_header(d, x1, y + 2, col_w, "CULTURE", PURPLE)
    y = draw_item(d, x1, y + 4, col_w, "KYIV", "Opera house damaged; musician killed",
                  "National Opera hit, orchestra member killed; performances suspended.",
                  PURPLE)
    left_end = y

    y = section_header(d, x2, col_top, col_w, "POLITICS & JUSTICE", RED)
    politics = [
        ("WASHINGTON", "Senate backs Epstein-files release",
         "After the House voted 419–4, the bill to force out more records goes to Trump."),
        ("SPACE", "China space-weapon test confirmed",
         "Pentagon confirms late-October orbital test. Trump says the US is 'looking at' it."),
        ("EL SALVADOR", "Mass gang trial: 500+ accused",
         "Alleged Barrio 18 leaders face nearly 15,000 charges at the CECOT prison."),
    ]
    for tag, head, summ in politics:
        y = draw_item(d, x2, y + 4, col_w, tag, head, summ, RED)
    y = section_header(d, x2, y + 2, col_w, "BUSINESS", GREEN)
    business = [
        ("OMAHA", "Warren Buffett dies at 96",
         "Tributes pour in for the 'Oracle of Omaha', builder of a trillion-dollar giant."),
        ("WASHINGTON", "Nvidia chief faces chip questions",
         "Jensen Huang denies knowingly letting AI chips reach China amid a diversion probe."),
    ]
    for tag, head, summ in business:
        y = draw_item(d, x2, y + 4, col_w, tag, head, summ, GREEN)
    right_end = y
    print(f"left column ends {left_end}, right column ends {right_end}")

    # --- Markets strip --------------------------------------------------
    my = max(left_end, right_end) + 8
    assert my + 42 <= H - 12, f"markets strip overflows: y={my}"
    d.rectangle([MARGIN, my, W - MARGIN, my + 42], fill=INK)
    markets = "MARKETS  ·  Dollar up 5th day  ·  US 10-yr yield 5.076%  ·  Brent $95.33  ·  Dow +0.6%, S&P flat"
    mf, _ = fit_font(d, markets, SANS_B, 21, CW - 24, min_size=16)
    mw2 = text_w(d, markets, mf)
    d.text(((W - mw2) / 2, my + 10), markets, font=mf, fill=(255, 255, 255))

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()

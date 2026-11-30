#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page and save entry.png.

A newspaper front page, drawn with PIL at 2x and downscaled to
1024x1024 so the text stays crisp. Run from the entry directory:

    python3 draw_front_page.py

Lead story: Spain's election — the People's Party wins and prime
minister Pedro Sanchez concedes after eight years in power. The
secondary stories are the Houthi strikes on Saudi targets and the
Iran / Starlink report; the sidebars carry the US bank failure, the
failed Netanyahu-Eisenkot unity talks, the Swiss arms-export vote
and the Mike Love obituary. Every fact below is as reported on
29 November 2026; approximate seat counts are marked with "~".
"""

from PIL import Image, ImageDraw, ImageFont

SS = 2                      # supersampling factor
W, H = 1024 * SS, 1024 * SS
PAPER = (247, 243, 232)     # warm newsprint
INK = (18, 18, 18)
RED = (178, 34, 28)
GREY = (92, 88, 80)
RULE = (60, 58, 52)
SPANISH_RED = (198, 12, 48)
SPANISH_YELLOW = (252, 209, 22)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size * SS)


def wrap(draw, text, fnt, width):
    """Greedy word wrap of `text` to fit `width` pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, width, leading, fill=INK):
    """Draw wrapped text; return the y just below the last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, w=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w * SS)


def centre(draw, y, text, fnt, fill=INK, cx=W // 2):
    draw.text((cx, y), text, font=fnt, fill=fill, anchor="ma")


def ballot_box(draw, x, y, w, h):
    """A ballot box with a Spanish red-yellow ribbon and a ballot
    slipping into its slot: the lead story's illustration."""
    # box body
    draw.rectangle([x, y + h * 0.30, x + w, y + h], fill=(233, 226, 208),
                   outline=INK, width=3 * SS)
    # Spanish ribbon across the box
    draw.rectangle([x, y + h * 0.52, x + w, y + h * 0.62], fill=SPANISH_RED)
    draw.rectangle([x, y + h * 0.62, x + w, y + h * 0.72], fill=SPANISH_YELLOW)
    draw.rectangle([x, y + h * 0.72, x + w, y + h * 0.82], fill=SPANISH_RED)
    # lid and slot
    draw.rectangle([x - w * 0.03, y + h * 0.22, x + w * 1.03, y + h * 0.34],
                   fill=(214, 205, 184), outline=INK, width=3 * SS)
    draw.rectangle([x + w * 0.28, y + h * 0.25, x + w * 0.72, y + h * 0.31],
                   fill=INK)
    # ballot paper going in, tilted
    paper = [(x + w * 0.36, y + h * 0.02), (x + w * 0.62, y - h * 0.02),
             (x + w * 0.66, y + h * 0.26), (x + w * 0.40, y + h * 0.28)]
    draw.polygon(paper, fill=(255, 255, 255), outline=INK, width=2 * SS)
    # big check mark on the ballot
    cx, cy = x + w * 0.51, y + h * 0.12
    draw.line([(cx - w * 0.09, cy), (cx - w * 0.02, cy + h * 0.07),
               (cx + w * 0.10, cy - h * 0.09)], fill=RED, width=7 * SS)
    # caption under the box, centred on it
    cap = font(SANS, 14)
    draw.text((x + w // 2, y + h + 10 * SS),
              "A ballot cast in Madrid.",
              font=cap, fill=GREY, anchor="ma")


def flame_icon(draw, x, y, s):
    """Small flame in a circle, for the Houthi story."""
    draw.ellipse([x, y, x + s, y + s], outline=RED, width=3 * SS)
    pts = [(x + s * 0.50, y + s * 0.16), (x + s * 0.72, y + s * 0.42),
           (x + s * 0.66, y + s * 0.62), (x + s * 0.78, y + s * 0.55),
           (x + s * 0.74, y + s * 0.82), (x + s * 0.50, y + s * 0.88),
           (x + s * 0.28, y + s * 0.80), (x + s * 0.34, y + s * 0.58),
           (x + s * 0.28, y + s * 0.44)]
    draw.polygon(pts, fill=SPANISH_RED)


def satellite_icon(draw, x, y, s):
    """Small satellite in a circle, for the Iran / Starlink story."""
    draw.ellipse([x, y, x + s, y + s], outline=RULE, width=3 * SS)
    bx, by = x + s * 0.30, y + s * 0.38
    draw.rectangle([bx, by, bx + s * 0.40, by + s * 0.24],
                   fill=(70, 90, 130), outline=INK, width=2 * SS)
    draw.rectangle([bx - s * 0.22, by + s * 0.06, bx, by + s * 0.18],
                   fill=(90, 120, 170), outline=INK, width=2 * SS)
    draw.rectangle([bx + s * 0.40, by + s * 0.06, bx + s * 0.62, by + s * 0.18],
                   fill=(90, 120, 170), outline=INK, width=2 * SS)
    draw.line([(bx + s * 0.20, by), (bx + s * 0.20, by - s * 0.16)],
              fill=INK, width=2 * SS)
    draw.ellipse([bx + s * 0.14, by - s * 0.22, bx + s * 0.26, by - s * 0.10],
                 fill=RED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 52 * SS                      # page margin
    inner = W - 2 * M

    # Outer frame.
    d.rectangle([M // 2, M // 2, W - M // 2, H - M // 2],
                outline=INK, width=3 * SS)

    # Dateline bar.
    y = 30 * SS
    d.text((M, y), "SUNDAY 29 NOVEMBER 2026", font=font(SANS_B, 17), fill=INK)
    d.text((W - M, y), "WORLD EDITION", font=font(SANS_B, 17), fill=INK,
           anchor="ra")
    y += 30 * SS
    rule(d, M, y, W - M, 3)
    y += 8 * SS

    # Masthead.
    centre(d, y, "THE WORLD TODAY", font(SERIF_B, 64), fill=INK)
    y += 80 * SS
    centre(d, y, "One day's world news, in one image",
           font(SERIF, 19), fill=GREY)
    y += 30 * SS
    rule(d, M, y, W - M, 2)
    d.line([(M, y + 5 * SS), (W - M, y + 5 * SS)], fill=RED, width=3 * SS)
    y += 16 * SS

    # Lead story (left) and sidebar (right) share this band.
    lead_w = int(inner * 0.62)
    side_x = M + lead_w + 26 * SS
    side_w = W - M - side_x
    top = y

    # --- Lead story ---
    d.text((M, top), "SPAIN DECIDES  •  MADRID", font=font(SANS_B, 16), fill=RED)
    ly = top + 24 * SS
    d.text((M, ly), "SPAIN TURNS", font=font(SERIF_B, 56), fill=INK)
    ly += 62 * SS
    d.text((M, ly), "RIGHT", font=font(SERIF_B, 56), fill=INK)
    ly += 66 * SS
    d.text((M, ly), "PP wins, Sánchez concedes",
           font=font(SERIF_B, 25), fill=INK)
    ly += 34 * SS
    ly = para(d, (M, ly),
              "The People's Party takes about 133 seats and Vox about "
              "53 — together past the 176-seat majority. After eight "
              "years in power, the prime minister admits defeat as "
              "turnout nears 80%. Vox enters national government for "
              "the first time.",
              font(SERIF, 19), lead_w, 27 * SS)
    ly += 8 * SS
    ballot_box(d, M + 30 * SS, ly, 200 * SS, 118 * SS)
    lead_bottom = ly + 118 * SS + 28 * SS

    # --- Sidebar ---
    sx = side_x
    d.text((sx, top), "ALSO IN THE WORLD", font=font(SANS_B, 16), fill=RED)
    sy = top + 26 * SS
    items = [
        ("US BANK FAILS",
         "United Fidelity Bank is seized and its 22 branches shut; "
         "First Citizens takes over — the biggest US bank failure "
         "since 2024."),
        ("UNITY TALKS COLLAPSE",
         "Netanyahu and Eisenkot end two hours of talks with no deal "
         "on a unity government; the offer of a rotating premiership "
         "is spurned."),
        ("SWISS EASE ARMS EXPORTS",
         "Voters back looser rules, 54% to 46%: sales to 36 Western "
         "states, but exports to Ukraine stay barred."),
        ("MIKE LOVE, 85",
         "Beach Boys co-founder dies. The singer who gave the band "
         "its California voice is mourned worldwide."),
    ]
    for head, body in items:
        d.text((sx, sy), head, font=font(SANS_B, 18), fill=INK)
        sy += 25 * SS
        sy = para(d, (sx, sy), body, font(SERIF, 17), side_w, 23 * SS)
        sy += 8 * SS
        rule(d, sx, sy, W - M, 1)
        sy += 8 * SS
    side_bottom = sy

    # --- Two secondary stories, full width ---
    y = max(lead_bottom, side_bottom) + 6 * SS
    rule(d, M, y, W - M, 2)
    y += 16 * SS
    col_w = (inner - 40 * SS) // 2
    icon = 52 * SS

    flame_icon(d, M, y + 4 * SS, icon)
    d.text((M + icon + 14 * SS, y), "HOUTHIS HIT JEDDAH",
           font=font(SERIF_B, 23), fill=INK)
    y2 = para(d, (M + icon + 14 * SS, y + 32 * SS),
              "Rebels claim strikes on the Saudi port, gas and "
              "military targets; Pakistan sends troops to help "
              "Riyadh defend the kingdom.",
              font(SERIF, 18), col_w - icon - 14 * SS, 24 * SS)

    x2 = M + col_w + 40 * SS
    satellite_icon(d, x2, y + 4 * SS, icon)
    d.text((x2 + icon + 14 * SS, y), "IRAN 'USED STARLINK'",
           font=font(SERIF_B, 23), fill=INK)
    y3 = para(d, (x2 + icon + 14 * SS, y + 32 * SS),
              "Washington Post report, denied by SpaceX. The US downs "
              "six drones over a UK base; Tehran says a US drone hit "
              "a fishing boat, one crewman missing.",
              font(SERIF, 18), col_w - icon - 14 * SS, 24 * SS)
    y = max(y2, y3) + 12 * SS

    # --- In brief strip ---
    rule(d, M, y, W - M, 2)
    y += 12 * SS
    d.text((M, y), "IN BRIEF", font=font(SANS_B, 16), fill=RED)
    y = para(d, (M, y + 24 * SS),
             "Crete rescue: 1,700 migrants saved in the 'most "
             "difficult' operation  •  Afghan school blast kills 7, "
             "injures 90  •  Kamchatka quake 6.2  •  5.0 tremor off "
             "California",
             font(SERIF, 17), inner, 24 * SS)
    y += 8 * SS

    # --- Footer ---
    rule(d, M, y, W - M, 1)
    y += 12 * SS
    centre(d, y,
           "All stories first reported Sunday 29 November 2026  •  "
           "Compiled from Reuters, SCMP, WSJ, CNN and others",
           font(SANS, 15), fill=GREY)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", "PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()

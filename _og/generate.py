"""Generate a 1200x630 social preview image for every published post.

Writes assets/img/og/<slug>.png, which _includes/metadata.html uses as og:image and
twitter:image on post pages. The Pages workflow runs this before `jekyll build`;
run it locally the same way to preview the cards:

    python3 -m venv /tmp/og && /tmp/og/bin/pip install -r _og/requirements.txt
    /tmp/og/bin/python _og/generate.py
"""
import datetime
import pathlib
import re

import yaml
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "_og" / "fonts"
OUT = ROOT / "assets" / "img" / "og"

W, H = 1200, 630
PAD = 80
BG = (28, 28, 29)          # $grey-color-dark, the site's dark background
TITLE = (240, 240, 240)
BODY = (165, 165, 165)
MUTED = (140, 140, 140)
SITE_LABEL = "wavey.info"


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def post_date(value, fallback):
    """Front matter date if set (as Jekyll does), shown in UTC like the CI build; else the filename date."""
    if isinstance(value, str):
        for fmt in ("%Y-%m-%d %H:%M:%S %z", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
            try:
                value = datetime.datetime.strptime(value.strip(), fmt)
                break
            except ValueError:
                continue
        else:
            value = None
    if isinstance(value, datetime.datetime):
        return value.astimezone(datetime.timezone.utc) if value.tzinfo else value
    if isinstance(value, datetime.date):
        return datetime.datetime(value.year, value.month, value.day)
    return fallback


def front_matter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.S)
    return yaml.safe_load(match.group(1)) if match else {}


def wrap(text, fnt, max_width):
    lines, line = [], ""
    for word in text.split():
        candidate = f"{line} {word}".strip()
        if fnt.getlength(candidate) <= max_width or not line:
            line = candidate
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def clamp(lines, fnt, max_lines, max_width):
    if len(lines) <= max_lines:
        return lines
    kept = lines[:max_lines]
    last = kept[-1]
    while last and fnt.getlength(last + "...") > max_width:
        last = last[: last.rfind(" ")] if " " in last else last[:-1]
    kept[-1] = last.rstrip(",.;: ") + "..."
    return kept


def layout_text(title, description, text_width, bottom_limit):
    """Pick the largest title size where title (max 3 lines) and description (max 2 lines) fit above the footer."""
    desc_font = font("IBMPlexSans-Regular.ttf", 30)
    desc_lines = clamp(wrap(description, desc_font, text_width), desc_font, 2, text_width) if description else []
    for size in range(64, 42, -2):
        title_font = font("IBMPlexMono-SemiBold.ttf", size)
        title_lines = wrap(title, title_font, text_width)
        line_height = round(size * 1.22)
        bottom = PAD + 4 + len(title_lines) * line_height + (26 + 44 * len(desc_lines) if desc_lines else 0)
        if len(title_lines) <= 3 and bottom <= bottom_limit:
            return title_font, title_lines, line_height, desc_font, desc_lines
    # Still too tall at the smallest size: keep one description line
    desc_lines = clamp(desc_lines, desc_font, 1, text_width)
    return title_font, clamp(title_lines, title_font, 3, text_width), line_height, desc_font, desc_lines


def render(title, description, date, pfp):
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    text_width = W - 2 * PAD
    footer_top = H - PAD - 96

    title_font, title_lines, line_height, desc_font, desc_lines = layout_text(
        title, description, text_width, footer_top - 40)
    y = PAD + 4
    for line in title_lines:
        draw.text((PAD, y), line, font=title_font, fill=TITLE)
        y += line_height
    if desc_lines:
        y += 26
        for line in desc_lines:
            draw.text((PAD, y), line, font=desc_font, fill=BODY)
            y += 44

    # Footer: pfp (32px pixel art at an exact 3x) + site, date on the right
    avatar = pfp.resize((96, 96), Image.NEAREST)
    mask = Image.new("L", avatar.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 95, 95), radius=12, fill=255)
    img.paste(avatar, (PAD, footer_top), mask)

    meta_font = font("IBMPlexMono-Regular.ttf", 28)
    label_font = font("IBMPlexMono-SemiBold.ttf", 30)
    center_y = footer_top + 48
    draw.text((PAD + 96 + 28, center_y), SITE_LABEL, font=label_font, fill=TITLE, anchor="lm")
    date_text = date.strftime("%b %-d, %Y")
    draw.text((W - PAD, center_y), date_text, font=meta_font, fill=MUTED, anchor="rm")
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pfp = Image.open(ROOT / "assets" / "img" / "pfp.png").convert("RGB")
    count = 0
    for path in sorted((ROOT / "_posts").glob("*.md")):
        fm = front_matter(path)
        if fm.get("published") is False:
            continue
        match = re.match(r"(\d{4}-\d{2}-\d{2})-(.+)\.md$", path.name)
        if not match:
            continue
        date = post_date(fm.get("date"), datetime.datetime.strptime(match.group(1), "%Y-%m-%d"))
        slug = fm.get("slug") or match.group(2)
        card = render(str(fm["title"]), str(fm.get("description") or ""), date, pfp)
        card.save(OUT / f"{slug}.png", optimize=True)
        count += 1
    print(f"wrote {count} social preview images to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

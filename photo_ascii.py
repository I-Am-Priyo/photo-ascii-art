"""Turn a photo into a high-detail colored ASCII picture (PNG).

Usage:  python photo_ascii.py photo.jpg
        python photo_ascii.py photo.jpg --cols 320
"""
import argparse
import os

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

CHARS = " .:-=+*oxOX#%MW@"   # dark to bright
CELL_W, CELL_H = 8, 14       # size of one character in pixels


def load_font():
    for name in ("consolab.ttf", "consola.ttf", "DejaVuSansMono-Bold.ttf"):
        try:
            return ImageFont.truetype(name, 13)
        except OSError:
            pass
    return ImageFont.load_default()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("photo")
    parser.add_argument("--cols", type=int, default=240, help="characters across (more = sharper)")
    args = parser.parse_args()

    img = ImageOps.exif_transpose(Image.open(args.photo)).convert("RGB")
    img = ImageOps.autocontrast(img, cutoff=1, preserve_tone=True)
    cols = args.cols
    rows = max(1, round(img.height / img.width * cols * CELL_W / CELL_H))
    small = img.resize((cols, rows), Image.LANCZOS)
    small = small.filter(ImageFilter.UnsharpMask(radius=1, percent=120))
    small = ImageEnhance.Color(small).enhance(1.1)
    gray = small.convert("L")

    # A softer copy of the colors behind the letters keeps faces and eyes readable.
    canvas = small.resize((cols * CELL_W, rows * CELL_H), Image.NEAREST)
    canvas = canvas.point(lambda v: int(v * 0.7))
    draw = ImageDraw.Draw(canvas)
    font = load_font()

    for y in range(rows):
        for x in range(cols):
            char = CHARS[gray.getpixel((x, y)) * (len(CHARS) - 1) // 255]
            color = tuple(min(255, int(v * 1.18) + 18) for v in small.getpixel((x, y)))
            draw.text((x * CELL_W, y * CELL_H), char, font=font, fill=color)

    out = os.path.splitext(args.photo)[0] + "_ascii.png"
    canvas.save(out)
    print("Saved", out, f"({cols} x {rows} characters)")
    if os.name == "nt":
        os.startfile(os.path.abspath(out))  # open in the Photos app


if __name__ == "__main__":
    main()

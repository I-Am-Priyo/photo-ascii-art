# Photo ASCII Art

Turn any photo into a high-detail, colored ASCII picture saved as a PNG.

## Setup

Install Python 3, then run:

```bash
python -m pip install pillow
```

## Usage

```bash
python photo_ascii.py photo.jpg
```

This saves `photo_ascii.png` next to your photo. On Windows, it opens automatically.

For finer detail, use more characters across:

```bash
python photo_ascii.py photo.jpg --cols 320
```

## Tips

- Crop close on the face or main subject.
- Use the original photo, not a compressed copy.

## Credits

The idea was inspired by [ASCII Trend](https://github.com/suyXcode/ASCII_Trend-) by Suyash Singh.
The script was written with help from Claude, an AI assistant.

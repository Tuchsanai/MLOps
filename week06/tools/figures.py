"""Draw the pictures that must show real data: real-digits.png and the 35 test images of digit 8 under model A and B.

Run in a devtools container next to inbox.py, prepare.py, train.py, params.yaml:  python figures.py <output folder>
"""
import subprocess
import sys

import joblib
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

out = sys.argv[1]
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30) if len(sys.argv) < 3 else ImageFont.truetype(sys.argv[2], 30)
GOOD, BAD, INK = "#0f766e", "#c2410c", "#1f2937"


def picture(row, size=112):
    img = Image.new("L", (8, 8))
    img.putdata([255 - int(v) * 255 // 16 for v in row.filter(regex=r"^p\d+$")])
    return img.resize((size, size), Image.NEAREST)


for name, number in (("a", 2), ("b", 3)):
    for cmd in (f"inbox.py {number}", "prepare.py", "train.py"):
        subprocess.run([sys.executable, *cmd.split()], check=True)
    test = pd.read_csv("test.csv")
    eights = test[test["label"] == 8].copy()
    eights["read"] = joblib.load("model.joblib").predict(eights.filter(regex=r"^p\d+$").values)
    print(name, (eights["read"] == 8).sum(), "of", len(eights))
    w, h = 132, 168
    sheet = Image.new("RGB", (7 * w + 8, 5 * h + 8), "white")
    draw = ImageDraw.Draw(sheet)
    for i, (_, row) in enumerate(eights.iterrows()):
        x, y = 8 + i % 7 * w, 8 + i // 7 * h
        ok = row["read"] == 8
        colour = GOOD if ok else BAD
        draw.rounded_rectangle([x, y, x + w - 10, y + h - 10], 10, outline=colour, width=5, fill="#f0fdfa" if ok else "#fff7ed")
        sheet.paste(picture(row, 104), (x + 9, y + 9))
        draw.text((x + (w - 10) / 2, y + 134), f"= {row['read']}" if ok else f"→ {row['read']}", font=font, fill=colour, anchor="mm")
    sheet.save(f"{out}/eights-model-{name}.png")
    if name == "a":
        strip = Image.new("RGB", (10 * 140 + 20, 190), "white")
        draw = ImageDraw.Draw(strip)
        for digit in range(10):
            same = test[test["label"] == digit]
            dots = same.filter(regex=r"^p\d+$")
            row = same.loc[((dots - dots.mean()) ** 2).sum(axis=1).idxmin()]      # the most typical one
            strip.paste(picture(row, 120), (20 + digit * 140, 10))
            draw.text((80 + digit * 140, 160), str(digit), font=font, fill=INK, anchor="mm")
        strip.save(f"{out}/real-digits.png")

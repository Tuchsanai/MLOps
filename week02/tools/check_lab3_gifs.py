"""Check the decoded terminal frames before packaging. Requires Pillow."""

import hashlib
import re
from pathlib import Path

from PIL import Image, ImageChops, ImageSequence


def check_frames(path):
    # Terminal captures use a solid background, 28px padding and 13px cells.
    # Keep extra space on the right so a full terminal line cannot wrap silently.
    with Image.open(path) as gif:
        if gif.n_frames < 2 or gif.info.get("loop") != 0:
            raise ValueError(f"{path.name}: expected a looping animation")
        background = Image.new("RGB", gif.size, gif.convert("RGB").getpixel((0, 0)))
        for number, frame in enumerate(ImageSequence.Iterator(gif), 1):
            bounds = ImageChops.difference(frame.convert("RGB"), background).getbbox()
            if not bounds:
                raise ValueError(f"{path.name} frame {number}: blank")
            x0, y0, x1, y1 = bounds
            margins = x0, y0, gif.width - x1, gif.height - y1
            if any(a < b for a, b in zip(margins, (20, 20, 54, 20))):
                raise ValueError(f"{path.name} frame {number}: unsafe L/T/R/B margins {margins}")
        return gif.n_frames


def check_lab3(folder):
    guide = (folder / "README.md").read_text(encoding="utf-8")
    clips = re.findall(r"!\[[^\]]*\]\(images/(lab3-\d{2}[^/)]*\.gif)\)", guide)
    clips = [name for name in clips if not name.startswith(
        ("lab3-07-name-", "lab3-07-private-", "lab3-07-https-")
    )]
    if [name[5:7] for name in clips] != [f"{i:02}" for i in range(1, 11)]:
        raise ValueError("Expected terminal recordings 01–10 in lesson order")
    count = 0
    for name in clips:
        path = folder / "images" / name
        digest = hashlib.sha256(path.read_bytes()).hexdigest()[:8]
        if not name.endswith(f"-{digest}.gif"):
            raise ValueError(f"{name}: refresh the filename hash and README link")
        count += check_frames(path)
    print(f"LAB 3: checked {len(clips)} terminal GIFs, {count} frames")


if __name__ == "__main__":
    check_lab3(Path(__file__).resolve().parents[1] / "02_LAB3")

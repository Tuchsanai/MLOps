"""ทำภาพประกอบ LAB จากภาพหน้าจอจริง: ครอบภาพ ใส่กรอบแดงมีเลขกำกับ ใส่แถบคำอธิบาย แล้วรวมเป็น GIF

ภาษาไทยเรนเดอร์ด้วย Edge แบบ headless เพราะ Pillow บนเครื่องนี้ไม่มี libraqm (สระและวรรณยุกต์ซ้อนผิด)

ใช้:  python annotate.py spec.json
spec.json = {"src_dir": "...", "out_dir": "...", "images": [...], "gifs": [...]}
  image: {"out": "a.png", "src": "x.png", "dpr": 1.75, "crop": [x, y, w, h],   # หน่วย CSS px ของหน้าเว็บ
          "boxes": [{"b": [x, y, w, h], "n": "1"}], "caption": "...", "width": 1400}
  gif:   {"out": "a.gif", "width": 1000, "frames": [{...image..., "sec": 3.0}]}
"""
import html
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
FONT = "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;600;700&display=swap"
NB_POS = {"l": "", "r": "left:auto;right:-40px", "t": "left:8px;top:-40px", "b": "left:8px;top:auto;bottom:-40px"}
BAR_H = 0.062  # ความสูงแถบคำอธิบาย เทียบกับความกว้างภาพ


def page_html(src_uri, src_w_css, crop, boxes, caption, width, step=None, masks=()):
    x, y, w, h = crop
    k = width / w
    bar = round(width * BAR_H) if caption else 0
    fs = round(width * 0.0235)
    parts = [
        f'<!doctype html><meta charset="utf-8"><link href="{FONT}" rel="stylesheet">',
        "<style>*{box-sizing:border-box}body{margin:0;background:#fff;font-family:'IBM Plex Sans Thai','Leelawadee UI',sans-serif}"
        f"#v{{position:relative;width:{width}px;height:{round(h * k)}px;overflow:hidden;background:#fff}}"
        f"#v img{{position:absolute;left:{-x * k}px;top:{-y * k}px;width:{src_w_css * k}px}}"
        ".bx{position:absolute;border:4px solid #e11d2e;border-radius:10px;box-shadow:0 0 0 3px rgba(255,255,255,.85)}"
        f".nb{{position:absolute;left:-40px;top:-6px;width:36px;height:36px;border-radius:50%;background:#e11d2e;color:#fff;"
        "font-weight:700;font-size:20px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 3px #fff}"
        f"#bar{{height:{bar}px;background:#12305e;color:#fff;display:flex;align-items:center;gap:.6em;padding:0 {fs}px;font-size:{fs}px;font-weight:600;white-space:nowrap;overflow:hidden}}"
        "#bar .st{background:#e87f1c;border-radius:999px;padding:.08em .7em;font-size:.82em;flex:none}"
        "#bar code{font-family:'JetBrains Mono',Consolas,monospace;background:rgba(255,255,255,.16);padding:.05em .35em;border-radius:6px;font-size:.92em}</style>",
        f'<div id="v"><img src="{src_uri}">',
    ]
    for m in masks:  # ปิดทับส่วนที่ไม่ควรอยู่ในภาพ เช่น ไอคอนของส่วนขยายเบราว์เซอร์
        mx, my, mw, mh = m["b"]
        txt = html.escape(m.get("t", ""))  # ข้อความแทนที่ เช่น ชื่อบัญชีตัวอย่าง
        parts.append(f'<div style="position:absolute;left:{(mx - x) * k}px;top:{(my - y) * k}px;width:{mw * k}px;height:{mh * k}px;'
                     f'background:{m.get("c", "#fff")};color:#1f2328;font:{14 * k}px -apple-system,Segoe UI,sans-serif;'
                     f'line-height:{mh * k}px;white-space:nowrap">{txt}</div>')
    pad = 6
    for bx in boxes:
        bxx, bxy, bw, bh = bx["b"]
        parts.append(
            f'<div class="bx" style="left:{(bxx - x) * k - pad}px;top:{(bxy - y) * k - pad}px;width:{bw * k + 2 * pad}px;height:{bh * k + 2 * pad}px">'
            + (f'<div class="nb" style="{NB_POS.get(bx.get("p", "l"), "")}">{html.escape(str(bx["n"]))}</div>' if bx.get("n") else "")
            + "</div>"
        )
    parts.append("</div>")
    if caption:
        st = f'<span class="st">{html.escape(step)}</span>' if step else ""
        parts.append(f'<div id="bar">{st}<span>{caption}</span></div>')
    return "".join(parts), width, round(h * k) + bar


def render(spec, src_dir, out_path, width=None, step=None):
    src = Path(src_dir) / spec["src"]
    out_path = os.path.abspath(out_path)  # Edge เขียนไฟล์ผิดที่ถ้าได้ path แบบ relative
    dpr = spec.get("dpr", 1.75)
    with Image.open(src) as im:
        src_w_css = im.width / dpr
    doc, w, h = page_html(src.resolve().as_uri(), src_w_css, spec["crop"], spec.get("boxes", []),
                          spec.get("caption", ""), width or spec.get("width", 1400), step, spec.get("masks", ()))
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(doc)
        tmp = f.name
    try:
        subprocess.run(
            [EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
             f"--window-size={w},{h}", "--virtual-time-budget=5000", "--allow-file-access-from-files",
             f"--screenshot={out_path}", Path(tmp).as_uri()],
            check=True, capture_output=True, timeout=120)
    finally:
        os.unlink(tmp)
    return out_path


def main(spec_file):
    spec = json.loads(Path(spec_file).read_text(encoding="utf-8"))
    src_dir, out_dir = spec["src_dir"], Path(spec["out_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)
    only = set(sys.argv[2:])
    for im in spec.get("images", []):
        if only and im["out"] not in only:
            continue
        render(im, src_dir, str(out_dir / im["out"]))
        print("image", im["out"])
    for g in spec.get("gifs", []):
        if only and g["out"] not in only:
            continue
        frames, durs = [], []
        n = len(g["frames"])
        with tempfile.TemporaryDirectory() as td:
            for i, fr in enumerate(g["frames"], 1):
                p = render(fr, src_dir, str(Path(td) / f"f{i}.png"), width=g.get("width", 1000), step=f"{i}/{n}")
                frames.append(Image.open(p).convert("RGB"))
                durs.append(int(fr.get("sec", 3.0) * 1000))
            W = frames[0].width
            H = max(f.height for f in frames)
            canv = []
            for f in frames:
                c = Image.new("RGB", (W, H), "#ffffff")
                c.paste(f, (0, H - f.height))
                canv.append(c.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE))
            canv[0].save(out_dir / g["out"], save_all=True, append_images=canv[1:], duration=durs, loop=0, optimize=True)
        kb = (out_dir / g["out"]).stat().st_size / 1024
        print("gif", g["out"], f"{sum(durs) / 1000:.1f}s", f"{kb:.0f} KB", f"{W}x{H}")


if __name__ == "__main__":
    main(sys.argv[1])

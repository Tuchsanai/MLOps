"""ทำภาพประกอบ LAB จากภาพหน้าจอจริง: ครอบภาพ ใส่กรอบแดงมีเลขกำกับ ใส่แถบคำอธิบาย แล้วรวมเป็น GIF

ภาษาไทยเรนเดอร์ด้วย Edge แบบ headless เพราะ Pillow บนเครื่องนี้ไม่มี libraqm (สระและวรรณยุกต์ซ้อนผิด)

ใช้:  python annotate.py spec.json
spec.json = {"src_dir": "...", "out_dir": "...", "images": [...], "gifs": [...]}
  image: {"out": "a.png", "src": "x.png", "dpr": 1.75, "crop": [x, y, w, h],   # หน่วย CSS px ของหน้าเว็บ
          "boxes": [{"b": [x, y, w, h], "n": "1"}], "caption": "...", "width": 1400}
  gif:   {"out": "a.gif", "width": 1000, "frames": [{...image..., "sec": 3.0}]}
  เพิ่มเติม (ภาพเต็มหน้า): "url": "github.com/settings/..." = วาดแถบเบราว์เซอร์จำลองเหนือภาพ ให้รู้ว่าอยู่หน้าไหน
         gif ที่มีหลายเฟรมวาดแถบความคืบหน้าสีส้มบนแถบคำอธิบายให้เอง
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


def page_html(src_uri, src_w_css, crop, boxes, caption, width, step=None, masks=(), url="", prog=None):
    x, y, w, h = crop
    k = width / w
    bar = round(width * BAR_H) if caption else 0
    fs = round(width * 0.0235)
    top = round(width * 0.034) if url else 0  # แถบเบราว์เซอร์จำลอง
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
        "#bar code{font-family:'JetBrains Mono',Consolas,monospace;background:rgba(255,255,255,.16);padding:.05em .35em;border-radius:6px;font-size:.92em}"
        "#url{display:flex;align-items:center;gap:.7em;background:#dfe3e8;border-bottom:1px solid #c5ccd4;padding:0 .9em;font-family:'Segoe UI',sans-serif;color:#57606a}"
        "#url .dots{display:flex;gap:.45em}#url .dots i{width:.8em;height:.8em;border-radius:50%;display:block}"
        "#url .box{flex:1;background:#fff;border-radius:999px;padding:.18em 1em;color:#1f2328;white-space:nowrap;overflow:hidden}"
        "#url .box b{color:#8a939c;font-weight:400}"
        "#pg{height:5px;background:#0a2147}#pg i{display:block;height:100%;background:#f59e0b}</style>",
    ]
    if url:
        fu = round(top * 0.42)
        parts.append(f'<div id="url" style="height:{top}px;font-size:{fu}px"><span class="dots"><i style="background:#ff5f57"></i>'
                     f'<i style="background:#febc2e"></i><i style="background:#28c840"></i></span><span>&#8592; &#8594; &#8635;</span>'
                     f'<span class="box"><b>https://</b>{html.escape(url)}</span></div>')
    parts.append(f'<div id="v"><img src="{src_uri}">')
    for m in masks:  # ปิดทับส่วนที่ไม่ควรอยู่ในภาพ เช่น ไอคอนของส่วนขยายเบราว์เซอร์
        mx, my, mw, mh = m["b"]
        txt = html.escape(m.get("t", ""))  # ข้อความแทนที่ เช่น ชื่อบัญชีตัวอย่าง
        parts.append(f'<div style="position:absolute;left:{(mx - x) * k}px;top:{(my - y) * k}px;width:{mw * k}px;height:{mh * k}px;'
                     f'background:{m.get("c", "#fff")};color:{m.get("fc", "#1f2328")};font:{m.get("fw", 400)} {m.get("fs", 14) * k}px {m.get("ff", "-apple-system,Segoe UI,sans-serif")};border-radius:{m.get("r", 0)}px;'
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
        pg = 0
        if prog:
            pg = 5
            parts.append(f'<div id="pg"><i style="width:{100 * prog[0] / prog[1]:.1f}%"></i></div>')
        parts.append(f'<div id="bar">{st}<span>{caption}</span></div>')
    else:
        pg = 0
    return "".join(parts), width, top + round(h * k) + bar + pg


def render(spec, src_dir, out_path, width=None, step=None, prog=None):
    src = Path(src_dir) / spec["src"]
    out_path = os.path.abspath(out_path)  # Edge เขียนไฟล์ผิดที่ถ้าได้ path แบบ relative
    dpr = spec.get("dpr", 1.75)
    with Image.open(src) as im:
        src_w_css = im.width / dpr
    doc, w, h = page_html(src.resolve().as_uri(), src_w_css, spec["crop"], spec.get("boxes", []),
                          spec.get("caption", ""), width or spec.get("width", 1400), step, spec.get("masks", ()),
                          spec.get("url", ""), prog)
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
                p = render(fr, src_dir, str(Path(td) / f"f{i}.png"), width=g.get("width", 1000),
                           step=fr.get("step", f"{i}/{n}"), prog=(i, n) if g.get("progress") else None)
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

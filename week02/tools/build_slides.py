#!/usr/bin/env python3
"""สร้าง Week02_Git_Slides.html ของบทนี้ (สไลด์ประกอบการสอน ไฟล์เดียว ฝังภาพเป็น Base64)

  python tools/build_slides.py            (รันจากโฟลเดอร์ week02)
  python tools/build_slides.py --linked   (อ้างภาพจาก assets/ ไฟล์เล็ก ใช้ตอนตรวจ)

ลำดับ: ปก → ทฤษฎี Git → ทฤษฎี MLOps → Git ช่วยงาน ML ตรงไหน → สถานการณ์ → LAB 1 → LAB 2 → LAB 3 → สรุป
ที่มาของเนื้อหา
- คำสั่ง ผลที่ต้องได้ โค้ด และตาราง: อ่านจาก README.md ตอนสร้าง (คำสั่งตรงตัวอักษร มีปุ่มคัดลอก)
- แผนภาพ SVG และ widget: tools/slides_diagrams.py (เขียนด้วยโค้ด ตัวเลขและรหัส commit คัดจาก README.md)
- ภาพหน้าจอและ GIF ของ LAB: assets/lab*.png, assets/lab*.gif · ภาพการ์ตูน: assets/story-01.jpg, assets/story-02.jpg
- เครื่องมือเรนเดอร์: tools/slides_engine.py (คัดลอกจากสกิล readme-slides ไม่แก้)
"""
import json
import os
import re
import struct
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slides_engine as E
import slides_diagrams as D
from slides_engine import CTX, add, md, note, table, sec
from slides_diagrams import M, OM

S = E.slide
OUT, TITLE = "Week02_Git_Slides.html", "MLOps สัปดาห์ที่ 2 · เริ่มใช้ Git กับ GitHub ในงาน ML"
A = "assets/"
SECS = E.load("README.md")

# สไตล์สิ่งพิมพ์ชุดเดียวกับสไลด์ Week 01 (พื้นเรียบ ตารางเส้นบาง ภาพไม่มีเงา โค้ดขอบเหลี่ยม) + การจัดวางของบทนี้
E.CSS += r"""
.tag{margin-left:auto;color:#52677e;font:500 15px var(--mono)}
.hd{border-bottom:1px solid #c4d1da}.slide:not(.cover):not(.divider){background:#fcfcfa}
.fig img,.fig.wide img{box-shadow:none;border-radius:0}
.note.eye{border:0;padding:0}.note .lbl{color:#326665}
table{border:0;border-radius:0}th{background:#e5eeef;color:#214a56}td,th{border-bottom:1px solid #c7d3d9}
tbody tr:nth-child(even) td{background:#f6f8f8}
pre.code{border-radius:0;padding-right:.8em;font-variant-ligatures:none}
.inner .big{font-size:80px}.inner .hint:empty{display:none}
.slide:not(.cover):not(.divider){padding-bottom:74px}
.slide .tt,.inner h1{text-wrap:balance}
.cap,.capline{text-wrap:pretty}
pre.code.cmd{font-size:.74em;white-space:pre-wrap;overflow-wrap:anywhere;padding-right:5.4em}pre.code.cmd.sm{font-size:.62em}
.ex .fig{flex:2.15 1 0}.ex .fig img{border:1px solid #d5dde6}
.cover .inner h1{font-size:66px;margin-top:70px;line-height:1.18}.cover .inner .sub{font-size:27px;max-width:820px}
.cover .inner,.divider .inner{max-width:1010px}
.divider:not(.photo) .inner{max-width:1010px}
.divider .inner h1{font-size:46px}.divider .inner .sub{font-size:24px;gap:.7em}
.cover .by{margin-top:34px;font-size:26px;color:#ffd58a}
.art{position:absolute;right:30px;bottom:70px;width:540px;height:auto;opacity:.55}
.cover .art{opacity:.9;bottom:120px}
.pg{color:#b35c0a;font-weight:700;font-family:var(--mono)}
.fig2{flex:2.15 1 0;min-width:0;min-height:0;display:flex;flex-direction:column;gap:14px}
.fig2.row{flex-direction:row}.fig2 .fig{flex:1 1 0;min-height:0;min-width:0}
.lab{flex:1 1 0;min-height:0;display:flex;gap:28px;align-items:stretch}
.lab .lc{min-width:0;display:flex;flex-direction:column;justify-content:center;gap:.5em}
.lab .lc>*{flex:none;margin:0}
.lab .rc{min-width:0;min-height:0;display:flex;flex-direction:column;justify-content:center;gap:.45em}
.lab .rc .fig{flex:0 1 auto;min-height:0;display:block}.lab .rc .fig img{border:1px solid #d5dde6;width:100%;height:auto;max-height:none;display:block}
.lab .rc .svgbox{flex:0 1 auto;display:block}.lab .rc .svgbox svg{height:auto}
.lab.t .lc,.lab.t .rc{justify-content:flex-start}.lab.t{margin-top:.5em}
.wg+.cap{font-size:.8em}
.lab .rc .cap{font-size:.74em;flex:none}
.lab p,.body>p.lead2{line-height:1.5;font-size:.9em}.lab .side{justify-content:center}
.lb3{font-size:.74em;font-weight:700;color:#326665;margin-bottom:-.25em!important}
pre.code.out.sm{font-size:.58em}
pre.code.out{background:#f2f5f4;color:#1c2533;border-left:5px solid #0f8f8c;font-size:.66em;line-height:1.48;tab-size:8;padding:.7em 1em}
pre.code.out mark{background:#ffe2b8;color:inherit;padding:.1em 0}
pre.code.out .dm{color:#b42318;font-weight:600}pre.code.out .dp{color:#0f6b33;font-weight:600}pre.code.out .dh{color:#1d5fd0}
pre.code.mini{font-size:.66em;margin-top:.5em!important}
pre.code.marked{font-size:.7em;line-height:1.55}
pre.code.marked .mk{background:#26406a;display:inline-block;width:100%}
pre.code.marked .mkn{display:inline-block;background:#e87f1c;color:#fff;border-radius:50%;width:1.5em;height:1.5em;line-height:1.5em;text-align:center;font-weight:700;margin-right:.5em;font-family:var(--font)}
.side .stp code,.lab .stp code{overflow-wrap:anywhere}
.road2{display:flex;flex-direction:column;gap:1.3em}
.rrow{border-top:3px solid #12305e;display:grid;grid-auto-flow:column;grid-auto-columns:1fr}
.rrow.lb{border-top-color:#e87f1c}
.rhead{font-size:.78em;font-weight:700;color:#52677e;margin-bottom:-.9em!important}
.ri{padding:.5em .9em .2em;border-left:1px solid #c4d1da;min-width:0}.ri:first-child{border-left:0;padding-left:0}
.ri .rn{font-size:1.55em;font-weight:700;color:#0f8f8c;line-height:1.1}.rrow.lb .rn{color:#b35c0a}
.ri .rt{font-weight:700;color:#12305e;line-height:1.3;margin-top:.15em}
.ri .rd{font-size:.8em;color:#3b4a5e;line-height:1.45;margin-top:.25em}
""" + D.WCSS
E.JS += D.WJS % json.dumps(D.COMMITS, ensure_ascii=False)

# engine อ่านขนาดได้เฉพาะ PNG/JPEG จึงเพิ่มการอ่านขนาดของ GIF
_png_jpg_size = E.img_size


def _img_size(src):
    p = os.path.join(E.ROOT, src)
    if src.lower().endswith(".gif") and os.path.exists(p):
        with open(p, "rb") as f:
            d = f.read(10)
        return struct.unpack("<HH", d[6:10])
    return _png_jpg_size(src)


E.img_size = _img_size


# ------------------------------------------------------------------ ดึงเนื้อหาจาก README
def lab_head(n):
    """ย่อหน้าใต้หัวข้อ ## LAB n (สถานการณ์ และผลที่ต้องได้)"""
    s = next(x for x in SECS if x["level"] == 2 and x["text"].startswith("LAB %d" % n))
    title = s["text"].split("·", 1)[1].strip()
    ps = [" ".join(b["lines"]) for b in s["blocks"] if b["t"] == "p" and b["lines"][0].startswith("**")]
    return title, ps


def lab_steps(n):
    out, on = {}, False
    for s in SECS:
        if s["level"] == 2:
            on = s["text"].startswith("LAB %d" % n)
        elif on and s["level"] == 3:
            m = re.match(r"ขั้นที่ (\d+)", s["text"])
            if m:
                out[int(m.group(1))] = s["blocks"]
    return out


def cb(blocks, lang, k=0):
    """โค้ดลำดับที่ k ของภาษา lang ในขั้นนั้น (ตรงตัวอักษรตาม README)"""
    return [b for b in blocks if b["t"] == "code" and b["lang"] == lang][k]["text"]


def tb(blocks, head0):
    return next(b for b in blocks if b["t"] == "table" and b["head"][0].startswith(head0))


# ------------------------------------------------------------------ ชิ้นส่วนของหน้า
def steps(items, start=1):
    return "".join('<div class="stp"><span class="n">%d</span><span>%s</span></div>' % (k + start, md(x)) for k, x in enumerate(items))


def dia(title, svg_, items, post="", flex=1.75, tag="", pg="", maxfs=1.25):
    """แผนภาพ SVG ด้านซ้าย + คำอธิบายเรียงเลขด้านขวา"""
    sl = S(title, '<div class="ex"><div class="svgbox" style="flex:%s 1 0">%s</div><div class="side fitbox">%s%s</div></div>'
           % (flex, svg_, steps(items), post), tag=tag, maxfs=maxfs)
    sl["pg"] = pg
    return sl


def wide(title, svg_, cap="", pg="", tag=""):
    sl = S(title, '<div class="svgfull">%s</div>%s' % (svg_, '<p class="cap">%s</p>' % md(cap) if cap else ""), tag=tag, maxfs=1.15)
    sl["pg"] = pg
    return sl


def widget(title, html_, cap=""):
    return S(title, html_ + ('<p class="cap">%s</p>' % md(cap) if cap else ""), tag="ทดลองในสไลด์", maxfs=1.25)


def img(src, alt=""):
    return '<div class="fig">%s</div>' % E.img_tag({"t": "img", "src": src, "alt": alt})


def shot(title, src, items, post="", tag=""):
    """ภาพหน้าจอจริงหรือ GIF ด้านซ้าย + ขั้นตอนด้านขวา"""
    sl = E.explain(title, src, items, post=post)
    sl["tag"] = tag
    return sl


def two(title, a, b, items, row=False, post=""):
    return S(title, '<div class="ex"><div class="fig2%s">%s%s</div><div class="side fitbox">%s%s</div></div>'
             % (" row" if row else "", img(a), img(b), steps(items), post), maxfs=1.25)


def cmd(text):
    return E.pre_html(text, "text", "cmd")


def py(text, cls=""):
    return E.pre_html(text, "python", "cmd " + cls)


def out(text, hl=(), diff=False, cls=""):
    """ผลจากเทอร์มินัล (ตรงตัวอักษรตาม README) · hl = ข้อความของบรรทัดที่เน้น"""
    rows = []
    for l in text.split("\n"):
        e = E.esc(l)
        if diff and l.startswith("@@"):
            e = '<span class="dh">%s</span>' % e
        elif diff and l.startswith("-") and not l.startswith("---"):
            e = '<span class="dm">%s</span>' % e
        elif diff and l.startswith("+") and not l.startswith("+++"):
            e = '<span class="dp">%s</span>' % e
        if any(h in l for h in hl):
            e = "<mark>%s</mark>" % e
        rows.append(e)
    return '<pre class="code out %s"><span class="t">%s</span></pre>' % (cls, "\n".join(rows))


def mini(text, hl=()):
    return out(text, hl, cls="mini")


def lb(text):
    return '<div class="lb3">%s</div>' % md(text)


def p(text):
    return "<p>%s</p>" % md(text)


def cap(text):
    return '<p class="cap">%s</p>' % md(text)


def gif(src, text=""):
    return img(src) + (cap(text) if text else "")


def svgbox(svg_):
    return '<div class="svgbox">%s</div>' % svg_


def lab(title, left, right, post="", lf=1.25, rf=1.0, maxfs=1.05, top=()):
    """ขั้นของ LAB ใน Terminal: คำสั่งและผลจริงด้านซ้าย · ภาพ GIF แผนภาพ หรือคำอธิบายด้านขวา
    top = บล็อกเต็มความกว้างเหนือสองคอลัมน์ (ใช้กับคำสั่งบรรทัดยาว เพื่อไม่ให้ตัดบรรทัด)"""
    return S(title, "".join(top) + '<div class="lab%s"><div class="lc fitbox" style="flex:%g 1 0">%s</div><div class="rc fitbox" style="flex:%g 1 0">%s</div></div>%s'
             % (" t" if top else "", lf, "".join(left), rf, right, post), maxfs=maxfs)


def marked(text, marks):
    """โค้ดที่เน้นบรรทัดพร้อมเลขกำกับ · marks = [ข้อความที่อยู่ในบรรทัดนั้น] เรียงตามเลข"""
    rows = []
    for l in text.split("\n"):
        k = next((i for i, m in enumerate(marks) if m in l), None)
        e = E.hl_py(l)
        rows.append('<span class="mk"><b class="mkn">%d</b>%s</span>' % (k + 1, e) if k is not None else "   " + e)
    return '<pre class="code marked"><span class="t">%s</span></pre>' % "\n".join(rows)


def art(d):
    d["raw"] += D.cover_art()
    return d


def cover_page():
    raw = ('<div class="inner"><div class="small">Machine Learning Operations (MLOps) · Week 02<br>Git สำหรับงาน ML สัปดาห์ที่ 1 จาก 3</div>'
           '<h1>เริ่มใช้ Git กับ GitHub<br>ในงาน ML</h1>'
           '<div class="sub">เก็บโค้ดเทรนโมเดลขึ้น GitHub เป็นครั้งแรก และใช้ Git ตอบว่าโค้ดอยู่ที่ไหน ผลที่รายงานมาจากโค้ดรุ่นใด และระหว่างสองรุ่นมีอะไรเปลี่ยน</div>'
           '<div class="by">ผศ. ดร.ทัศนัย พลอยสุวรรณ</div><div class="hint"></div></div>')
    return art({"raw": raw, "cls": "cover", "style": "", "title": "เริ่มใช้ Git กับ GitHub ในงาน ML", "kicker": "", "tag": "", "lead": ""})


def roadmap():
    rows = table("ลำดับของบท", "ส่วน")["rows"]

    def item(r):
        name = re.sub(r"\[(.+?)\]\(.*?\)", r"\1", r[0])
        return '<div class="ri"><div class="rn">%s</div><div class="rt">%s</div><div class="rd">%s</div></div>' % (name, md(r[1]), md(r[2]))
    return ('<div class="road2"><div class="rhead">ทฤษฎีและสถานการณ์</div><div class="rrow">%s</div>'
            '<div class="rhead">ลงมือทำใน Terminal ของ JupyterLab ใน container <code>devtools</code></div><div class="rrow lb">%s</div></div>'
            % ("".join(item(r) for r in rows[:4]), "".join(item(r) for r in rows[4:])))


def embed_assets(path):
    """ทำให้เป็น Single-File HTML: ฝังภาพและ GIF ทุกไฟล์เป็น Base64 เปิดได้โดยไม่ต้องมีโฟลเดอร์ assets"""
    import base64
    mime = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif"}
    page = open(path, encoding="utf-8").read()
    cache, n = {}, [0]

    def uri(rel):
        if rel not in cache:
            with open(os.path.join(E.ROOT, rel), "rb") as f:
                cache[rel] = "data:%s;base64,%s" % (mime[os.path.splitext(rel)[1].lower()], base64.b64encode(f.read()).decode("ascii"))
        n[0] += 1
        return cache[rel]

    page = re.sub('src="(assets/[^"]+)"', lambda m: 'src="%s"' % uri(m.group(1)), page)
    left = re.findall('(?:src="|url[(])assets/', page)
    assert not left, "ยังมีไฟล์ที่ไม่ได้ฝัง: %d" % len(left)
    open(path, "w", encoding="utf-8", newline="\n").write(page)
    print("single-file: embedded %d references (%d files) · %.1f MB" % (n[0], len(cache), len(page.encode("utf-8")) / 1e6))


AF, ED, BF, B0, F1 = [c[0] for c in D.COMMITS]


def build():
    # ============================================================ เปิดเรื่อง
    CTX.update(kicker="", group="เริ่มต้น")
    add(cover_page())
    CTX["kicker"] = "ลำดับของบท"
    add(S("บทนี้เรียนทฤษฎีให้ครบก่อน แล้วจึงลงมือทำ 3 LAB ต่อเนื่องกัน", roadmap(), cls="mid", maxfs=1.25))

    # ============================================================ 1 · ทฤษฎี Git
    CTX.update(kicker="", group="1 · ทฤษฎี Git")
    add(art(E.divider("ส่วนที่ 1", "ทฤษฎี Git", "<p>ปัญหาที่เกิดเมื่อไม่มี Git · สิ่งที่เราต้องการ · commit · พื้นที่ 3 ส่วน · local กับ remote · token</p>"
                      "<p>จบส่วนนี้ ผู้เรียนบอกได้ว่าทำไมต้องมี Git และอธิบาย commit, พื้นที่ 3 ส่วน, local กับ remote และ token ได้</p>")))

    CTX["kicker"] = "ทฤษฎี Git · 1.1 เริ่มจากปัญหา: โฟลเดอร์งานหลังเทรนโมเดลสองสัปดาห์"
    add(shot("การเก็บรุ่นด้วยชื่อไฟล์ทำให้บอกไม่ได้ว่าไฟล์ใดใหม่กว่าและใช้จริง", A + "git-01-pain.jpg", [
        "ทุกครั้งที่จะแก้โค้ด เรากลัวว่าของเดิมที่ใช้ได้จะพัง จึงคัดลอกไฟล์เก็บไว้ก่อนแล้วตั้งชื่อใหม่",
        "หลังเทรนโมเดลมาสองสัปดาห์ โฟลเดอร์งานจึงเต็มไปด้วยไฟล์ชื่อคล้ายกันตั้งแต่ `train.py` ถึง `train_final_ใช้อันนี้.py`",
        "วิธีนี้คือ **การเก็บรุ่นด้วยชื่อไฟล์** ใช้ได้ในสองสามวันแรก แต่เมื่อไฟล์เพิ่มขึ้น ชื่อไฟล์บอกไม่ได้ว่าไฟล์ใดใหม่กว่า และไฟล์ใดคือตัวที่ใช้จริง"],
        tag="ภาพจำลองสร้างด้วย AI"))

    CTX["kicker"] = "ทฤษฎี Git · 1.2 ปัญหา 3 ข้อของการเก็บรุ่นด้วยชื่อไฟล์"
    add(shot("การเก็บรุ่นด้วยชื่อไฟล์ทำให้เกิดปัญหา 3 ข้อในงาน ML", A + "git-02-three-problems.jpg", [
        "**ไม่รู้ว่าไฟล์ใดคือรุ่นที่ให้ผลในรายงาน** — รายงาน accuracy 0.905 ไปแล้ว แต่บอกไม่ได้ว่าได้จาก `train_v2_fix.py` หรือ `train_final.py`",
        "**ไม่รู้ว่าสองไฟล์ต่างกันตรงบรรทัดใด** — ต้องเปิด `train_v2.py` กับ `train_final.py` แล้วเทียบด้วยตาทีละบรรทัด",
        "**งานทั้งหมดอยู่ในเครื่องเดียว** — เครื่องเสียหรือ container ถูกลบ งานสองสัปดาห์หายทั้งหมด"],
        tag="ภาพประกอบสร้างด้วย AI"))

    CTX["kicker"] = "ทฤษฎี Git · 1.3 สิ่งที่เราต้องการ และเหตุผลที่ต้องมี Git"
    add(E.tbl("จากปัญหา 3 ข้อ เราต้องการเครื่องมือที่ทำ 4 อย่างนี้แทนเรา", table("1.3", "สิ่งที่ต้องการ"), tag=""))
    add(dia("Version control จดประวัติการแก้ไขให้ เราจึงเก็บ train.py ไฟล์เดียว", D.after_vc(), [
        "เครื่องมือที่ทำงานแบบนี้เรียกว่า **version control** คือระบบที่จดประวัติการแก้ไขของไฟล์ให้",
        "เราเก็บ `train.py` ชื่อเดิมไฟล์เดียว แต่ย้อนดูทุกรุ่นได้",
        "วิชานี้ใช้ **Git** ซึ่งเป็นระบบที่ใช้กันมากที่สุด"]))

    CTX["kicker"] = "ทฤษฎี Git · 1.4 commit คือภาพถ่ายของงาน ณ เวลาหนึ่ง"
    add(shot("commit คือภาพถ่ายของโฟลเดอร์งาน ทำให้เก็บ train.py ไฟล์เดียวเสมอ", A + "git-03-commit-snapshot.jpg", [
        "แทนที่จะคัดลอกไฟล์แล้วตั้งชื่อใหม่ เราสั่งให้ Git ถ่ายภาพของโฟลเดอร์งานเก็บไว้ ภาพถ่ายหนึ่งใบเรียกว่า **commit**",
        "โฟลเดอร์งานจึงมี `train.py` ไฟล์เดียวเสมอ ส่วนรุ่นเก่าอยู่ในประวัติเป็น commit แทนไฟล์หลายชื่อที่อยู่ปนกัน",
        "ทุก commit มีข้อความอธิบาย ชื่อผู้ทำ และเวลา ไม่ต้องอาศัยชื่อไฟล์เป็นคำอธิบายเดียวที่มี"],
        tag="ภาพประกอบสร้างด้วย AI"))
    add(dia("หนึ่ง commit เก็บสภาพของทุกไฟล์ ณ ตอนนั้น พร้อมข้อความอธิบาย", D.commit_card(2, (0, 1)), [
        "Git เก็บประวัติเป็นหน่วยที่เรียกว่า **commit**",
        "ส่วนแรกคือสภาพของทุกไฟล์ ณ ตอนนั้น เช่น `train.py` รุ่นที่ตั้ง `random_state=42`",
        "ส่วนที่สองคือข้อความอธิบาย เช่น `Add training script with fixed random_state`"], pg="1/2"))
    add(dia("commit ยังจดว่าใครทำ เมื่อไร และ commit ก่อนหน้าคือตัวใด", D.commit_card(4, (2, 3)), [
        "ส่วนที่สามคือผู้ทำและเวลา เช่น `Somchai Student` วันที่ 9 ธ.ค. 2026 เวลา 08:02",
        "ส่วนที่สี่คือ commit ก่อนหน้า เช่น `af1c8f3`",
        "แต่ละ commit มีรหัสประจำตัว เช่น `ed212b4`"], pg="2/2"))
    add(dia("สายของ commit เริ่มที่ commit แรกของ repository", D.chain(1, 0), [
        "`af1c8f3` คือรหัสประจำตัวของ commit แรก",
        "ข้อความอธิบายของ commit นี้คือ `Initial commit`",
        "รหัสของผู้เรียนแต่ละคนจะไม่เหมือนกับในสไลด์"], pg="1/3"))
    add(dia("commit ใหม่จำได้ว่า commit ก่อนหน้าคือตัวใด", D.chain(2, 1), [
        "`ed212b4` เกิดหลัง `af1c8f3`",
        "ใน `ed212b4` มีบันทึกว่า commit ก่อนหน้าคือ `af1c8f3`",
        "แผนภาพเรียงจากเก่าทางซ้าย ไปใหม่ทางขวา"], pg="2/3"))
    add(dia("ประวัติของโปรเจกต์จึงเป็นสายของ commit ที่ต่อกัน", D.chain(3, 2), [
        "`bfc8b3e` ต่อจาก `ed212b4`",
        "ย้อนตามสายนี้ไปดูงานได้ทุกรุ่น",
        "สามตัวนี้คือ commit ตัวอย่างที่จะพบใน LAB ของบทนี้"], pg="3/3"))
    add(widget("ทดลอง: กด git commit เพื่อต่อสายของ commit ทีละตัว", D.w_chain(),
               "commit ทั้ง 5 ตัวคือ commit จริงของ LAB 1 ถึง LAB 3 ป้าย `HEAD -> main` อยู่ที่ commit ล่าสุดเสมอ"))

    CTX["kicker"] = "ทฤษฎี Git · 1.5 พื้นที่ 3 ส่วนของ Git"
    init = [(AF, "README.md")]
    add(shot("Git แบ่งพื้นที่เป็น 3 ส่วน เพื่อให้เราเลือกไฟล์ก่อนถ่ายเป็น commit", A + "git-04-three-areas.jpg", [
        "ถ้าถ่ายทุกไฟล์ทุกครั้ง ไฟล์ที่ทดลองค้างอยู่และไฟล์โมเดลขนาดใหญ่จะติดเข้าไปด้วย Git จึงให้เรา **เลือกก่อนถ่าย**",
        "**Working directory** (โต๊ะทำงาน) คือโฟลเดอร์งานที่เราเห็นและแก้ไฟล์ เช่น `train.py` และ `model.pkl`",
        "**Staging area** (กล่องที่เลือกของใส่แล้ว แต่ยังไม่ปิด) คือรายการไฟล์ที่เลือกไว้สำหรับ commit ถัดไป ด้วย `git add`",
        "**Repository** (ชั้นเก็บกล่องที่ปิดแล้ว) คือประวัติ commit ทั้งหมดในโฟลเดอร์ซ่อน `.git` เมื่อ `git commit` ปิดกล่องแล้วแก้ข้างในไม่ได้อีก"],
        tag="ภาพประกอบสร้างด้วย AI"))
    add(dia("ไฟล์ที่สร้างใหม่อยู่ใน working directory และ Git ยังไม่ได้ติดตาม",
            D.areas(wd=[("train.py", "untracked"), ("model.pkl", "untracked")], repo=init, act="edit"), [
                "เราเขียน `train.py` แล้วรันจนได้ `model.pkl`",
                "ทั้งสองไฟล์อยู่ใน working directory",
                "`git status` เรียกไฟล์แบบนี้ว่า **Untracked files**"],
            post=mini("Untracked files:\n\tmodel.pkl\n\ttrain.py"), pg="1/6"))
    add(dia("git add ย้ายไฟล์ที่เราเลือกเข้า staging area",
            D.areas(wd=[("train.py", "idle"), ("model.pkl", "untracked")], st=[("train.py", "new")], repo=init, act="add"), [
                "พิมพ์ `git add train.py`",
                "`train.py` เข้าไปอยู่ใน staging area",
                "`git status` แสดงไฟล์นี้ใต้ **Changes to be committed**"],
            post=mini("Changes to be committed:\n\tnew file:   train.py"), pg="2/6"))
    add(dia("ขั้น staging ทำให้เลือกได้ว่า commit นี้จะเก็บไฟล์ใด",
            D.areas(wd=[("train.py", "idle"), ("model.pkl", "untracked")], st=[("train.py", "new")], repo=init, ring=(0, 1)), [
                "`train.py` ถูกเลือกแล้ว จะเข้า commit ถัดไป",
                "`model.pkl` ยังอยู่ที่เดิม เพราะเราไม่ได้ `git add`",
                "เราจึงเก็บ `train.py` ได้ โดยยังไม่เก็บไฟล์อื่นที่ค้างอยู่"],
            post=mini("Changes to be committed:\n\tnew file:   train.py\n\nUntracked files:\n\tmodel.pkl"), pg="3/6"))
    add(dia("git commit สร้าง commit ใหม่จากไฟล์ใน staging area",
            D.areas(wd=[("train.py", "idle"), ("model.pkl", "untracked")], repo=[(ED, "train.py", "new")] + init, act="commit"), [
                "พิมพ์ `git commit -m \"ข้อความ\"`",
                "ไฟล์ใน staging area กลายเป็น commit `ed212b4` ใน repository",
                "staging area ว่าง พร้อมสำหรับ commit ถัดไป",
                "`model.pkl` ยังเป็น untracked เหมือนเดิม"], pg="4/6"))
    add(dia("เมื่อแก้ไฟล์ที่ commit แล้ว Git เห็นว่าไฟล์ต่างจาก commit ล่าสุด",
            D.areas(wd=[("train.py", "modified"), ("model.pkl", "untracked")], repo=[(ED, "train.py")] + init, act="edit"), [
                "เราแก้ `train.py` อีกครั้ง",
                "`git status` แสดงไฟล์นี้เป็น **modified**",
                "ต้อง `git add` และ `git commit` อีกรอบ จึงจะเก็บรุ่นใหม่"],
            post=mini("Changes not staged for commit:\n\tmodified:   train.py"), pg="5/6"))
    add(dia("แต่ละพื้นที่มีคำสั่งที่ใช้ดู", D.areas_views(), [
        "`git status` ดู working directory และ staging area",
        "`git diff --staged` ดูสิ่งที่อยู่ใน staging area",
        "`git log` ดูประวัติ commit ใน repository"], pg="6/6"))
    add(widget("ทดลอง: ย้าย train.py ผ่านพื้นที่ 3 ส่วน แล้วอ่าน git status ทุกครั้ง", D.w_areas()))

    CTX["kicker"] = "ทฤษฎี Git · 1.6 Git กับ GitHub: เครื่องเรา กับที่เก็บกลาง"
    add(dia("Git ทำงานในเครื่องของเรา ส่วน GitHub เก็บ repository ไว้บน internet", D.lr(remote=[(AF, "")], local_state="none"), [
        "**Git** คือโปรแกรมที่ทำงานในเครื่องของเรา ในวิชานี้คือใน container `devtools`",
        "**GitHub** คือเว็บไซต์ที่เก็บ repository ไว้บน internet ให้ทีมเข้าถึงร่วมกัน",
        "**private repository** เห็นได้เฉพาะเจ้าของและคนที่ได้รับเชิญ"], pg="1/6"))
    add(dia("git clone คัดลอก repository จาก GitHub ลงมาในเครื่อง ทำครั้งเดียว",
            D.lr(remote=[(AF, "")], local=[(AF, "new")], act="clone"), [
                "พิมพ์ `git clone <url>` ครั้งแรกครั้งเดียว",
                "เครื่องเราได้ repository พร้อมประวัติ commit",
                "repository ในเครื่องเรียกว่า **local** ส่วนบน GitHub เรียกว่า **remote**"], pg="2/6"))
    add(dia("ป้าย main บอกจุดที่เราอยู่ ป้าย origin/main บอกจุดที่ GitHub อยู่",
            D.lr(remote=[(AF, "")], local=[(AF, "")], ltags={0: [M, OM]}, rtags={0: [M]}), [
                "`origin` คือชื่อที่ Git ตั้งให้ remote",
                "ป้าย `main` คือจุดที่เราอยู่",
                "ป้าย `origin/main` คือจุดที่ GitHub อยู่",
                "หลัง clone ทั้งสองป้ายอยู่ที่ commit เดียวกัน"],
            post=mini("Your branch is up to date with 'origin/main'."), pg="3/6"))
    add(dia("commit ใหม่อยู่ในเครื่องเราก่อน เครื่องเราจึงนำ GitHub อยู่ 1 commit",
            D.lr(remote=[(AF, "")], local=[(AF, ""), (ED, "ahead")], ltags={0: [OM], 1: [M]}, rtags={0: [M]}), [
                "`git commit` สร้าง `ed212b4` ใน repository ของเครื่องเรา",
                "ป้าย `main` ขยับไปที่ commit ใหม่",
                "ป้าย `origin/main` ยังอยู่ที่ `af1c8f3` เพราะ GitHub ยังไม่มี commit นี้"],
            post=mini("Your branch is ahead of 'origin/main' by 1 commit.\n  (use \"git push\" to publish your local commits)", hl=["ahead"]), pg="4/6"))
    add(dia("git push ส่ง commit ใหม่ขึ้น GitHub ป้าย origin/main จึงตามมาทัน",
            D.lr(remote=[(AF, ""), (ED, "new")], local=[(AF, ""), (ED, "")], ltags={1: [M, OM]}, rtags={1: [M]}, act="push"), [
                "พิมพ์ `git push`",
                "GitHub ได้ commit `ed212b4`",
                "ป้าย `origin/main` ขยับมาอยู่ที่เดียวกับ `main`"],
            post=mini("Your branch is up to date with 'origin/main'."), pg="5/6"))
    add(dia("commit ที่ยังไม่ได้ push จะหายไป ถ้า container ถูกลบ",
            D.lr(remote=[(AF, ""), (ED, "")], local=[(AF, ""), (ED, ""), (BF, "lost")], ltags={1: [OM]}, rtags={1: [M]}, local_state="deleted"), [
                "commit ที่ยังไม่ได้ `push` อยู่ในเครื่องเราเท่านั้น",
                "ใน `devtools` ถ้าลบ container ก่อน `push` งานส่วนนั้นจะหาย",
                "commit ที่ `push` แล้วยังอยู่บน GitHub และ `clone` กลับมาได้"], pg="6/6"))
    add(widget("ทดลอง: commit, push และลบ container แล้วดูว่า commit ใดหาย", D.w_remote(),
               "commit สีส้มคือ commit ที่ GitHub ยังไม่มี จำนวนของ commit สีส้มตรงกับตัวเลขในข้อความ `ahead of 'origin/main'`"))

    CTX["kicker"] = "ทฤษฎี Git · 1.7 token: กุญแจที่ใช้แทนรหัสผ่าน"
    add(dia("GitHub ไม่รับรหัสผ่านบัญชีเมื่อใช้ Git ผ่าน HTTPS ต้องใช้ token แทน", D.tok_why(), [
        "เมื่อใช้ Git ผ่าน HTTPS GitHub ไม่รับรหัสผ่านบัญชี",
        "เราต้องใช้ **personal access token** แทน",
        "token เป็นข้อความยาวที่ขึ้นต้นด้วย `github_pat_`",
        "token มีค่าเท่ากับรหัสผ่าน"]))
    add(dia("วิชานี้ใช้ token ชนิด fine-grained เพราะจำกัดได้ 3 อย่าง", D.tok_limits(), [
        "**repository ที่เข้าถึงได้** เฉพาะ `complaint-urgency` ถ้า token หลุด repository อื่นไม่ถูกกระทบ",
        "**สิทธิ์** ตั้งเป็น **Contents: Read and write** พอสำหรับ `clone` และ `push`",
        "**อายุ** 90 วัน ครอบคลุมช่วงที่เรียนเรื่อง Git และหมดอายุเอง"]))
    add(dia("token มีค่าเท่ากับรหัสผ่าน จึงมีข้อห้าม 3 ข้อ", D.tok_dont(), [
        "ห้ามใส่ token ใน URL เพราะ Git จะบันทึกลงไฟล์ `.git/config` และคำสั่งจะค้างในประวัติของ shell",
        "ห้ามเขียน token ลงในไฟล์ของโปรเจกต์",
        "ห้ามส่ง token ให้ผู้อื่น หรือถ่ายภาพหน้าจอที่เห็น token"]))

    CTX["kicker"] = "ทฤษฎี Git · 1.8 คำสั่งของสัปดาห์นี้"
    add(E.tbl("สัปดาห์นี้ใช้ 8 คำสั่ง กับ 1 ไฟล์ตั้งค่า", table("1.8", "คำสั่ง"),
              post=note("สัปดาห์นี้ยังไม่ใช้ branch ทุก commit อยู่บน `main`", label="ขอบเขต"), tag=""))
    add(dia("git diff เทียบไฟล์ใน working directory กับ commit ล่าสุด ทีละบรรทัด", D.diff_two(), [
        "ด้านบนคือ `train.py` ใน commit ล่าสุด",
        "ด้านล่างคือ `train.py` ที่เราแก้ใน working directory",
        "ต่างกันหนึ่งบรรทัด: `\"days_late\"` หายไปจาก `FEATURES`"], tag="ตัวอย่างจาก LAB 3", pg="1/2"))
    add(dia("ในผลของ git diff บรรทัด - คือของเดิม และบรรทัด + คือของใหม่", D.diff_out(), [
        "บรรทัดที่ขึ้นต้นด้วย `-` คือของเดิมใน commit ล่าสุด",
        "บรรทัดที่ขึ้นต้นด้วย `+` คือของใหม่ใน working directory",
        "`@@ -4,7 +4,7 @@` คือตำแหน่งบรรทัดที่เปลี่ยนในไฟล์"], tag="ตัวอย่างจาก LAB 3", pg="2/2"))

    # ============================================================ 2 · ทฤษฎี MLOps
    CTX.update(kicker="", group="2 · ทฤษฎี MLOps")
    add(art(E.divider("ส่วนที่ 2", "ทฤษฎี MLOps<br>ผลของโมเดลขึ้นกับอะไร",
                      "<p>โค้ดอย่างเดียวไม่พอจะได้ผลเดิม · reproducibility · อะไรควรอยู่ใน Git</p>"
                      "<p>จบส่วนนี้ ผู้เรียนบอกได้ว่าผลของโมเดลขึ้นกับอะไร และอะไรไม่ควรอยู่ใน Git</p>")))
    CTX["kicker"] = "ทฤษฎี MLOps · 2.1 โค้ดอย่างเดียวไม่พอจะได้ผลเดิม"
    add(dia("ในงาน ML ผลของการเทรนขึ้นกับ 4 อย่าง ไม่ใช่โค้ดอย่างเดียว", D.factors(False), [
        "ในซอฟต์แวร์ทั่วไป โค้ดรุ่นเดียวกันให้ผลเหมือนกันทุกครั้ง",
        "ในงาน ML ผลขึ้นกับ **โค้ด** และ **ค่าที่ตั้ง** เช่น `test_size=0.2`",
        "ผลยังขึ้นกับ **ข้อมูล** เช่น `complaints.csv`",
        "และขึ้นกับ **การสุ่ม** เช่น การแบ่ง train/test"], pg="1/2"))
    add(dia("แต่ละปัจจัยมีผู้เก็บรุ่นต่างกัน Git เก็บได้ 2 จาก 4", D.factors(True), [
        "โค้ดและค่าที่ตั้ง เก็บรุ่นด้วย **Git** เพราะค่าที่ตั้งอยู่ในโค้ด",
        "ข้อมูล เก็บรุ่นด้วย **DVC** ซึ่งเรียนหลังจบหัวข้อ Git",
        "การสุ่ม ควบคุมด้วยการตั้ง `random_state` ให้คงที่"], pg="2/2"))
    CTX["kicker"] = "ทฤษฎี MLOps · 2.2 reproducibility"
    add(dia("Reproducibility คือการรันซ้ำแล้วได้ผลเท่าเดิม", D.repro(), [
        "**Reproducibility** คือการที่คนอื่นหรือตัวเราในอนาคตรันซ้ำแล้วได้ผลเท่าเดิม",
        "ถ้าทำซ้ำไม่ได้ เราจะตอบไม่ได้ว่าโมเดลรุ่นใหม่ดีขึ้นจริง",
        "หรือแค่การสุ่มรอบนี้เข้าข้าง"]))
    add(dia("รัน train.py สามครั้งโดยไม่ตั้ง random_state ผลแกว่งถึง 0.04", D.runs_plot(), [
        "ครั้งที่ 1 ได้ 0.865 ครั้งที่ 2 ได้ 0.905 และครั้งที่ 3 ได้ 0.885",
        "โค้ดและข้อมูลเหมือนเดิมทุกครั้ง",
        "ต่างกันแค่การสุ่มแบ่งข้อมูล"], tag="ผลรันจริงของบทนี้"))
    add(dia("train_test_split สุ่มแบ่งข้อมูลใหม่ทุกครั้ง ชุดทดสอบจึงไม่ใช่ชุดเดิม", D.split(False), [
        "`test_size=0.2` แบ่งข้อมูล 80% ไว้เทรน และ 20% ไว้วัดผล",
        "ทุกครั้งที่รัน แถวที่ถูกเลือกเป็นชุดทดสอบเปลี่ยนไป",
        "วัดผลบนชุดทดสอบคนละชุด accuracy จึงไม่เท่ากัน"], pg="1/2"))
    add(dia("random_state คือเลขตั้งต้นของการสุ่ม เมื่อเลขเท่าเดิม การแบ่งข้อมูลก็เหมือนเดิม", D.split(True), [
        "เพิ่ม `random_state=42` ในบรรทัดที่แบ่งข้อมูล",
        "ชุดทดสอบเป็นชุดเดิมทุกครั้งที่รัน",
        "ทุกครั้งได้ `accuracy = 0.880` และเท่ากับของเพื่อนทุกคน"], pg="2/2"))
    add(widget("ทดลอง: รัน train.py หลายครั้ง แล้วเปิด random_state=42", D.w_run()))

    CTX["kicker"] = "ทฤษฎี MLOps · 2.3 อะไรควรอยู่ใน Git"
    add(shot("ไฟล์ข้อความขนาดเล็กควรอยู่ใน Git ส่วนข้อมูล โมเดล และความลับอยู่นอก Git", A + "story-02.jpg", [
        "**ควร**: โค้ด เช่น `train.py` และ `make_data.py` เป็นไฟล์ข้อความขนาดเล็ก ดูความต่างรายบรรทัดได้",
        "**ควร**: ผลวัดขนาดเล็ก เช่น `result.txt` ทำให้เห็นว่า commit ใดได้ผลเท่าไร",
        "**ไม่ควร**: ข้อมูล เช่น `complaints.csv` และโมเดล เช่น `model.pkl`",
        "**ห้าม**: ความลับ เช่น token และไฟล์ `.env`"], tag="ภาพประกอบสร้างด้วย AI"))
    add(dia("ข้อมูลมีขนาดใหญ่ และโมเดลสร้างใหม่ได้ จึงไม่ควรอยู่ใน Git", D.not_in_git(), [
        "ข้อมูลจริงมีขนาดใหญ่ และ GitHub ปฏิเสธไฟล์เกิน 100 MB",
        "โมเดล เช่น `model.pkl` เป็นไฟล์ที่สร้างใหม่ได้จากโค้ดกับข้อมูล",
        "Git แสดงความต่างของไฟล์โมเดลไม่ได้"]))
    add(dia("ความลับที่เข้า Git แล้ว ลบออกจากประวัติยาก", D.secret(), [
        "ความลับ เช่น token และไฟล์ `.env` ห้ามอยู่ใน Git",
        "ใครเข้าถึง repository ได้ก็เห็น",
        "ลบออกจากประวัติยาก เพราะ commit เก่ายังเก็บไฟล์นั้นไว้"]))
    add(widget("ทดลอง: ไฟล์ 6 ตัวของบทนี้ ตัวใดควรอยู่ใน Git", D.w_sort()))

    # ============================================================ 3 · Git ช่วยงาน ML ตรงไหน
    CTX.update(kicker="", group="3 · Git ช่วยงาน ML ตรงไหน")
    add(art(E.divider("ส่วนที่ 3", "Git ช่วยงาน ML ตรงไหน",
                      "<p>จับคู่คำถามในงาน ML กับคำสั่ง Git ทีละข้อ รวม 5 ข้อ</p><p>ปิดท้ายด้วยสิ่งที่ Git ไม่ได้ช่วย</p>")))
    CTX["kicker"] = "Git ช่วยงาน ML ตรงไหน · คำถามในงาน ML กับคำตอบของ Git"
    heads = ["โค้ดเทรนอยู่ที่ไหน: private repository บน GitHub และ git push",
             "ผลที่รายงานมาจากโค้ดรุ่นใด: commit ที่มีทั้ง train.py และ result.txt",
             "ผลตกจากเมื่อวาน เราแก้อะไรไป: git status และ git diff",
             "รุ่นก่อนหน้าได้ผลเท่าไร: git log และ git diff HEAD~1 HEAD",
             "กันโมเดลกับข้อมูลไม่ให้ขึ้น repository: ไฟล์ .gitignore"]
    for k, h in enumerate(heads):
        add(wide(h, D.match(k + 1), pg="%d/5" % (k + 1)))
    add(dia("Git ไม่เก็บรุ่นของข้อมูลและโมเดล", D.no_help(), [
        "Git **ไม่เก็บ** รุ่นของข้อมูลและโมเดล",
        "ถ้า `complaints.csv` เปลี่ยน ประวัติใน Git จะไม่บอกอะไร",
        "เรื่องนี้แก้ด้วย **DVC** หลังจบหัวข้อ Git"]))

    # ============================================================ 4 · สถานการณ์
    CTX.update(kicker="", group="4 · สถานการณ์ของสัปดาห์นี้")
    add(art(E.divider("ส่วนที่ 4", "สถานการณ์ของสัปดาห์นี้<br>งานอยู่ในเครื่องเดียว",
                      "<p>เรื่องเดียวกับ Week 01: ร้านค้าออนไลน์ที่ต้องการโมเดลทำนายคำร้องเร่งด่วน</p>"
                      "<p>ผู้เรียนรับบทนักศึกษาฝึกงานในทีม ML</p>")))
    CTX["kicker"] = "สถานการณ์ของสัปดาห์นี้ · งานอยู่ในเครื่องเดียว"
    add(dia("ทีม ML ต้องการโมเดลที่ทำนายว่าคำร้องเรื่องใดเร่งด่วน", D.business(), [
        "ร้านค้าออนไลน์ได้รับคำร้องจากลูกค้าวันละหลายพันเรื่อง",
        "โมเดลทำนายว่า **คำร้องเรื่องใดเร่งด่วน**",
        "คำร้องเร่งด่วนถูกส่งให้เจ้าหน้าที่ดูแลก่อน",
        "คุณเป็นนักศึกษาฝึกงานในทีม ML"]))
    add(shot("วันศุกร์ได้ accuracy 0.905 แต่วันจันทร์รันซ้ำได้ 0.865", A + "story-01.jpg", [
        "วันศุกร์คุณเทรนโมเดลเสร็จใน `devtools` ได้ accuracy 0.905 และรายงานพี่เลี้ยงไปแล้ว",
        "วันจันทร์พี่เลี้ยงขอดูโค้ด คุณรันซ้ำให้ดู ได้ 0.865",
        "พี่เลี้ยงถามสามข้อ: ตัวเลขไหนคือของจริง โค้ดอยู่ที่ไหนนอกจากในเครื่องของคุณ และถ้า container นี้ถูกลบ งานที่ทำมาจะเหลืออะไร"], tag="ภาพประกอบสร้างด้วย AI"))
    add(E.tbl("ข้อมูลคือ complaints.csv จำนวน 2,000 แถว หนึ่งแถวคือหนึ่งคำร้อง", table("4. สถานการณ์", "คอลัมน์"), tag="ข้อมูลสมมติ"))
    add(wide("LAB 2 ตอบคำถามของพี่เลี้ยงทั้งสามข้อ และ LAB 3 ตอบคำถามที่จะตามมา", D.labmap(),
             "LAB 1 เตรียมที่เก็บกลางบน GitHub ก่อน จึงยังไม่ตอบคำถามข้อใดโดยตรง"))

    # ============================================================ LAB 1
    WEB, TERM = "ทำในเบราว์เซอร์ที่ github.com", "ทำใน Terminal ของ JupyterLab"
    L = lab_steps(1)
    title, ps = lab_head(1)
    CTX.update(kicker="", group="LAB 1 · private repository, token และ clone")
    add(art(E.divider("LAB 1", title, small="LAB 1 จาก 3", sub_html="".join(p(x) for x in ps) + "<p>ขั้นที่ 1–7 ทำในเบราว์เซอร์ที่ github.com · ขั้นที่ 8–11 ทำใน Terminal ของ JupyterLab</p>")))

    def k1(n, where):
        CTX["kicker"] = "LAB 1 · ขั้นที่ %d จาก 11 · %s" % (n, where)

    k1(1, WEB)
    add(shot("สร้าง repository ชื่อ complaint-urgency แบบ Private และเปิด Add README", A + "lab1-a-create-repo.gif", [
        "เปิด `github.com/new` หรือกดปุ่ม **+** มุมขวาบน แล้วเลือก **New repository**",
        "ช่อง **Repository name** พิมพ์ `complaint-urgency` รอจนขึ้นข้อความสีเขียว `complaint-urgency is available.`",
        "ที่ **Choose visibility** คลิกปุ่ม **Public** แล้วเลือก **Private**",
        "เปิดสวิตช์ **Add README** ให้เป็น **On** แล้วกด **Create repository**"]))
    add(shot("ค่าที่ตั้งสองค่ามีเหตุผล: Private และ Add README", A + "lab1-03-repo-readme-create.png", [
        "**Private**: โค้ดและผลของทีมไม่ควรเปิดให้ทุกคนเห็น",
        "**Add README**: ทำให้ repository มี commit แรก จึง `clone` ลงมาแล้วมี branch `main` พร้อมใช้",
        "ตรวจสองค่านี้ แล้วกด **Create repository**"]))
    k1(2, WEB)
    add(shot("repository ที่ได้ต้องมีป้าย Private และไฟล์ README.md", A + "lab1-04-repo-created.png", [
        "ป้าย **Private** อยู่ข้างชื่อ repository",
        "ไฟล์ `README.md` อยู่ในรายการไฟล์",
        "ต้องเห็นครบทั้ง 2 อย่างก่อนไปขั้นถัดไป"]))
    k1(3, WEB)
    add(shot("ไปที่หน้าสร้าง token: รูปโปรไฟล์ แล้ว Settings แล้ว Developer settings", A + "lab1-b-token-menu.gif", [
        "คลิก **รูปโปรไฟล์** มุมขวาบน แล้วเลือก **Settings**",
        "เลื่อนเมนูด้านซ้ายลงล่างสุด คลิก **Developer settings**",
        "คลิก **Personal access tokens** แล้วเลือก **Fine-grained tokens**",
        "กด **Generate new token**"],
        post=note("พิมพ์ `github.com/settings/personal-access-tokens/new` ในแถบที่อยู่ จะไปถึงฟอร์มเดียวกัน", label="ทางลัด")))
    k1(4, WEB)
    add(shot("ตั้งชื่อ token ว่า devtools-mlops และตั้งอายุ 90 วัน", A + "lab1-c-token-form.gif", [
        "ช่อง **Token name** พิมพ์ `devtools-mlops`",
        "ที่ **Expiration** คลิกปุ่ม แล้วเลือก **90 days**",
        "ช่อง **Resource owner** ปล่อยเป็นชื่อบัญชีของเรา",
        "ภาพเคลื่อนไหวนี้แสดงต่อถึงขั้นที่ 5"]))
    k1(5, WEB)
    add(two("จำกัดให้ token เข้าถึง repository เดียว คือ complaint-urgency", A + "lab1-11-token-repo.png", A + "lab1-12-token-repo-selected.png", [
        "ที่ **Repository access** เลือก **Only select repositories**",
        "คลิก **Select repositories** พิมพ์ `complaint-urgency` ในช่องค้นหา แล้วติ๊กเลือก",
        "ปิดหน้าต่างเลือก แล้วตรวจว่าขึ้น **Selected 1 repository.** และชื่อ repository ของเรา"]))
    k1(6, WEB)
    add(two("ให้สิทธิ์ Contents แบบ Read and write", A + "lab1-13-token-permission.png", A + "lab1-14-token-read-write.png", [
        "ที่หัวข้อ **Permissions** กด **Add permissions** พิมพ์ `Contents` แล้วติ๊กเลือก",
        "ที่แถว **Contents** คลิกปุ่ม **Access: Read-only** แล้วเลือก **Read and write**",
        "GitHub เพิ่มสิทธิ์ **Metadata: Read-only** ให้เองหนึ่งแถว ไม่ต้องแก้"]))
    k1(7, WEB)
    add(shot("ตรวจสิทธิ์ แล้วกด Generate token สองครั้ง", A + "lab1-d-token-permission.gif", [
        "ตรวจว่าแถว Contents เป็น **Read and write** แล้วกด **Generate token**",
        "GitHub แสดงสรุป: 2 permissions for 1 repository กด **Generate token** อีกครั้ง",
        "ภาพเคลื่อนไหวนี้ทวนขั้นที่ 6 และ 7 ต่อเนื่องกัน ค่า token ในภาพถูกแทนด้วยตัวอักษร X"]))
    add(shot("GitHub แสดง token ให้เห็นครั้งเดียว ต้องคัดลอกเก็บทันที", A + "lab1-17-token-created.png", [
        "กดปุ่มคัดลอกท้ายช่อง token",
        "วางเก็บไว้ในที่ปลอดภัยบนเครื่องของเรา เช่น โปรแกรมจัดการรหัสผ่าน ห้ามเก็บไว้ในโฟลเดอร์ของโปรเจกต์",
        "ต้องใช้ token นี้อีกใน Week 03 และ 04",
        "ถ้าปิดหน้านี้ก่อนคัดลอก ต้องลบ token แล้วสร้างใหม่ตั้งแต่ขั้นที่ 3"]))
    k1(8, TERM)
    add(lab("ตั้งชื่อและอีเมลของผู้ commit ด้วย git config", [
        p("เปิด JupyterLab ที่ `localhost:8885/lab` คลิก **Terminal** แล้วพิมพ์ทีละคำสั่ง ใช้ชื่อและอีเมลของตัวเอง"),
        cmd(cb(L[8], "bash")),
        steps(["`user.name` และ `user.email` คือชื่อและอีเมลที่จะถูกบันทึกในทุก commit ควรใช้อีเมลเดียวกับบัญชี GitHub",
               "`init.defaultBranch main` ให้ repository ที่สร้างใหม่ในเครื่องใช้ชื่อ branch หลักว่า `main` เหมือน GitHub ตั้งครั้งเดียวแล้วใช้ได้ตลอดวิชา"])],
        gif(A + "lab1-e-git-config.gif", "ภาพเคลื่อนไหวจาก Terminal จริงใน `devtools` ครอบคลุมขั้นที่ 8 และ 9"), lf=1, rf=1))
    k1(9, TERM)
    add(lab("ให้ Git จำ token ไว้ในหน่วยความจำ 4 ชั่วโมง", [
        cmd(cb(L[9], "bash")), lb("ผลที่ต้องได้"), out(cb(L[9], "text"), hl=["credential.helper"])],
        '<div class="side">%s</div>' % steps([
            "`credential.helper cache` ทำให้ Git จำ token ไว้ในหน่วยความจำ 14,400 วินาที (4 ชั่วโมง)",
            "เราจึงวาง token ครั้งเดียวต่อคาบ",
            "Git ไม่เขียน token ลงไฟล์"]), rf=0.8))
    k1(10, TERM)
    add(lab("clone repository ลงมาที่ /workspace และวาง token ที่ช่อง Password", [
        p("เปลี่ยน `<ชื่อผู้ใช้>` เป็นชื่อบัญชี GitHub ของตัวเอง"), cmd(cb(L[10], "bash")),
        lb("Git จะถาม 2 อย่าง"), out(cb(L[10], "text"), hl=["Username", "Password"])],
        '<div class="side">%s</div>' % steps([
            "ที่ `Username` พิมพ์ชื่อบัญชี GitHub แล้วกด Enter",
            "ที่ `Password` **วาง token** (ไม่ใช่รหัสผ่านบัญชี) ด้วย `Ctrl+V` หรือคลิกขวาแล้วเลือก **Paste** จากนั้นกด Enter",
            "ขณะวางจะไม่มีตัวอักษรขึ้นบนจอ ให้วางครั้งเดียว"])))
    k1(11, TERM)
    add(lab("ตรวจว่าเชื่อมต่อแล้ว ด้วย git status และ git log --oneline", [
        cmd(cb(L[11], "bash")), lb("ผลที่ต้องได้ (รหัส commit ของแต่ละคนไม่เหมือนกัน)"),
        out(cb(L[11], "text", 0), hl=["up to date"]), out(cb(L[11], "text", 1)),
        p("`Initial commit` คือ commit ที่ GitHub สร้างให้ตอนเราเปิด **Add README** ในขั้นที่ 1"),
        p("ข้อความในวงเล็บคือป้ายบอกตำแหน่ง: `HEAD -> main` คือจุดที่เราอยู่ และ `origin/main` คือจุดที่ GitHub อยู่ ตอนนี้ทั้งสองอยู่ที่ commit เดียวกัน")],
        gif(A + "lab1-f-check-clone.gif", "ภาพเคลื่อนไหวจาก Terminal จริงใน `devtools`")))
    CTX["kicker"] = "LAB 1 · ถ้าไม่ได้ผลตามนี้"
    add(E.tbl("อาการที่พบบ่อยของ LAB 1 มี 4 แบบ ส่วนใหญ่มาจากการวาง token", tb(L[11], "อาการ"), tag=""))

    # ============================================================ LAB 2
    L = lab_steps(2)
    title, ps = lab_head(2)
    CTX.update(kicker="", group="LAB 2 · commit แรก: โค้ดเทรนที่ทำซ้ำได้")
    add(art(E.divider("LAB 2", title, small="LAB 2 จาก 3", sub_html="".join(p(x) for x in ps) + "<p>ทำต่อใน Terminal ของ JupyterLab ที่โฟลเดอร์ <code>/workspace/complaint-urgency</code></p>")))

    def k2(n):
        CTX["kicker"] = "LAB 2 · ขั้นที่ %d จาก 10 · %s" % (n, TERM)

    k2(1)
    add(lab("สร้างไฟล์ข้อมูล complaints.csv ด้วยสคริปต์ make_data.py", top=[cmd(cb(L[1], "bash"))], left=[
        lb("ผลที่ต้องได้"), out(cb(L[1], "text")),
        p("สคริปต์ [`make_data.py`](starter/make_data.py) สร้างข้อมูลสมมติด้วย seed คงที่ ทุกเครื่องจึงได้ `complaints.csv` เหมือนกัน")],
        right=svgbox(D.areas(wd=[("complaints.csv", "untracked"), ("make_data.py", "untracked")], repo=[(AF, "README.md")], act="edit", small=True))
        + cap("ไฟล์ใหม่ 2 ไฟล์อยู่ใน working directory และ Git ยังไม่ได้ติดตาม")))
    k2(2)
    code = cb(L[2], "python")
    add(lab("สร้างไฟล์ train.py ใน JupyterLab แล้ววางโค้ดเทรน", [py(code, "sm")],
            '<div class="side">%s</div>' % steps([
                "ในแถบไฟล์ด้านซ้ายของ JupyterLab ดับเบิลคลิกเข้าโฟลเดอร์ `workspace` แล้ว `complaint-urgency`",
                "กดปุ่ม **+** สีน้ำเงินเหนือแถบไฟล์เพื่อเปิด Launcher แล้วคลิก **Python File** จะได้ไฟล์ `untitled.py` ในโฟลเดอร์นี้",
                "คลิกขวาที่ `untitled.py` เลือก **Rename** แล้วพิมพ์ `train.py`",
                "คัดลอกโค้ดด้านซ้ายไปวางในไฟล์ แล้วกด `Ctrl+S`"]), lf=1.35, rf=1))
    add(lab("train.py แบ่งข้อมูล เทรนโมเดล แล้วบันทึกโมเดลกับผลวัดเป็นไฟล์",
            [marked(code, ["train_test_split(X, y", "LogisticRegression()", "joblib.dump", 'open("result.txt"'])],
            '<div class="side">%s</div>' % steps([
                "`train_test_split(..., test_size=0.2)` แบ่งข้อมูล 80% ไว้เทรน และ 20% ไว้วัดผล",
                "`LogisticRegression()` คือโมเดลจำแนกแบบพื้นฐานของ scikit-learn",
                "`joblib.dump(model, \"model.pkl\")` บันทึกโมเดลที่เทรนแล้วเป็นไฟล์",
                "`result.txt` บันทึกผลวัดเป็นไฟล์ข้อความ เพื่อเก็บคู่กับโค้ดใน Git"]), lf=1.35, rf=1))
    k2(3)
    add(lab("สถานการณ์: รันสองครั้ง ได้ผลไม่เท่ากัน ทั้งที่โค้ดและข้อมูลเหมือนเดิม", [
        cmd(cb(L[3], "bash")), lb("แต่ละครั้งพิมพ์คำเตือนหลายบรรทัด แล้วจบด้วยบรรทัดผล เช่น"),
        out(cb(L[3], "text", 0)), out(cb(L[3], "text", 1)),
        p("นี่คือสิ่งที่เกิดกับคุณในวันศุกร์และวันจันทร์ `train_test_split` สุ่มแบ่งข้อมูลใหม่ทุกครั้ง ชุดทดสอบจึงไม่ใช่ชุดเดิม"),
        p("คำเตือน `ConvergenceWarning: lbfgs failed to converge` ยังไม่ต้องแก้ในสัปดาห์นี้ เราจะแก้ใน Week 03")],
        gif(A + "lab2-a-not-reproducible.gif", "ผลในภาพคือ 0.880 กับ 0.907 ผลของผู้เรียนจะต่างจากนี้เพราะเป็นการสุ่ม"), lf=0.9, rf=1.2))
    k2(4)
    add(lab("เพิ่ม random_state=42 แล้วรันสองครั้ง ได้ 0.880 เท่ากัน", top=[
        '<p class="lead2">%s</p>' % md("เปิด `train.py` แก้บรรทัดที่แบ่งข้อมูล โดยเพิ่ม `random_state=42` แล้วกด `Ctrl+S`"), py(cb(L[4], "python"))], left=[
        cmd(cb(L[4], "bash")), lb("ทั้งสองครั้งต้องได้ผลเท่ากัน และเท่ากับของเพื่อนทุกคน"), out(cb(L[4], "text")),
        p("คำตอบของพี่เลี้ยงข้อ 1: ทั้ง 0.905 และ 0.865 ไม่ใช่ตัวเลขที่ใช้อ้างอิงได้ ตัวเลขที่ทำซ้ำได้คือ **0.880**")],
        right=gif(A + "lab2-b-fixed-seed.gif", "ภาพเคลื่อนไหวจาก Terminal จริงใน `devtools`"), lf=0.9, rf=1.2))
    k2(5)
    add(lab("git status แสดงไฟล์ทั้ง 5 เป็น Untracked files", [
        cmd(cb(L[5], "bash")), out(cb(L[5], "text"), hl=["Untracked files"]),
        p("**Untracked files** คือไฟล์ที่อยู่ใน working directory แต่ Git ยังไม่ได้ติดตาม ตอนนี้ทั้ง 5 ไฟล์ยังไม่อยู่ในประวัติ")],
        gif(A + "lab2-c-status-add.gif", "ภาพเคลื่อนไหวจาก Terminal จริง ครอบคลุมขั้นที่ 5 และ 6")))
    k2(6)
    add(lab("git add เลือกเฉพาะไฟล์โค้ด 2 ไฟล์เข้า staging area", [
        p("เราเลือกเฉพาะไฟล์โค้ด 2 ไฟล์"), cmd(cb(L[6], "bash")), out(cb(L[6], "text"), hl=["Changes to be committed"])],
        svgbox(D.areas(wd=[("complaints.csv", "untracked"), ("model.pkl", "untracked"), ("result.txt", "untracked"),
                           ("make_data.py", "idle"), ("train.py", "idle")],
                       st=[("make_data.py", "new"), ("train.py", "new")], repo=[(AF, "README.md")], act="add", small=True))
        + cap("ไฟล์ข้อมูลกับโมเดลไม่ควรเข้า Git ส่วน `result.txt` จะเก็บใน LAB 3 พร้อมกับการตั้ง `.gitignore`")))
    k2(7)
    add(lab("git commit สร้าง commit จากไฟล์ 2 ตัวใน staging area", [
        cmd(cb(L[7], "bash")), out(cb(L[7], "text")),
        p("ข้อความหลัง `-m` ควรบอกว่า commit นี้ทำอะไร คนที่อ่านประวัติภายหลังจะเห็นข้อความนี้ก่อนเห็นโค้ด")],
        gif(A + "lab2-d-commit-log.gif", "ภาพเคลื่อนไหวจาก Terminal จริง ครอบคลุมขั้นที่ 7 และ 8")))
    k2(8)
    add(lab("git log และ git status บอกตรงกันว่าเครื่องเรานำ GitHub อยู่ 1 commit", [
        cmd(cb(L[8], "bash")), out(cb(L[8], "text", 0)), out(cb(L[8], "text", 1), hl=["ahead of"]),
        p("ถ้าลบ container ตอนนี้ commit นี้จะหาย · ถ้าคำสั่งของ Git ค้างที่เครื่องหมาย `:` หรือ `(END)` ให้กด `q` เพื่อออก")],
        svgbox(D.lr(remote=[(AF, "")], local=[(AF, ""), (ED, "ahead")], ltags={0: [OM], 1: [M]}, rtags={0: [M]}, small=True))))
    k2(9)
    add(lab("git push ส่ง commit ขึ้น GitHub โดย Git ไม่ถาม token อีก", [
        cmd(cb(L[9], "bash")), lb("บรรทัดสุดท้ายต้องเป็นรูปแบบนี้"), out(cb(L[9], "text"), hl=["main -> main"]),
        p("Git ไม่ถาม token อีก เพราะจำไว้จากขั้น clone ถ้าเกิน 4 ชั่วโมงแล้ว Git จะถามใหม่ ให้วาง token เดิม")],
        svgbox(D.lr(remote=[(AF, ""), (ED, "new")], local=[(AF, ""), (ED, "")], ltags={1: [M, OM]}, rtags={1: [M]}, act="push", small=True))))
    k2(10)
    CTX["kicker"] = "LAB 2 · ขั้นที่ 10 จาก 10 · ทำในเบราว์เซอร์ที่ github.com"
    add(dia("บน GitHub ต้องเห็น 3 ไฟล์ และต้องไม่เห็น complaints.csv กับ model.pkl",
            D.lr(rfiles=["README.md", "make_data.py", "train.py"],
                 lfiles=["README.md", "make_data.py", "train.py", ("complaints.csv", "untracked"), ("model.pkl", "untracked"), ("result.txt", "untracked")],
                 rsub="หน้า repository หลังกดรีเฟรช", lsub="โฟลเดอร์ /workspace/complaint-urgency"), [
                "เปิดหน้า repository บน GitHub แล้วกดรีเฟรช",
                "ต้องเห็น 3 ไฟล์: `README.md`, `make_data.py`, `train.py` และข้อความ commit ของเรา",
                "ต้อง **ไม่** เห็น `complaints.csv` และ `model.pkl`",
                "คำถามข้อ 2 และ 3 มีคำตอบแล้ว: โค้ดอยู่บน GitHub และถ้า container ถูกลบ เรา clone กลับมาได้"]))
    CTX["kicker"] = "LAB 2 · ถ้าไม่ได้ผลตามนี้"
    add(E.tbl("อาการที่พบบ่อยของ LAB 2 มี 5 แบบ", tb(L[10], "อาการ"), tag=""))

    # ============================================================ LAB 3
    L = lab_steps(3)
    title, ps = lab_head(3)
    CTX.update(kicker="", group="LAB 3 · diff, log และ .gitignore")
    add(art(E.divider("LAB 3", title, small="LAB 3 จาก 3", sub_html="".join(p(x) for x in ps))))

    def k3(n):
        CTX["kicker"] = "LAB 3 · ขั้นที่ %d จาก 10 · %s" % (n, TERM)

    IGN = [("complaints.csv", "ignored"), ("model.pkl", "ignored")]
    k3(1)
    add(lab("สร้างไฟล์ .gitignore บอกชื่อไฟล์ที่ Git ไม่ต้องติดตาม", [
        p("ในโฟลเดอร์ `/workspace/complaint-urgency` สร้างไฟล์ชื่อ `.gitignore` (มีจุดนำหน้า) ด้วยคำสั่งนี้"),
        cmd(cb(L[1], "bash")), out(cb(L[1], "text")),
        p("แต่ละบรรทัดคือชื่อไฟล์หรือโฟลเดอร์ที่ Git ไม่ต้องติดตาม ส่วน `__pycache__/` คือโฟลเดอร์ที่ Python สร้างเองเมื่อรันโค้ด ไม่ใช่งานของเรา")],
        gif(A + "lab3-a-gitignore.gif", "ภาพเคลื่อนไหวจาก Terminal จริง ครอบคลุมขั้นที่ 1 ถึง 3"), lf=1.15, rf=1))
    k3(2)
    add(lab("เมื่อมี .gitignore ไฟล์ข้อมูลและโมเดลหายไปจากรายการของ git status", [
        cmd(cb(L[2], "bash")), out(cb(L[2], "text"), hl=[".gitignore", "result.txt"]),
        p("`complaints.csv` และ `model.pkl` หายไปจากรายการ ไฟล์ยังอยู่ในโฟลเดอร์ แต่ Git ไม่สนใจแล้ว")],
        svgbox(D.areas(wd=[(".gitignore", "untracked"), ("result.txt", "untracked")] + IGN, repo=[(ED, ""), (AF, "")], small=True))))
    k3(3)
    add(lab("commit ไฟล์ .gitignore พร้อมผลวัด result.txt", [
        cmd(cb(L[3], "bash")), out(cb(L[3], "text")),
        p("เราเก็บ `result.txt` เพราะเป็นไฟล์ข้อความขนาดเล็ก และทำให้แต่ละ commit บอกได้ว่าโค้ดรุ่นนั้นได้ผลเท่าไร")],
        svgbox(D.areas(wd=IGN, repo=[(BF, "", "new"), (ED, ""), (AF, "")], act="commit", small=True))))
    k3(4)
    add(lab("สถานการณ์: ทดลองลบ days_late ออกจาก FEATURES แล้วลืมว่าแก้อะไรไป", [
        p("เปิด `train.py` ลบ `\"days_late\", ` ออกจาก `FEATURES` ให้เหลือแบบนี้ แล้วกด `Ctrl+S`"), py(cb(L[4], "python")),
        cmd(cb(L[4], "bash")), lb("บรรทัดสุดท้าย"), out(cb(L[4], "text")),
        p("สมมติว่าคุณปิดเครื่องกลับบ้าน และวันจันทร์จำไม่ได้แล้วว่าแก้อะไร รู้แค่ว่าผลไม่ใช่ 0.880")],
        gif(A + "lab3-b-status-diff.gif", "ภาพเคลื่อนไหวจาก Terminal จริง ครอบคลุมขั้นที่ 4 และ 5"), lf=1.15, rf=1))
    k3(5)
    add(lab("git status บอกว่าไฟล์ใดต่างจาก commit ล่าสุด", [
        cmd(cb(L[5], "bash", 0)), out(cb(L[5], "text", 0), hl=["modified:"]),
        p("`modified` บอกว่าสองไฟล์นี้ต่างจาก commit ล่าสุด ขั้นต่อไปคือดูว่าต่างตรงไหน")],
        svgbox(D.areas(wd=[("result.txt", "modified"), ("train.py", "modified")] + IGN, repo=[(BF, ""), (ED, ""), (AF, "")], small=True))))
    add(lab("git diff ชี้บรรทัดที่เปลี่ยน: days_late ถูกลบ และ accuracy ลดจาก 0.880 เป็น 0.858", [
        cmd(cb(L[5], "bash", 1)), out(cb(L[5], "text", 1), diff=True)],
        '<div class="side">%s</div>' % steps([
            "บรรทัดที่ขึ้นต้นด้วย `-` คือของเดิมใน commit ล่าสุด",
            "บรรทัดที่ขึ้นต้นด้วย `+` คือของใหม่ใน working directory",
            "`@@ -4,7 +4,7 @@` คือตำแหน่งบรรทัดที่เปลี่ยนในไฟล์",
            "คำตอบ: `days_late` ถูกลบออกจาก `FEATURES` และ accuracy ลดจาก 0.880 เป็น 0.858"]), lf=1.5, rf=1))
    k3(6)
    add(lab("เก็บการทดลองนี้เป็น commit แม้ผลจะแย่ลง", [
        p("ผลการทดลองมีค่า แม้จะแย่ลง เราเก็บไว้เป็นหลักฐานว่าเคยลองแล้ว"), cmd(cb(L[6], "bash")), out(cb(L[6], "text"))],
        gif(A + "lab3-c-log-compare.gif", "ภาพเคลื่อนไหวจาก Terminal จริง ครอบคลุมขั้นที่ 6 ถึง 8"), lf=1, rf=1.05))
    k3(7)
    add(lab("git log แสดง commit ล่าสุดไว้บนสุด และ GitHub ยังไม่มี 2 commit บนสุด", [
        cmd(cb(L[7], "bash", 0)), out(cb(L[7], "text", 0), hl=["origin/main"]),
        lb("ถ้าต้องการเห็นผู้ทำและเวลา ใช้ `git log -1` เพื่อดู commit ล่าสุดแบบเต็ม"),
        cmd(cb(L[7], "bash", 1)), out(cb(L[7], "text", 1))],
        svgbox(D.lr(remote=[(AF, ""), (ED, "")], local=[(AF, ""), (ED, ""), (BF, "ahead"), (B0, "ahead")],
                    ltags={1: [OM], 3: [M]}, rtags={1: [M]}, small=True)), lf=1.3, rf=1))
    k3(8)
    add(lab("เทียบ result.txt ของสอง commit ได้ โดยไม่ต้องเทรนใหม่", [
        p("`HEAD` คือ commit ล่าสุด และ `HEAD~1` คือ commit ก่อนหน้าหนึ่งขั้น"),
        cmd(cb(L[8], "bash")), out(cb(L[8], "text"), diff=True),
        p("เพราะเราเก็บ `result.txt` ไว้ใน Git เราจึงถามได้ว่าผลของสองรุ่นต่างกันเท่าไรโดยไม่ต้องเทรนใหม่")],
        svgbox(D.headpair())))
    k3(9)
    add(lab("ใส่ days_late กลับ ตรวจว่าได้ 0.880 แล้วจึง commit และ push", [
        p("เปิด `train.py` ใส่ `\"days_late\", ` กลับเข้าไปใน `FEATURES` ให้เหมือนเดิม แล้วกด `Ctrl+S`"), py(cb(L[9], "python")),
        cmd(cb(L[9], "bash", 0)),
        p("บรรทัดสุดท้ายต้องกลับเป็น `accuracy = 0.880` ถ้ายังไม่ใช่ ให้ตรวจ `FEATURES` อีกครั้งก่อนไปต่อ"),
        cmd(cb(L[9], "bash", 1)), p("`git push` ต้องจบด้วย `main -> main`")],
        svgbox(D.lr(remote=[(AF, ""), (ED, ""), (BF, "new"), (B0, "new"), (F1, "new")],
                    local=[(AF, ""), (ED, ""), (BF, ""), (B0, ""), (F1, "")], ltags={4: [M, OM]}, rtags={4: [M]}, act="push", small=True))))
    k3(10)
    add(lab("ป้าย origin/main กลับมาอยู่ที่ commit บนสุด GitHub มีครบทั้ง 5 commit", [
        cmd(cb(L[10], "bash")), out(cb(L[10], "text"), hl=["origin/main"], cls="sm"),
        p("เปิดหน้า repository บน GitHub ต้องเห็น 5 ไฟล์ และไม่มี `complaints.csv` กับ `model.pkl` กดที่ข้อความ **5 Commits** จะเห็นประวัติตรงกับ `git log --oneline`")],
        svgbox(D.lr(rfiles=[".gitignore", "README.md", "make_data.py", "result.txt", "train.py"],
                    lfiles=[".gitignore", "README.md", "make_data.py", "result.txt", "train.py"] + IGN,
                    rsub="หน้า repository: 5 ไฟล์ 5 Commits", lsub="โฟลเดอร์ /workspace/complaint-urgency", small=True)), lf=1.45, rf=1))
    CTX["kicker"] = "LAB 3 · ถ้าไม่ได้ผลตามนี้"
    add(E.tbl("อาการที่พบบ่อยของ LAB 3 มี 4 แบบ", tb(L[10], "อาการ"), tag=""))

    # ============================================================ สรุป
    CTX.update(kicker="สรุปของสัปดาห์", group="สรุป")
    add(E.tbl("คำถามของพี่เลี้ยงทุกข้อมีคำตอบแล้ว หลังทำ LAB ครบ", table("สรุปของสัปดาห์", "คำถามของพี่เลี้ยง"), tag=""))
    CTX["kicker"] = "สิ่งที่ต้องส่ง"
    add(dia("สิ่งที่ต้องส่งมี 3 อย่าง: repository, ภาพ git log และคำตอบสั้น 2 ข้อ",
            D.lr(remote=[(c[0], "") for c in D.COMMITS], local=[(c[0], "") for c in D.COMMITS], ltags={4: [M, OM]}, rtags={4: [M]}), [
                "ลิงก์ repository `complaint-urgency` (ผู้สอนจะแจ้งวิธีเชิญเข้า repository)",
                "ภาพหน้าจอผลของ `git log --oneline` ที่มี 5 commit",
                "คำตอบสั้น ๆ 2 ข้อ: (ก) ทำไม `model.pkl` จึงไม่ควรอยู่ใน Git (ข) ถ้าเพื่อนรัน `train.py` ของเราแล้วได้ 0.880 เท่ากัน แปลว่าอะไร"]))
    CTX.update(kicker="", group="สรุป")
    add(art(E.divider("จบ Week 02", "ถัดไป Week 03<br>แก้ปัญหาที่ค้างบน branch แยก",
                      "<p>คำเตือน <code>ConvergenceWarning</code> ยังอยู่ และ accuracy 0.880 ยังไม่ได้บอกว่าโมเดลจับคำร้องเร่งด่วนได้กี่เรื่อง</p>"
                      "<p>เราจะแก้ทั้งสองเรื่องบน branch แยก โดยไม่ทำให้รุ่นที่ใช้ได้บน <code>main</code> เสียหาย</p>"
                      '<p>รายละเอียดทุกขั้นตอน: <a href="README.md" target="_blank">README.md</a></p>')))
    return E.SL


if __name__ == "__main__":
    for st in (sys.stdout, sys.stderr):
        if hasattr(st, "reconfigure"):
            st.reconfigure(encoding="utf-8", errors="replace")
    E.write(build(), out=OUT, title=TITLE)
    if "--linked" not in sys.argv:      # ค่าเริ่มต้น = ไฟล์เดียวจบ · ใส่ --linked เพื่ออ้างภาพจาก assets/ (ไฟล์เล็ก ใช้ตอนตรวจ)
        embed_assets(os.path.join(E.ROOT, OUT))

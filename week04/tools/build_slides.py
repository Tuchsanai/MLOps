#!/usr/bin/env python3
"""สร้าง Week04_Git_Slides.html ของบทนี้ (สไลด์ประกอบการสอน ไฟล์เดียว ฝังภาพเป็น Base64)

  python tools/build_slides.py            (รันจากโฟลเดอร์ week04)
  python tools/build_slides.py --linked   (อ้างภาพจาก assets/ ไฟล์เล็ก ใช้ตอนตรวจ)

ลำดับ: ปก → ทฤษฎี Git → ทฤษฎี MLOps → Git ช่วยงาน ML ตรงไหน → สถานการณ์ → LAB 1 → LAB 2 → LAB 3 → สรุปของสัปดาห์ → สรุป Git ทั้ง 3 สัปดาห์
ที่มาของเนื้อหา
- คำสั่ง ผลที่ต้องได้ โค้ด และตาราง: อ่านจาก README.md ตอนสร้าง (คำสั่งตรงตัวอักษร มีปุ่มคัดลอก)
- แผนภาพ SVG และ widget: tools/slides_diagrams.py (เขียนด้วยโค้ด ตัวเลขและรหัส commit คัดจาก README.md)
- ภาพเคลื่อนไหวของ LAB: assets/lab*.gif อ่านจากดิสก์ทุกครั้งที่สร้าง (บันทึกภาพใหม่แล้วรันสคริปต์นี้ซ้ำได้ทันที)
- เครื่องมือเรนเดอร์: tools/slides_engine.py (คัดลอกจากสกิล readme-slides ไม่แก้) · ธีมเดียวกับสไลด์ Week 02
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

S = E.slide
OUT, TITLE = "Week04_Git_Slides.html", "MLOps สัปดาห์ที่ 4 · ย้อนการเปลี่ยนแปลง และตั้งชื่อรุ่นของโมเดล"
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
pre.code.out{white-space:pre}pre.code.snip{white-space:pre;overflow:hidden}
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
E.JS += D.WJS.replace("__C__", json.dumps(dict(D.COMMITS), ensure_ascii=False))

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


def cmd(text, cls=""):
    return E.pre_html(text, "text", "cmd " + cls)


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


def lab(title, left, right, post="", lf=1.25, rf=1.0, maxfs=1.2, top=()):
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
    raw = ('<div class="inner"><div class="small">Machine Learning Operations (MLOps) · Week 04<br>Git สำหรับงาน ML สัปดาห์ที่ 3 จาก 3</div>'
           '<h1>ย้อนการเปลี่ยนแปลง<br>และตั้งชื่อรุ่นของโมเดล</h1>'
           '<div class="sub">แก้ความผิดพลาด 4 ระดับ ตั้งแต่ไฟล์ที่แก้พังแต่ยังไม่ได้ commit ไปจนถึงโมเดลรุ่นที่ผิดซึ่ง push ขึ้น GitHub ไปแล้ว และติดป้ายชื่อให้รุ่นที่ทีมตกลงใช้</div>'
           '<div class="by">ผศ. ดร.ทัศนัย พลอยสุวรรณ</div><div class="hint"></div></div>')
    return art({"raw": raw, "cls": "cover", "style": "", "title": "ย้อนการเปลี่ยนแปลง และตั้งชื่อรุ่นของโมเดล", "kicker": "", "tag": "", "lead": ""})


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


AF, F1, C4, MG, WIP, TREE, BAD, REV = D.AF, D.F1, D.C4, D.MG, D.WIP, D.TREE, D.BAD, D.REV
M, OM, HD, TG = D.M, D.OM, D.HD, D.TG
TERM = "ทำใน Terminal ของ JupyterLab"


def lab_paras(n):
    """ชื่อ LAB และย่อหน้าใต้หัวข้อ ## LAB n แยกเป็น สถานการณ์ · ผลที่ต้องได้ · ย่อหน้าอื่น"""
    s = next(x for x in SECS if x["level"] == 2 and x["text"].startswith("LAB %d" % n))
    ps = [" ".join(b["lines"]) for b in s["blocks"] if b["t"] == "p"]
    return (s["text"].split("·", 1)[1].strip(), [x for x in ps if x.startswith("**สถานการณ์")],
            next(x for x in ps if x.startswith("**ผลที่ต้องได้")), [x for x in ps if not x.startswith(("**สถานการณ์", "**ผลที่ต้องได้"))])


def pp(blocks, k):
    """ย่อหน้าลำดับที่ k ของขั้นนั้น (ไม่นับคำบรรยายตัวเอียงใต้ภาพเคลื่อนไหว และหัวข้อ ถ้าไม่ได้ผลตามนี้) · k ติดลบ = นับจากท้าย"""
    ps = [" ".join(b["lines"]) for b in blocks if b["t"] == "p" and not b["lines"][0].startswith(("*ภาพเคลื่อนไหว", "**ถ้าไม่ได้ผลตามนี้"))]
    return ps[k]


def scen(title, svg_, paras, flex=1.25):
    """หน้าสถานการณ์ของ LAB: แผนของ LAB ด้านซ้าย · ข้อความสถานการณ์จาก README ด้านขวา"""
    return S(title, '<div class="ex"><div class="svgbox" style="flex:%s 1 0">%s</div><div class="side fitbox">%s</div></div>'
             % (flex, svg_, "".join(p(x) for x in paras)), maxfs=1.35)


def side(items):
    return '<div class="side">%s</div>' % steps(items)


def snippet(path, keys):
    """บรรทัดของไฟล์ starter ที่มีคำใน keys (อ่านจากไฟล์จริงตอนสร้าง)"""
    with open(os.path.join(E.ROOT, path), encoding="utf-8") as f:
        rows = [l.rstrip("\n") for l in f if any(k in l for k in keys)]
    return '<pre class="code mini snip"><span class="t">%s</span></pre>' % "\n".join(E.hl_py(l) for l in rows)


def build():
    # ============================================================ เปิดเรื่อง
    CTX.update(kicker="", group="เริ่มต้น")
    add(cover_page())
    CTX["kicker"] = "ลำดับของบท"
    add(S("บทนี้เรียนทฤษฎีให้ครบก่อน แล้วจึงลงมือทำ 3 LAB ต่อเนื่องกัน", roadmap(), cls="mid", maxfs=1.25))

    # ============================================================ 1 · ทฤษฎี Git
    CTX.update(kicker="", group="1 · ทฤษฎี Git")
    add(art(E.divider("ส่วนที่ 1", "ทฤษฎี Git", "<p>restore · restore --staged · checkout · reset · revert · tag</p>"
                      "<p>จบส่วนนี้ ผู้เรียนเลือกคำสั่งย้อนให้ตรงกับว่างานไปถึงไหนแล้ว</p>")))

    CTX["kicker"] = "ทฤษฎี Git · 1.1 เลือกวิธีย้อนตามว่างานไปถึงไหนแล้ว"
    add(wide("งานเดินผ่าน 4 จุด ตั้งแต่ working directory ไปจนถึง GitHub", D.places(0),
             "Week 02 สอนว่างานเดินผ่าน 4 จุดนี้ การย้อนก็มี 4 ระดับ และแต่ละระดับใช้คำสั่งต่างกัน", pg="1/5"))
    add(wide("แก้ไฟล์แล้วแต่ยังไม่ได้ add ให้ใช้ git restore", D.places(1),
             "งานที่ผิดยังอยู่ใน working directory คำสั่ง `git restore <ไฟล์>` ไม่เกี่ยวกับประวัติ", pg="2/5"))
    add(wide("add ไปแล้วแต่ยังไม่ได้ commit ให้ใช้ git restore --staged", D.places(2),
             "งานที่ผิดอยู่ใน staging area คำสั่ง `git restore --staged <ไฟล์>` ไม่เกี่ยวกับประวัติเช่นกัน", pg="3/5"))
    add(wide("commit แล้วแต่ยังไม่ได้ push ให้ใช้ git reset", D.places(3),
             "งานที่ผิดอยู่ใน repository ของเครื่องเรา `git reset` ถอด commit ออกจากประวัติ", pg="4/5"))
    add(wide("push ไปแล้ว ให้ใช้ git revert", D.places(4),
             "งานที่ผิดอยู่บน GitHub แล้ว `git revert` คงประวัติเดิมไว้ครบ และเพิ่ม commit ใหม่", pg="5/5"))
    add(dia("commit ที่ push ไปแล้วเป็นของทีม", D.team_dia("pushed"), [
        "เมื่อ `push` แล้ว commit อยู่บน GitHub ซึ่งทีมใช้ร่วมกัน",
        "เพื่อนในทีมดึง commit นั้นไปไว้ในเครื่องของตัวเองได้",
        "หลักที่ต้องจำ: **commit ที่ push ไปแล้วเป็นของทีม**"], pg="1/2"))
    add(dia("ถ้าถอด commit ที่ push แล้วด้วย reset ประวัติของเราจะไม่ตรงกับของเพื่อน", D.team_dia("reset"), [
        "ห้ามถอด commit ที่ `push` ไปแล้วออกด้วย `reset`",
        "เพื่อนที่ดึงไปแล้วจะมีประวัติไม่ตรงกับเรา",
        "ให้ใช้ `revert` แทน"], pg="2/2"))
    add(widget("ทดลอง: เลือกว่างานที่ผิดอยู่ที่ไหน แล้วดูคำสั่งที่ใช้", D.w_undo()))

    CTX["kicker"] = "ทฤษฎี Git · 1.2 git restore: คืนไฟล์เป็นรุ่นของ commit ล่าสุด"
    HEADC = [(MG, "commit ล่าสุด")]
    add(dia("ถ้ายังไม่ได้ git add รุ่นใน staging area คือรุ่นของ commit ล่าสุด",
            D.areas(wd=[("train.py", "modified", "แก้แล้วโค้ดพัง")], st=[("train.py", "idle", "รุ่นของ commit ล่าสุด")], repo=HEADC), [
                "เราแก้ `train.py` จนโค้ดพัง และยังไม่ได้ `git add`",
                "staging area ยังเก็บรุ่นที่ Git จำไว้",
                "เมื่อยังไม่ได้ `git add` รุ่นนั้นคือรุ่นของ commit ล่าสุด"], pg="1/3"))
    add(dia("git restore เขียนทับไฟล์ใน working directory ด้วยรุ่นที่อยู่ใน staging area",
            D.areas(wd=[("train.py", "idle", "กลับเป็นรุ่นของ commit ล่าสุด")], st=[("train.py", "idle", "รุ่นของ commit ล่าสุด")], repo=HEADC, back="git restore train.py"), [
                "พิมพ์ `git restore train.py`",
                "Git เขียนทับไฟล์ใน working directory ด้วยรุ่นที่อยู่ใน staging area",
                "การแก้ที่ทิ้งไปกู้คืนไม่ได้ จึงควรดู `git diff` ก่อนเสมอ"], pg="2/3"))
    add(dia("ถ้า git add ไปแล้ว git restore จะคืนรุ่นที่พังกลับมาเหมือนเดิม",
            D.areas(wd=[("train.py", "idle", "รุ่นที่พัง")], st=[("train.py", "staged", "รุ่นที่พัง เพราะ add ไปแล้ว")], repo=HEADC, back="git restore train.py", same=True), [
                "ถ้า `git add` ไปแล้ว รุ่นใน staging area คือรุ่นที่พัง",
                "`git restore` นำรุ่นนั้นมาเขียนทับ ไฟล์จึงเหมือนเดิม",
                "ต้องถอนไฟล์ด้วย `git restore --staged` ก่อน"], pg="3/3"))

    CTX["kicker"] = "ทฤษฎี Git · 1.3 git restore --staged: ถอนไฟล์ออกจาก staging area"
    add(dia("git add . เลือกทุกไฟล์ ไฟล์ที่ไม่ได้ตั้งใจจึงเข้า staging area ได้",
            D.areas(wd=[("complaints_sample.csv", "idle")], st=[("complaints_sample.csv", "new", "ไฟล์ที่ add ผิด")], repo=HEADC), [
                "`git add .` เลือกทุกไฟล์ในโฟลเดอร์",
                "ไฟล์ตัวอย่างข้อมูล `complaints_sample.csv` จึงติดเข้า staging area",
                "ถ้า commit ตอนนี้ ข้อมูลลูกค้าจะเข้าไปอยู่ในประวัติ"], pg="1/2"))
    add(dia("git restore --staged ยกเลิกเฉพาะ git add ส่วนตัวไฟล์ยังอยู่",
            D.areas(wd=[("complaints_sample.csv", "untracked", "ไฟล์ยังอยู่")], st=[], repo=HEADC, back="git restore --staged <ไฟล์>"), [
                "พิมพ์ `git restore --staged <ไฟล์>`",
                "ไฟล์ออกจาก staging area",
                "ตัวไฟล์ใน working directory ไม่ถูกแตะ"], pg="2/2"))

    CTX["kicker"] = "ทฤษฎี Git · 1.4 git checkout <commit>: ย้อนไปดูรุ่นเก่า"
    add(dia("ปกติ HEAD ชี้ที่ branch และไฟล์ในโฟลเดอร์เป็นรุ่นของ commit ล่าสุดของ branch นั้น", D.checkout_dia("main"), [
        "**HEAD** คือจุดที่เราอยู่ ปกติ HEAD ชี้ที่ branch",
        "ตอนนี้ HEAD ชี้ที่ `main` ซึ่งอยู่ที่ commit `2a40b16`",
        "ไฟล์ในโฟลเดอร์จึงเป็นรุ่นของ `2a40b16`"], pg="1/3"))
    add(dia("git checkout ตามด้วยรหัส commit ทำให้ HEAD ชี้ที่ commit นั้นโดยตรง", D.checkout_dia("detached"), [
        "พิมพ์ `git checkout f1f4b8a`",
        "HEAD ชี้ที่ commit นั้นโดยตรง สถานะนี้เรียกว่า **detached HEAD**",
        "ไฟล์ทั้งโฟลเดอร์กลับเป็นรุ่นของ commit นั้น",
        "ไม่มีอะไรถูกลบ และออกได้ด้วย `git switch main`"], pg="2/3"))
    add(dia("checkout ย้ายเฉพาะ HEAD แต่ reset ย้ายป้าย main จริง", D.checkout_vs(), [
        "`git checkout <commit>` ใช้สำหรับเข้าไปดู เช่น รันโค้ดรุ่นเก่าเพื่อยืนยันผล",
        "คำสั่งนี้จึงไม่ใช่การย้อน 4 ระดับในหัวข้อ 1.1",
        "`git reset` ย้ายป้าย `main` จริง commit ที่ถูกข้ามจึงไม่อยู่ในประวัติของ branch อีก"], pg="3/3"))
    add(widget("ทดลอง: checkout ไปที่ commit เก่า แล้วดูว่า HEAD กับ main อยู่ที่ใด", D.w_head()))

    CTX["kicker"] = "ทฤษฎี Git · 1.5 git reset: ถอยป้ายของ branch กลับไป"
    add(dia("ก่อน reset ป้าย main อยู่ที่ commit ที่เพิ่งสร้างและยังไม่ได้ push", D.reset_dia("before"), [
        "commit `640d4e0` เพิ่งสร้างในเครื่อง และยังไม่ได้ `push`",
        "commit นี้เก็บการแก้ `train.py` ส่วน `result.txt` แก้แล้วแต่ยังไม่ได้ commit",
        "`git reset HEAD~1` ย้ายป้ายของ branch ถอยไป 1 commit",
        "ตัวเลือกกำหนดว่างานใน commit นั้นจะไปอยู่ที่ไหน"], pg="1/3"))
    add(dia("reset --soft ถอย 1 commit โดยงานยังอยู่ใน staging area", D.reset_dia("soft"), [
        "**ประวัติ** ถอย 1 commit: `640d4e0` ไม่อยู่ในประวัติของ branch อีก",
        "**Staging area** งานยังอยู่ พร้อม commit ใหม่",
        "**Working directory** ไม่เปลี่ยน",
        "ใช้เมื่อ commit เร็วไป ลืมไฟล์ หรือข้อความไม่ดี"], pg="2/3"))
    add(dia("reset --hard ถอย 1 commit และเขียนทับไฟล์เป็นรุ่นก่อน", D.reset_dia("hard"), [
        "**ประวัติ** ถอย 1 commit เหมือน `--soft`",
        "**Staging area** ถูกล้าง",
        "**Working directory** ถูกเขียนทับเป็นรุ่นก่อน",
        "ใช้เมื่อต้องการทิ้งการทดลองทั้งหมด"], pg="3/3"))
    add(E.tbl("ตัวเลือกของ git reset กำหนดว่างานใน commit ที่ถอยจะไปอยู่ที่ไหน", table("1.5", "คำสั่ง"), tag=""))
    L2 = lab_steps(2)
    add(dia("commit ที่ถูกถอดยังค้างอยู่ในเครื่องอีกระยะหนึ่ง และ git reflog ใช้หารหัสได้", D.reflog_dia(cb(L2[7], "text").split("\n")), [
        "`git reflog` แสดงรายการตำแหน่งที่ HEAD เคยอยู่",
        "commit `90d304a` ที่เพิ่งถอดออกยังอยู่ในรายการ",
        "กู้ได้เฉพาะงานที่เคย commit แล้ว",
        "การแก้ไขที่ยังไม่ได้ commit ซึ่งถูก `--hard` ลบ กู้คืนไม่ได้"], tag="ผลจริงจาก LAB 2"))
    add(widget("ทดลอง: ถอย commit ด้วย --soft และ --hard ตามลำดับของ LAB 2", D.w_reset()))

    CTX["kicker"] = "ทฤษฎี Git · 1.6 git revert: ย้อนด้วยการเพิ่ม commit ใหม่"
    add(dia("ก่อน revert commit ที่ผิดอยู่บน main และ push ไปแล้ว", D.revert_dia("before"), [
        "commit `c64a626` เพิ่ม `refund_approved` เข้า `FEATURES`",
        "ป้าย `origin/main` อยู่ที่ commit นี้ แปลว่า GitHub มี commit นี้แล้ว",
        "จึงใช้ `reset` ไม่ได้ ตามหลักในหัวข้อ 1.1"], pg="1/3"))
    add(dia("git revert สร้าง commit ใหม่ที่ทำตรงข้ามกับ commit ที่ผิด", D.revert_dia("after"), [
        "`git revert <commit>` สร้าง commit ใหม่ คือ `ee9586f`",
        "commit ใหม่เปลี่ยนไฟล์กลับในทางตรงข้ามกับ `c64a626`",
        "commit ที่ผิดยังอยู่ในประวัติ",
        "ทุกคนในทีมจึงเห็นว่าเคยเกิดอะไรขึ้น และถูกแก้เมื่อไร"], pg="2/3"))
    add(dia("revert เพิ่ม commit ใหม่ ส่วน reset ถอด commit ออกจากประวัติ", D.revert_vs(), [
        "`revert` คงประวัติเดิมไว้ครบ และเพิ่ม commit ที่ย้อน",
        "`reset` ถอด commit ออกจากประวัติของ branch",
        "commit ที่ `push` ไปแล้วจึงย้อนด้วย `revert` เท่านั้น"], pg="3/3"))
    add(widget("ทดลอง: เพื่อนดึง commit ที่ผิดไปแล้ว ลองย้อนด้วย revert เทียบกับ reset", D.w_team()))

    CTX["kicker"] = "ทฤษฎี Git · 1.7 git tag: ป้ายชื่อที่ไม่เลื่อน"
    add(dia("tag คือป้ายที่ติดอยู่กับ commit เดิมตลอดไป ใช้ตั้งชื่อรุ่นที่ทีมตกลงใช้", D.tag_dia("now"), [
        "**tag** คือป้ายที่ติดอยู่กับ commit เดิมตลอดไป",
        "ใช้ตั้งชื่อรุ่นที่ทีมตกลงใช้ เช่น `v1.0`",
        "ตอนนี้ป้าย `main` และป้าย `v1.0` อยู่ที่ commit เดียวกัน"], pg="1/2"))
    add(dia("เมื่อมี commit ใหม่ ป้าย main เลื่อนไป แต่ป้าย v1.0 อยู่ที่เดิม", D.tag_dia("later"), [
        "branch คือป้ายที่เลื่อนตาม commit ใหม่",
        "tag ไม่เลื่อนเมื่อมี commit ใหม่",
        "เมื่อทีมพูดถึงรุ่น `v1.0` ทุกคนจึงหมายถึง commit เดียวกัน"], pg="2/2"))
    add(dia("git tag -a สร้าง tag ในเครื่องของเรา และ git push ปกติไม่ส่ง tag", D.tag_push(1), [
        "`git tag -a v1.0 -m \"ข้อความ\"` สร้าง tag พร้อมข้อความ ผู้สร้าง และเวลา",
        "`git tag` แสดงรายชื่อ tag",
        "`git push` ปกติไม่ส่ง tag GitHub จึงยังไม่มี `v1.0`"], pg="1/2"))
    add(dia("git push origin v1.0 ส่ง tag ขึ้น GitHub", D.tag_push(2), [
        "พิมพ์ `git push origin v1.0`",
        "GitHub ได้ป้าย `v1.0` ที่ commit เดียวกับในเครื่องเรา",
        "ทีมจึงอ้างถึงรุ่นนี้ได้ตรงกัน"], pg="2/2"))

    # ============================================================ 2 · ทฤษฎี MLOps
    CTX.update(kicker="", group="2 · ทฤษฎี MLOps")
    add(art(E.divider("ส่วนที่ 2", "ทฤษฎี MLOps<br>เมื่อโมเดลรุ่นใหม่แย่กว่าเดิม",
                      "<p>rollback · overfitting · คำตอบหลุดเข้า feature · รุ่นของโมเดล</p>"
                      "<p>จบส่วนนี้ ผู้เรียนอธิบาย overfitting, คำตอบที่หลุดเข้า feature และ rollback ได้</p>")))
    CTX["kicker"] = "ทฤษฎี MLOps · 2.1 rollback เป็นเรื่องปกติของระบบ ML"
    add(dia("โมเดลรุ่นใหม่แย่กว่ารุ่นเดิมได้ และบ่อยครั้งเรารู้หลังจากปล่อยไปแล้ว", D.rollback(1), [
        "โมเดลรุ่นใหม่แย่กว่ารุ่นเดิมได้ด้วยหลายสาเหตุ",
        "บ่อยครั้งเรารู้หลังจากปล่อยรุ่นใหม่ไปแล้ว",
        "ทีมที่ทำ MLOps จึงต้องเตรียมทางกลับไว้เสมอ"], pg="1/2"))
    add(dia("Rollback คือการกลับไปใช้รุ่นก่อน ทีมต้องทำได้ 2 อย่างเสมอ", D.rollback(2), [
        "การกลับไปใช้รุ่นก่อนเรียกว่า **rollback**",
        "ทีมต้องบอกได้ว่ารุ่นใดคือรุ่นที่ดีล่าสุด",
        "ทีมต้องกลับไปรุ่นนั้นได้เร็ว"], pg="2/2"))
    CTX["kicker"] = "ทฤษฎี MLOps · 2.2 overfitting: จำข้อมูลเทรนได้ แต่ใช้กับข้อมูลใหม่ไม่ได้"
    RUN = "ผลรันจริงของบทนี้"
    add(dia("โมเดลบน main ได้ accuracy บนชุดเทรนและชุดทดสอบใกล้กัน", D.overfit(1), [
        "วิธีตรวจ overfitting คือเทียบผลบนชุดเทรนกับชุดทดสอบ",
        "LogisticRegression บน `main` ได้ 0.857 บนชุดเทรน",
        "และได้ 0.854 บนชุดทดสอบ ซึ่งเป็นข้อมูลที่โมเดลไม่เคยเห็น"], pg="1/3", tag=RUN))
    add(dia("DecisionTree ตอบชุดเทรนถูกทุกข้อ แต่ได้เพียง 0.802 บนชุดทดสอบ", D.overfit(2), [
        "**Overfitting** คือการที่โมเดลจำชุดเทรนได้ละเอียดเกินไป จนทำนายข้อมูลที่ไม่เคยเห็นได้แย่ลง",
        "DecisionTree ไม่จำกัดความลึกได้ 1.000 บนชุดเทรน แต่ได้ 0.802 บนชุดทดสอบ",
        "ช่องว่างระหว่าง 1.000 กับ 0.802 คือสัญญาณของ overfitting"], pg="2/3", tag=RUN))
    add(dia("บนชุดทดสอบ DecisionTree แย่กว่ารุ่นบน main ทั้งสองตัววัด", D.overfit_recall(), [
        "accuracy ลดจาก 0.854 เหลือ 0.802",
        "recall ลดจาก 0.843 เหลือ 0.578",
        "โมเดลนี้ overfit และแย่กว่ารุ่นบน `main`"], pg="3/3", tag=RUN))
    CTX["kicker"] = "ทฤษฎี MLOps · 2.3 คำตอบหลุดเข้า feature"
    add(dia("ในข้อมูลย้อนหลัง refund_approved ถูกกรอกหลังจากรู้คำตอบแล้ว", D.leak(1), [
        "คอลัมน์ `refund_approved` บอกว่าคำร้องนี้ได้รับอนุมัติคืนเงินหรือไม่",
        "เจ้าหน้าที่กรอกค่านี้หลังจากจัดความเร่งด่วนและดำเนินการแล้ว",
        "ข้อมูลย้อนหลังจึงมีค่า `refund_approved` ครบทุกแถว"], pg="1/3"))
    add(dia("ตอนใช้งานจริง คำร้องใหม่ยังไม่มีค่า refund_approved", D.leak(2), [
        "ตอนใช้งานจริง โมเดลต้องทำนายตั้งแต่คำร้องเข้ามา",
        "ตอนนั้นยังไม่มีค่า `refund_approved`",
        "นี่คือ data leakage อีกแบบหนึ่ง: **feature ที่รู้ค่าได้หลังจากรู้คำตอบแล้ว**"], pg="2/3"))
    add(dia("เพิ่มคอลัมน์เดียว recall ขึ้นจาก 0.843 เป็น 0.951 ซึ่งเป็นสัญญาณเตือน", D.leak_bars(), [
        "accuracy ขึ้นจาก 0.854 เป็น 0.962 และ recall ขึ้นจาก 0.843 เป็น 0.951",
        "ผลดีขึ้นมากจากการเพิ่มคอลัมน์เดียว เป็นสัญญาณเตือนแบบเดียวกับ Week 03",
        "โมเดลรุ่นนี้ใช้งานจริงไม่ได้ เพราะตอนที่คำร้องเข้ามายังไม่มีค่าของคอลัมน์นี้"], pg="3/3", tag=RUN))
    add(widget("ทดลอง: ตอนที่โมเดลต้องทำนาย เรารู้ค่าของคอลัมน์นี้แล้วหรือยัง", D.w_feat(),
               "คำถามนี้ต้องถามกับทุก feature ก่อนนำไปใช้เทรนโมเดล"))
    CTX["kicker"] = "ทฤษฎี MLOps · 2.4 รุ่นของโมเดล: tag บอกรุ่นของโค้ด"
    add(dia("tag v1.0 บอกว่าโค้ดและค่าที่ตั้งของ commit นี้คือรุ่นที่ทีมตกลงใช้", D.tag_scope(1), [
        "tag `v1.0` ชี้ที่ commit เดียว",
        "โค้ดและค่าที่ตั้งของ commit นี้คือรุ่นที่ทีมตกลงใช้",
        "ใครก็กลับมาที่จุดนี้และเทรนซ้ำได้"], pg="1/2"))
    add(dia("tag ยังไม่ได้เก็บไฟล์โมเดลและข้อมูล เพราะทั้งสองไม่อยู่ใน Git", D.tag_scope(2), [
        "`model.pkl` และ `complaints.csv` ไม่อยู่ใน Git",
        "การเก็บรุ่นของโมเดลเป็นหน้าที่ของ **Model Registry ใน MLflow**",
        "การเก็บรุ่นของข้อมูลเป็นหน้าที่ของ **DVC**",
        "ทั้งสองเป็นหัวข้อถัดไปของวิชา"], pg="2/2"))

    # ============================================================ 3 · Git ช่วยงาน ML ตรงไหน
    CTX.update(kicker="", group="3 · Git ช่วยงาน ML ตรงไหน")
    add(art(E.divider("ส่วนที่ 3", "Git ช่วยงาน ML ตรงไหน",
                      "<p>จับคู่สถานการณ์ในงาน ML กับคำสั่ง Git ทีละข้อ รวม 6 ข้อ</p><p>ปิดท้ายด้วยสิ่งที่ Git ไม่ได้ช่วย</p>")))
    CTX["kicker"] = "Git ช่วยงาน ML ตรงไหน · สถานการณ์ในงาน ML กับคำตอบของ Git"
    rows = table("3. Git", "สถานการณ์")["rows"]
    for k, row in enumerate(rows):
        add(wide("%s: %s" % (E.plain(row[0]), E.plain(row[1])), D.match(k + 1, rows), pg="%d/%d" % (k + 1, len(rows))))
    add(dia("การย้อนโค้ดไม่ได้ย้อนโมเดลที่กำลังให้บริการอยู่", D.no_help(), [
        "การย้อนโค้ดไม่ได้ย้อนโมเดลที่กำลังให้บริการอยู่",
        "ในวิชานี้เรายังไม่ได้นำโมเดลขึ้นให้บริการ",
        "เมื่อถึงหัวข้อ deploy การ rollback จะรวมถึงการเปลี่ยนรุ่นของโมเดลที่ระบบใช้งานด้วย"]))

    # ============================================================ 4 · สถานการณ์
    CTX.update(kicker="", group="4 · สถานการณ์ของสัปดาห์นี้")
    add(art(E.divider("ส่วนที่ 4", "สถานการณ์ของสัปดาห์นี้<br>รุ่นที่ปล่อยไปแล้วผิด",
                      "<p>เรื่องต่อจาก Week 03: โมเดลบน <code>main</code> ได้ recall 0.843 และทีมยังอยากได้ผลที่ดีกว่านี้</p>"
                      "<p>ผู้เรียนรับบทนักศึกษาฝึกงานในทีม ML เช่นเดิม</p>")))
    CTX["kicker"] = "สถานการณ์ของสัปดาห์นี้ · รุ่นที่ปล่อยไปแล้วผิด"
    add(dia("สัปดาห์นี้คุณลอง 3 อย่างเพื่อให้ได้ผลดีกว่า recall 0.843", D.story1(), [
        "เพิ่ม feature ใหม่ แต่โค้ดพังตั้งแต่ยังไม่ได้ commit",
        "เปลี่ยนเป็น DecisionTree และ commit ไว้ในเครื่อง",
        "เพิ่มคอลัมน์ `refund_approved` ซึ่งดูดีจนคุณ push ขึ้น `main` ไปแล้ว"]))
    add(dia("สองวันต่อมา พี่เลี้ยงพบว่ารุ่นบน main ใช้งานจริงไม่ได้ และเพื่อนดึงไปแล้ว", D.team_dia("pushed", "รุ่นบน main ตอนนี้ใช้งานจริงไม่ได้"), [
        "พี่เลี้ยงพบว่า `refund_approved` ถูกกรอกหลังจากคำร้องถูกจัดว่าเร่งด่วนแล้ว",
        "รุ่นที่อยู่บน `main` ตอนนี้จึงใช้งานจริงไม่ได้",
        "เพื่อนในทีมดึงรุ่นนี้ไปแล้ว"]))
    add(dia("หัวหน้าทีมบริการลูกค้าขอให้ยืนยันว่ารุ่นแรกได้ 0.880 จริงหรือไม่", D.checkout_dia(ask=True), [
        "รุ่นแรกที่รายงานไว้คือรุ่นท้าย Week 02 ได้ accuracy 0.880",
        "โค้ดของรุ่นนั้นอยู่ที่ commit `f1f4b8a`",
        "ต้องย้อนไปรันโค้ดรุ่นนั้นอีกครั้งเพื่อยืนยัน"]))
    add(wide("LAB ทั้งสามจัดการความผิดพลาดตามว่างานไปถึงไหนแล้ว", D.labmap(),
             "LAB 1 จัดการความผิดพลาดที่ยังไม่ได้ commit และยืนยันผลรุ่นเก่า LAB 2 จัดการ commit ที่ยังอยู่ในเครื่อง LAB 3 จัดการรุ่นที่ push ไปแล้ว"))

    # ============================================================ LAB 1
    L = lab_steps(1)
    title, sc, res, other = lab_paras(1)
    CTX.update(kicker="", group="LAB 1 · restore, restore --staged และ checkout")
    add(art(E.divider("LAB 1", title, small="LAB 1 จาก 3", sub_html=p(res) + "<p>ทำต่อจาก repository <code>complaint-urgency</code> ของ Week 03 ใน Terminal ของ JupyterLab</p>")))
    CTX["kicker"] = "LAB 1 · สถานการณ์"
    add(scen("LAB 1 มี 3 สถานการณ์ และแต่ละสถานการณ์ใช้คำสั่งต่างกัน", D.lab_plan([
        ("ก", "แก้ไฟล์แล้ว ยังไม่ได้ add", "git restore", "ขั้นที่ 2–4"), ("ข", "add ไปแล้ว ยังไม่ได้ commit", "git restore --staged", "ขั้นที่ 5–6"),
        ("ค", "ย้อนไปดูรุ่นเก่า", "git checkout <commit>", "ขั้นที่ 7–8")]), sc))
    CTX["kicker"] = "LAB 1 · ข้อควรระวังตลอดสัปดาห์นี้"
    add(dia("ปิดแท็บ train.py ใน JupyterLab ก่อนใช้คำสั่งที่เขียนทับไฟล์", D.tab_warn(), [
        "ปิดแท็บ `train.py` ก่อนใช้คำสั่งทั้ง 5 ตัวนี้ แล้วเปิดใหม่เมื่อจะแก้",
        "เตรียม token ไว้ เพราะ `git push` ใน LAB 3 จะถาม token ใหม่ถ้า container เคยหยุดทำงาน",
        "ถ้าสร้าง container ใหม่จนโฟลเดอร์นี้หาย ให้ `git clone` repository ของตัวเองลงมาอีกครั้งตาม Week 02 LAB 1 ขั้นที่ 10 แล้วสร้างข้อมูลด้วย `python make_data.py`"]))

    def k1(n):
        CTX["kicker"] = "LAB 1 · ขั้นที่ %d จาก 8 · %s" % (n, TERM)

    GIFCAP = "ภาพเคลื่อนไหวจาก Terminal จริงของ JupyterLab ครอบคลุมขั้นที่ %s"
    k1(1)
    add(lab("จุดเริ่มต้นต้องเป็น working tree clean และได้ผล 0.854 กับ 0.843", [
        cmd(cb(L[1], "bash")), out(cb(L[1], "text", 0), hl=["working tree clean"]), out(cb(L[1], "text", 1))],
        svgbox(D.mini([(C4, ""), (MG, "")], {1: [M, OM, HD]}, tagrows=3))
        + cap("เริ่มที่โฟลเดอร์ `/workspace/complaint-urgency` บน branch `main` ซึ่งอยู่ที่ commit เดียวกับ GitHub")))
    k1(2)
    add(lab("สถานการณ์ ก: เพิ่ม days_since_order ท้ายรายการ FEATURES โดยยังไม่ได้ตรวจข้อมูล", [
        p(pp(L[2], 0)), p(pp(L[2], 1)), py(cb(L[2], "python"))],
        svgbox(D.areas(wd=[("train.py", "modified")], repo=[(MG, "")], small=True))
        + cap("แก้ไฟล์แล้วแต่ยังไม่ได้ `git add` งานที่ผิดจึงอยู่ใน working directory"), lf=1.2, rf=1))
    add(lab("รัน train.py แล้วขึ้น KeyError เพราะข้อมูลไม่มีคอลัมน์นี้", [
        cmd(cb(L[2], "bash")), lb(pp(L[2], 2)), out(cb(L[2], "text")), p(pp(L[2], 3))],
        gif(A + "lab1-a-restore.gif", GIFCAP % "2 ถึง 4"), lf=0.85, rf=1.2))
    k1(3)
    add(lab("ก่อนทิ้งการแก้ไข ให้ดูด้วย git status และ git diff ว่าแก้อะไรไป", [
        cmd(cb(L[3], "bash")), out(cb(L[3], "text", 0), hl=["git restore <file>"]), out(cb(L[3], "text", 1), diff=True)],
        side(["`git status` แสดงว่า `train.py` เป็น `modified`",
              "`git diff` แสดงบรรทัดที่เพิ่ม `\"days_since_order\"`",
              "`git status` บอกคำสั่งที่ใช้ทิ้งการแก้ไขไว้ในวงเล็บแล้ว: `git restore <file>`"]), lf=1.5, rf=1))
    k1(4)
    add(lab("git restore คืน train.py เป็นรุ่นของ commit ล่าสุด และโค้ดรันผ่านอีกครั้ง", [
        p(pp(L[4], 0)), cmd(cb(L[4], "bash")), out(cb(L[4], "text", 0)), out(cb(L[4], "text", 1)), p(pp(L[4], 1))],
        svgbox(D.areas(wd=[("train.py", "idle")], st=[("train.py", "idle")], repo=[(MG, "")], back="git restore train.py", small=True))))
    k1(5)
    add(lab("สถานการณ์ ข: git add . ทำให้ไฟล์ตัวอย่างข้อมูลติดเข้า staging area", [
        p(pp(L[5], 0)), cmd(cb(L[5], "bash")), out(cb(L[5], "text"), hl=["new file"]), p(pp(L[5], 1))],
        gif(A + "lab1-b-unstage.gif", GIFCAP % "5 และ 6"), lf=0.95, rf=1.15))
    k1(6)
    add(lab("git restore --staged ถอนไฟล์ออกจาก staging area โดยไฟล์ยังอยู่ในโฟลเดอร์", [
        cmd(cb(L[6], "bash")), out(cb(L[6], "text"), hl=["complaints_sample.csv"]), p(pp(L[6], 0))],
        svgbox(D.areas(wd=[("complaints_sample.csv", "untracked")], st=[], back="git restore --staged", small=True, two=True))))
    k1(7)
    add(lab("สถานการณ์ ค: หา commit ของรุ่นท้าย Week 02 จากประวัติ", [
        p(pp(L[7], 0)), cmd(cb(L[7], "bash", 0)), lb(pp(L[7], 1)), out(cb(L[7], "text", 0)), p(pp(L[7], 2))],
        gif(A + "lab1-c-old-commit.gif", GIFCAP % "7 และ 8"), lf=0.95, rf=1.15))
    add(lab("git checkout f1f4b8a พาเราไปที่ commit เก่า ในสถานะ detached HEAD", [
        cmd(cb(L[7], "bash", 1)), out(cb(L[7], "text", 1), hl=["detached HEAD", "HEAD is now at"]), p(pp(L[7], 3))],
        svgbox(D.mini([(AF, ""), (F1, "new"), (MG, "")], {1: [HD], 2: [M]}, dots=(1, 2), subs={1: ["รุ่นท้าย Week 02"]}))
        + cap("HEAD ชี้ที่ `f1f4b8a` โดยตรง ส่วนป้าย `main` อยู่ที่เดิม"), lf=1.35, rf=1))
    k1(8)
    add(lab("โค้ดรุ่นเก่าได้ 0.880 จริง แล้วกลับมาที่ main ด้วย git switch main", [
        cmd(cb(L[8], "bash")), lb(pp(L[8], 0)), out(cb(L[8], "text", 0)), out(cb(L[8], "text", 1)), out(cb(L[8], "text", 2))],
        svgbox(D.mini([(AF, ""), (F1, ""), (MG, "new")], {2: [M, HD]}, dots=(1, 2))) + p(pp(L[8], 1)), lf=1.2, rf=1))
    CTX["kicker"] = "LAB 1 · ถ้าไม่ได้ผลตามนี้"
    add(E.tbl("อาการที่พบบ่อยของ LAB 1 มี 4 แบบ", tb(L[8], "อาการ"), tag=""))

    # ============================================================ LAB 2
    L = lab_steps(2)
    title, sc, res, other = lab_paras(2)
    CTX.update(kicker="", group="LAB 2 · reset --soft, reset --hard และ reflog")
    add(art(E.divider("LAB 2", title, small="LAB 2 จาก 3", sub_html=p(res) + "<p>ทำต่อใน Terminal ของ JupyterLab ที่โฟลเดอร์ <code>/workspace/complaint-urgency</code></p>")))
    CTX["kicker"] = "LAB 2 · สถานการณ์"
    add(scen("LAB 2: commit ที่ยังไม่ได้ push ถอยได้ด้วย reset ทั้งแบบเก็บงานและแบบทิ้งงาน", D.lab_plan([
        ("1", "commit เร็วไป และลืมไฟล์", "git reset --soft HEAD~1", "ขั้นที่ 2–4"), ("2", "ทิ้งการทดลองทั้งหมด", "git reset --hard HEAD~1", "ขั้นที่ 5–6"),
        ("3", "หารหัส commit ที่ถอดออก", "git reflog", "ขั้นที่ 7")]), sc))

    def k2(n):
        CTX["kicker"] = "LAB 2 · ขั้นที่ %d จาก 7 · %s" % (n, TERM)

    k2(1)
    add(lab("ลอง DecisionTree: ได้ 1.000 บนชุดเทรน แต่ได้ 0.802 บนชุดทดสอบ", top=[cmd(cb(L[1], "bash"), "sm")], left=[
        p(pp(L[1], 0)), out(cb(L[1], "text"), hl=["train accuracy"])],
        right=lb("บรรทัดที่ต่างจากรุ่นบน `main`") + snippet("starter/train_v9_tree_overfit.py", ["DecisionTreeClassifier(", "train_accuracy = ", "train accuracy"])
        + cap("ไฟล์นี้เปลี่ยนโมเดล และพิมพ์ accuracy บนชุดเทรนเพิ่มอีกหนึ่งบรรทัด"), lf=1, rf=1.1))
    k2(2)
    add(lab("commit แบบรีบ: ข้อความ wip ไม่บอกอะไร และลืม result.txt", [
        cmd(cb(L[2], "bash")), out(cb(L[2], "text", 0)), out(cb(L[2], "text", 1), hl=["result.txt"]), out(cb(L[2], "text", 2), cls="sm"), p(pp(L[2], 0))],
        gif(A + "lab2-a-soft.gif", GIFCAP % "2 และ 3"), lf=1.15, rf=1))
    k2(3)
    add(lab("reset --soft ถอย commit โดยการแก้ train.py ยังอยู่ใน staging area", [
        cmd(cb(L[3], "bash")), out(cb(L[3], "text"), hl=["Changes to be committed", "modified:   train.py"]), p(pp(L[3], 0))],
        svgbox(D.mini([(C4, ""), (MG, "new"), (WIP, "lost")], {1: [M, OM, HD]}, tagrows=3, subs={2: [("หายจากประวัติ", D.RED)]}))
        + cap("ป้าย `main` ถอยกลับมาที่ `2a40b16` ส่วน commit `wip` ไม่อยู่ในประวัติของ branch อีก"), lf=1.2, rf=1))
    k2(4)
    add(lab("commit ใหม่ให้ครบ: มีทั้ง train.py และ result.txt พร้อมข้อความที่บอกว่าทำอะไร", top=[cmd(cb(L[4], "bash"))], left=[
        lb("ผลที่ต้องได้"), out(cb(L[4], "text"), hl=["2 files changed"])],
        right=gif(A + "lab2-b-hard.gif", GIFCAP % "4 และ 5"), lf=0.95, rf=1.15))
    k2(5)
    add(lab("ทีมตัดสินใจไม่ใช้ DecisionTree จึงทิ้งการทดลองด้วย reset --hard", [
        p(pp(L[5], 0)), p(pp(L[5], 1)), cmd(cb(L[5], "bash")), out(cb(L[5], "text", 0)), out(cb(L[5], "text", 1), cls="sm"), p(pp(L[5], 2))],
        svgbox(D.mini([(C4, ""), (MG, "new"), (TREE, "lost")], {1: [M, OM, HD]}, tagrows=3, subs={2: [("ถอดออกจากประวัติ", D.RED)]})), lf=1.75, rf=1))
    k2(6)
    add(lab("หลัง reset --hard ไฟล์และผลกลับเป็นรุ่นเดิม: 0.854 กับ 0.843", [
        cmd(cb(L[6], "bash")), out(cb(L[6], "text", 0), hl=["working tree clean"]), out(cb(L[6], "text", 1))],
        svgbox(D.areas(wd=[("result.txt", "idle"), ("train.py", "idle")], repo=[(MG, "")], small=True))
        + cap("staging area ว่าง และไฟล์ทั้งสองเป็นรุ่นของ `2a40b16`")))
    k2(7)
    add(lab("ตาข่ายนิรภัย: git reflog บันทึกทุกตำแหน่งที่ HEAD เคยอยู่ในเครื่องนี้", top=[cmd(cb(L[7], "bash")), out(cb(L[7], "text"), hl=["90d304a"])],
            left=[p(pp(L[7], 0))],
            right=svgbox(D.mini([(C4, ""), (MG, ""), (TREE, "lost")], {1: [M, HD]}, subs={2: [("ยังหาได้จาก reflog", D.RED)]})), lf=1.3, rf=1))
    CTX["kicker"] = "LAB 2 · ถ้าไม่ได้ผลตามนี้"
    add(E.tbl("อาการที่พบบ่อยของ LAB 2 มี 5 แบบ", tb(L[7], "อาการ"), tag=""))

    # ============================================================ LAB 3
    L = lab_steps(3)
    title, sc, res, other = lab_paras(3)
    CTX.update(kicker="", group="LAB 3 · revert และ tag")
    add(art(E.divider("LAB 3", title, small="LAB 3 จาก 3", sub_html=p(res))))
    CTX["kicker"] = "LAB 3 · สถานการณ์"
    add(scen("LAB 3 มี 2 สถานการณ์: ย้อนรุ่นที่ push ไปแล้ว และตั้งชื่อรุ่นที่ทีมตกลงใช้", D.lab_plan([
        ("ก", "รุ่นที่ผิดถูก push ไปแล้ว", "git revert", "ขั้นที่ 1–5"), ("ข", "ตั้งชื่อรุ่นที่ทีมตกลงใช้", "git tag", "ขั้นที่ 6–7")]), sc))

    def k3(n):
        CTX["kicker"] = "LAB 3 · ขั้นที่ %d จาก 7 · %s" % (n, TERM)

    k3(1)
    add(lab("สถานการณ์ ก: เพิ่ม refund_approved แล้ว push ขึ้น main", top=[cmd(cb(L[1], "bash"), "sm")], left=[
        p(pp(L[1], 0)), out(cb(L[1], "text")), p(pp(L[1], 1))],
        right=svgbox(D.mini([(MG, ""), (BAD, "bad")], {1: [M, OM, HD]}, tagrows=3))
        + cap("หลัง `git push` ป้าย `origin/main` อยู่ที่ commit ใหม่ GitHub จึงมีรุ่นนี้แล้ว"), lf=1.1, rf=1))
    k3(2)
    add(lab("สองวันต่อมา: commit ที่ผิดอยู่บนสุด และป้าย origin/main อยู่ที่ commit นี้", [
        p(pp(L[2], 0)), cmd(cb(L[2], "bash")), out(cb(L[2], "text"), hl=["origin/main"], cls="sm"), p(pp(L[2], 1))],
        gif(A + "lab3-a-revert.gif", GIFCAP % "2 ถึง 4" + " · รหัส commit ในภาพต่างจากในข้อความ เพราะบันทึกคนละรอบ"), lf=1.25, rf=1))
    k3(3)
    add(lab("git revert HEAD สร้าง commit ใหม่ที่ทำตรงข้ามกับ commit ล่าสุด", [
        p(pp(L[3], 0)), cmd(cb(L[3], "bash")), p(pp(L[3], 1)), out(cb(L[3], "text")), p(pp(L[3], 2))],
        svgbox(D.mini([(MG, ""), (BAD, "bad"), (REV, "fix")], {1: [OM], 2: [M, HD]}, subs={1: [("commit ที่ผิด", D.RED)], 2: [("commit ที่ย้อน", D.GREEN)]}))
        + cap("commit ที่ผิดยังอยู่ในประวัติ และ GitHub ยังไม่มี commit ที่ย้อน จนกว่าจะ `git push`"), lf=1.15, rf=1))
    k3(4)
    add(lab("ไฟล์กลับเป็นรุ่นก่อนหน้าโดยไม่ต้องเทรนใหม่ และประวัติยังมี commit ที่ผิดอยู่ครบ", [
        cmd(cb(L[4], "bash")), out(cb(L[4], "text", 0)), out(cb(L[4], "text", 1), hl=["Revert", "c64a626"], cls="sm"), p(pp(L[4], 0))],
        svgbox(D.mini([(MG, ""), (BAD, "bad"), (REV, "fix")], {1: [OM], 2: [M, HD]},
                      subs={0: ["recall = 0.843"], 1: [("recall = 0.951", D.RED)], 2: [("recall = 0.843", D.GREEN)]})), lf=1.4, rf=1))
    k3(5)
    add(lab("git push ส่ง commit ที่ย้อนขึ้น GitHub เป็นการ push ปกติ", [
        cmd(cb(L[5], "bash")), p(pp(L[5], 0))],
        svgbox(D.mini([(MG, ""), (BAD, "bad"), (REV, "fix")], {2: [M, OM, HD]}, tagrows=3))
        + cap("หลัง `git push` ป้าย `origin/main` ตามมาอยู่ที่ commit ที่ย้อน"), lf=1, rf=1.1))
    k3(6)
    add(lab("สถานการณ์ ข: ติด tag v1.0 ให้รุ่นที่ทีมตกลงใช้", top=[cmd(cb(L[6], "bash"))], left=[
        out(cb(L[6], "text", 0)), p(pp(L[6], 0)), out(cb(L[6], "text", 1), hl=["tag: v1.0"], cls="sm"), p(pp(L[6], 1))],
        right=gif(A + "lab3-b-tag.gif", "ภาพเคลื่อนไหวจาก Terminal จริงของ JupyterLab"), lf=1.75, rf=1))
    k3(7)
    add(lab("git push origin v1.0 ส่ง tag ขึ้น GitHub และลิงก์ของหน้า tag คือสิ่งที่ต้องส่ง", [
        cmd(cb(L[7], "bash")), p(pp(L[7], 0)), p(pp(L[7], 1))],
        svgbox(D.mini([(BAD, ""), (REV, "")], {1: [TG, M, OM]}, tagrows=3))
        + cap("ป้าย `v1.0` ติดอยู่ที่ commit `ee9586f` ทั้งในเครื่องเราและบน GitHub"), lf=1.2, rf=1))
    CTX["kicker"] = "LAB 3 · ถ้าไม่ได้ผลตามนี้"
    add(E.tbl("อาการที่พบบ่อยของ LAB 3 มี 5 แบบ", tb(L[7], "อาการ"), tag=""))

    # ============================================================ สรุป
    CTX.update(kicker="สรุปของสัปดาห์", group="สรุป")
    add(E.tbl("ความผิดพลาด 5 แบบของสัปดาห์นี้ใช้คำสั่งต่างกัน ตามว่างานไปถึงไหนแล้ว", table("สรุปของสัปดาห์", "ความผิดพลาด"), tag=""))
    add(dia("คำสั่งอีก 3 ตัวของสัปดาห์นี้ไม่ได้ย้อนงาน", D.three_cmds(), [
        "`git checkout <commit>` เข้าไปดูรุ่นเก่า",
        "`git reflog` หารหัส commit ที่ถอดออกไปแล้ว",
        "`git tag` ตั้งชื่อรุ่น"]))
    CTX["kicker"] = "สรุปหัวข้อ Git ทั้ง 3 สัปดาห์"
    add(E.tbl("ตลอด 3 สัปดาห์ Git เก็บรุ่นของโค้ดและผลวัดขนาดเล็ก", table("สรุปหัวข้อ Git", "สัปดาห์"),
              post=note("สิ่งที่ยังไม่มีที่เก็บรุ่นคือข้อมูลและไฟล์โมเดล ซึ่งเป็นหัวข้อถัดไปของวิชา", label="ขอบเขต"), tag=""))
    CTX["kicker"] = "สิ่งที่ต้องส่ง"
    todo = [re.sub(r"^\d+\.\s*", "", l) for l in sec("สิ่งที่ต้องส่ง")[0]["lines"]]
    add(dia("สิ่งที่ต้องส่งมี 3 อย่าง: ลิงก์หน้า tag ภาพ git log และคำตอบสั้น 2 ข้อ",
            D.svg(900, 300, D.chain([(MG, ""), (BAD, ""), (REV, "")], {2: [M, TG, OM]}, 90, 150, 170, 275, fs=21,
                                    subs={1: ["Add refund_approved", "as a feature"], 2: ['Revert "Add refund_approved', 'as a feature"']}, sfs=16)), todo))
    CTX.update(kicker="", group="สรุป")
    add(art(E.divider("จบหัวข้อ Git", "ถัดไป: รุ่นของข้อมูลและไฟล์โมเดล",
                      "<p>ตลอด 3 สัปดาห์ Git เก็บรุ่นของโค้ดและผลวัดขนาดเล็ก</p>"
                      "<p>สิ่งที่ยังไม่มีที่เก็บรุ่นคือข้อมูลและไฟล์โมเดล ซึ่งเป็นหัวข้อถัดไปของวิชา</p>"
                      '<p>รายละเอียดทุกขั้นตอน: <a href="README.md" target="_blank">README.md</a></p>')))
    return E.SL


if __name__ == "__main__":
    for st in (sys.stdout, sys.stderr):
        if hasattr(st, "reconfigure"):
            st.reconfigure(encoding="utf-8", errors="replace")
    E.write(build(), out=OUT, title=TITLE)
    if "--linked" not in sys.argv:      # ค่าเริ่มต้น = ไฟล์เดียวจบ · ใส่ --linked เพื่ออ้างภาพจาก assets/ (ไฟล์เล็ก ใช้ตอนตรวจ)
        embed_assets(os.path.join(E.ROOT, OUT))

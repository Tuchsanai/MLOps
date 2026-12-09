#!/usr/bin/env python3
"""สร้าง Week03_Git_Slides.html ของบทนี้ (สไลด์ประกอบการสอน ไฟล์เดียว ฝังภาพเป็น Base64)

  python tools/build_slides.py            (รันจากโฟลเดอร์ week03)
  python tools/build_slides.py --linked   (อ้างภาพจาก assets/ ไฟล์เล็ก ใช้ตอนตรวจ)

ลำดับ: ปก → ทฤษฎี Git → ทฤษฎี MLOps → Git ช่วยงาน ML ตรงไหน → สถานการณ์ → LAB 1 → LAB 2 → สรุป
ที่มาของเนื้อหา
- คำสั่ง ผลที่ต้องได้ โค้ด และตาราง: อ่านจาก README.md ตอนสร้าง (คำสั่งตรงตัวอักษร มีปุ่มคัดลอก)
- แผนภาพ SVG และ widget: tools/slides_diagrams.py (เขียนด้วยโค้ด ตัวเลขและรหัส commit คัดจาก README.md)
- ภาพหน้าจอและ GIF ของ LAB: assets/lab*.png, assets/lab*.gif (ไม่มีภาพที่สร้างด้วย AI)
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

S = E.slide
OUT, TITLE = "Week03_Git_Slides.html", "MLOps สัปดาห์ที่ 3 · branch, merge และ pull request ในงาน ML"
A = "assets/"
SECS = E.load("README.md")

# สไตล์สิ่งพิมพ์ชุดเดียวกับสไลด์ Week 01 และ Week 02 (พื้นเรียบ ตารางเส้นบาง ภาพไม่มีเงา โค้ดขอบเหลี่ยม) + การจัดวางของบทนี้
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
.row3{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:0 36px;border-top:1px solid #c4d1da;padding-top:.2em}
.row3 .stp{border-top:0;font-size:.94em}
""" + D.WCSS
E.JS += D.WJS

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


def dtop(title, svg_, items, pg="", tag="", maxfs=1.15):
    """แผนภาพเต็มความกว้างด้านบน + คำอธิบายเรียงเลขเป็นแถวด้านล่าง (ใช้กับแผนภาพแนวนอน เช่น กราฟของ commit)"""
    sl = S(title, '<div class="svgfull">%s</div><div class="row3" style="--n:%d">%s</div>' % (svg_, len(items), steps(items)), tag=tag, maxfs=maxfs)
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
    raw = ('<div class="inner"><div class="small">Machine Learning Operations (MLOps) · Week 03<br>Git สำหรับงาน ML สัปดาห์ที่ 2 จาก 3</div>'
           '<h1>branch, merge และ pull request<br>ในงาน ML</h1>'
           '<div class="sub">ทดลองปรับโมเดลบน branch แยก รวมงานกลับด้วย merge แก้ conflict เมื่อสองคนแก้บรรทัดเดียวกัน และใช้ pull request เป็นด่านตรวจก่อนโมเดลรุ่นใหม่เข้า main</div>'
           '<div class="by">ผศ. ดร.ทัศนัย พลอยสุวรรณ</div><div class="hint"></div></div>')
    return art({"raw": raw, "cls": "cover", "style": "", "title": "branch, merge และ pull request ในงาน ML", "kicker": "", "tag": "", "lead": ""})


def roadmap():
    rows = table("ลำดับของบท", "ส่วน")["rows"]

    def item(r):
        name = re.sub(r"\[(.+?)\]\(.*?\)", r"\1", r[0])
        return '<div class="ri"><div class="rn">%s</div><div class="rt">%s</div><div class="rd">%s</div></div>' % (name, md(r[1]), md(r[2]))
    return ('<div class="road2"><div class="rhead">ทฤษฎีและสถานการณ์</div><div class="rrow">%s</div>'
            '<div class="rhead">ลงมือทำใน Terminal ของ JupyterLab และบน github.com ต่อจาก repository <code>complaint-urgency</code> ของ Week 02</div><div class="rrow lb">%s</div></div>'
            % ("".join(item(r) for r in rows[:4]), "".join(item(r) for r in rows[4:])))


# คำสั่งของสัปดาห์นี้และ LAB ที่ใช้ (สรุปจากตารางของ README หัวข้อ 1.2 และ 1.6 และขั้นของ LAB · ไม่อ่านจาก README)
WEEK_CMDS = [["`git branch`, `git switch`, `git switch -c`, `git branch -d`", "LAB 1"],
             ["`git merge`, `git merge --no-edit`", "LAB 1, 2"],
             ["`git log --oneline --graph --all`", "LAB 1, 2"],
             ["`git commit --no-edit` (ปิดการ merge หลังแก้ conflict)", "LAB 2"],
             ["`git push -u origin <ชื่อ>`, `git pull`", "LAB 2"]]


def week_cmds():
    return {"t": "table", "head": ["คำสั่ง", "ใช้ใน"], "rows": WEEK_CMDS}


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


def side(items, post=""):
    return '<div class="side">%s%s</div>' % (steps(items), post)


def text(t_):
    """บล็อกข้อความที่ผู้เรียนคัดลอกไปวางในไฟล์ (ตรงตัวอักษรตาม README มีปุ่มคัดลอก)"""
    return E.pre_html(t_, "text", "cmd sm")


def build():
    AF, B0, F1, B3, C1, D3, M1, E5, T7, E3 = D.AF, D.B0, D.F1, D.B3, D.C1, D.D3, D.M1, D.E5, D.T7, D.E3
    # ============================================================ เปิดเรื่อง
    CTX.update(kicker="", group="เริ่มต้น")
    add(cover_page())
    CTX["kicker"] = "ลำดับของบท"
    add(S("บทนี้เรียนทฤษฎีให้ครบก่อน แล้วจึงลงมือทำ 2 LAB ต่อเนื่องกัน", roadmap(), cls="mid", maxfs=1.25))

    # ============================================================ 1 · ทฤษฎี Git
    CTX.update(kicker="", group="1 · ทฤษฎี Git")
    add(art(E.divider("ส่วนที่ 1", "ทฤษฎี Git", "<p>branch · HEAD · merge สองแบบ · conflict · pull request</p>"
                      "<p>จบส่วนนี้ ผู้เรียนอธิบาย branch, HEAD, merge สองแบบ, conflict และ pull request ได้</p>")))

    CTX["kicker"] = "ทฤษฎี Git · 1.1 branch คือป้ายที่ชี้ไปยัง commit"
    add(dtop("ใน Week 02 ทุก commit ต่อกันเป็นสายเดียว และมีป้าย main ชี้ที่ commit ล่าสุด", D.g_chain(1), [
        "5 commit นี้คืองานของ Week 02 ต่อกันเป็นสายเดียว",
        "คำว่า `main` คือชื่อของ **branch**",
        "branch คือป้ายชื่อที่ชี้ไปยัง commit หนึ่งตัว ตอนนี้คือ `f1f4b8a`"], pg="1/3"))
    add(dtop("เมื่อ commit ใหม่ ป้ายของ branch ที่เราอยู่จะเลื่อนตามไปที่ commit ใหม่", D.g_chain(2), [
        "ก่อน commit สุดท้ายของ Week 02 ป้าย `main` ชี้ที่ `b0a5430`",
        "เมื่อ commit `f1f4b8a` เกิดขึ้น ป้าย `main` เลื่อนตามมา",
        "เราไม่ต้องสั่งให้ป้ายเลื่อน Git ทำให้เองทุกครั้งที่ commit"], pg="2/3"))
    add(dtop("การสร้าง branch คือการเพิ่มป้ายอีกหนึ่งใบ ไม่ได้คัดลอกไฟล์", D.g_twolabels(), [
        "สร้าง branch ชื่อ `fix/scaling` ที่ commit `f1f4b8a`",
        "ตอนนี้ commit เดียวมีป้าย 2 ใบ คือ `main` และ `fix/scaling`",
        "ไฟล์ในโฟลเดอร์ยังเป็นชุดเดิม การสร้าง branch จึงเร็วและไม่เปลืองที่"], pg="3/3"))

    CTX["kicker"] = "ทฤษฎี Git · 1.2 HEAD บอกว่าเราอยู่บน branch ใด"
    add(dtop("HEAD คือตัวชี้ที่บอกว่าตอนนี้เราทำงานอยู่บน branch ใด", D.g_head(1), [
        "เมื่อมีป้ายมากกว่าหนึ่งใบ Git ต้องรู้ว่าเราอยู่บน branch ใด",
        "**HEAD** คือตัวชี้ที่บอกเรื่องนี้",
        "ในภาพ HEAD ชี้ที่ `main` เราจึงทำงานอยู่บน `main`"], pg="1/3"))
    add(dtop("git switch ย้าย HEAD ไปยัง branch ที่ระบุ", D.g_head(2), [
        "พิมพ์ `git switch fix/scaling`",
        "HEAD ย้ายไปชี้ที่ `fix/scaling`",
        "ไฟล์ในโฟลเดอร์จะเปลี่ยนเป็นรุ่นของ branch นั้น ในภาพนี้ทั้งสอง branch ชี้ commit เดียวกัน ไฟล์จึงยังเหมือนเดิม"], pg="2/3"))
    add(dtop("commit ใหม่ไปต่อท้าย branch ที่ HEAD ชี้อยู่ ส่วน main ยังอยู่ที่เดิม", D.g_head(3), [
        "เราอยู่บน `fix/scaling` แล้ว commit จึงได้ `b37feed`",
        "ป้าย `fix/scaling` เลื่อนไปที่ `b37feed`",
        "ป้าย `main` ยังชี้ที่ `f1f4b8a` เหมือนเดิม",
        "ชื่อ branch และรหัส commit ในแผนภาพของบทนี้คืองานที่จะทำจริงใน LAB"], pg="3/3"))
    add(E.tbl("คำสั่งเกี่ยวกับ branch มี 4 คำสั่ง", table("1.2", "คำสั่ง"), tag=""))

    CTX["kicker"] = "ทฤษฎี Git · 1.3 merge แบบ fast-forward"
    add(dtop("merge คือการนำงานของอีก branch เข้ามารวมกับ branch ที่เราอยู่", D.g_ff(1), [
        "งานแก้คำเตือนอยู่บน `fix/scaling` ที่ commit `b37feed`",
        "เรากลับมาอยู่บน `main` แล้วพิมพ์ `git merge fix/scaling`",
        "คำถามคือ Git จะรวมอย่างไร"], pg="1/3"))
    add(dtop("ถ้า main ไม่มี commit ใหม่ตั้งแต่แยก branch Git แค่เลื่อนป้าย main ไปข้างหน้า", D.g_ff(2), [
        "`main` ไม่มี commit ใหม่เลยตั้งแต่แยก `fix/scaling` ออกไป",
        "Git จึงแค่เลื่อนป้าย `main` ไปที่ `b37feed` เรียกว่า **fast-forward**",
        "ไม่มี commit ใหม่เกิดขึ้น ประวัติยังเป็นเส้นตรง"], pg="2/3"))
    add(dtop("git branch -d ลบป้ายของ branch ที่รวมแล้ว ส่วน commit ยังอยู่ครบ", D.g_ff(3), [
        "หลัง merge ป้าย `fix/scaling` ไม่จำเป็นแล้ว",
        "`git branch -d fix/scaling` ลบเฉพาะป้ายชื่อ",
        "commit `b37feed` ยังอยู่ใน `main`"], pg="3/3"))

    CTX["kicker"] = "ทฤษฎี Git · 1.4 merge แบบ 3-way"
    add(dtop("สอง branch แยกจาก commit เดียวกัน และแต่ละ branch มี commit ของตัวเอง", D.g_3way(1), [
        "คุณเพิ่มการวัด recall บน `metric/recall` ได้ commit `1cf15f8`",
        "เพื่อนเขียนเอกสารบน `docs/data-columns` ได้ commit `3023e05`",
        "ทั้งสอง branch แยกจาก `b37feed` ซึ่งเป็นจุดที่ `main` อยู่"], pg="1/6"))
    add(dtop("merge branch แรกยังเป็น fast-forward เพราะ main ยังไม่มี commit ของตัวเอง", D.g_3way(2), [
        "พิมพ์ `git merge metric/recall` ขณะอยู่บน `main`",
        "`main` ยังอยู่ที่ `b37feed` Git จึงเลื่อนป้ายไปที่ `1cf15f8` ได้",
        "ตอนนี้ `main` มี commit ที่ `docs/data-columns` ไม่มี"], pg="2/6"))
    add(dtop("merge branch ที่สอง Git เลื่อนป้ายเฉย ๆ ไม่ได้ เพราะสองฝั่งต่างมี commit ของตัวเอง", D.g_3way(3), [
        "`main` มี `1cf15f8` ส่วน `docs/data-columns` มี `3023e05`",
        "ถ้าเลื่อนป้าย `main` ไปที่ `3023e05` งานวัด recall จะหายจาก `main`",
        "Git จึงต้องสร้าง commit ใหม่ที่รวมงานของสองฝั่ง"], pg="3/6"))
    add(dtop("Git สร้าง merge commit ซึ่งมี commit ก่อนหน้าสองตัว", D.g_3way(4), [
        "พิมพ์ `git merge --no-edit docs/data-columns`",
        "Git สร้าง **merge commit** `37100a4`",
        "commit ก่อนหน้าของ `37100a4` มีสองตัว คือ `1cf15f8` และ `3023e05`",
        "ป้าย `main` เลื่อนไปที่ merge commit"], pg="4/6"))
    add(dtop("ชื่อ 3-way มาจากการที่ Git เทียบ 3 จุด", D.g_3way(5), [
        "จุดที่ 1 คือปลายของ branch ที่เราอยู่",
        "จุดที่ 2 คือปลายของ branch ที่กำลังรวมเข้ามา",
        "จุดที่ 3 คือ commit ร่วมตัวล่าสุด ในภาพคือ `b37feed`"], pg="5/6"))
    add(dia("ถ้าสองฝั่งแก้คนละไฟล์หรือคนละส่วนของไฟล์ Git รวมให้เอง", D.g_autofiles(), [
        "`metric/recall` แก้ `train.py` และ `result.txt`",
        "`docs/data-columns` แก้ `README.md`",
        "ไม่มีไฟล์ใดถูกแก้ทั้งสองฝั่ง Git จึงรวมให้โดยไม่ถามเรา"], pg="6/6"))
    add(widget("ทดลอง: สร้าง branch แล้ว commit และ merge ดูว่าได้ Fast-forward หรือ merge commit", D.w_branch(),
               "ลองสองแบบ: (1) commit บน `fix/scaling` อย่างเดียวแล้ว merge (2) commit บนทั้งสอง branch แล้ว merge · ชื่อ C1, C2 เป็นชื่อสมมติของ commit ในหน้านี้"))

    CTX["kicker"] = "ทฤษฎี Git · 1.5 conflict เกิดเมื่อสองฝั่งแก้บรรทัดเดียวกัน"
    add(dia("ถ้าสอง branch แก้บรรทัดเดียวกันเป็นคนละแบบ Git ไม่รู้ว่าควรเก็บแบบใด", D.g_conflict(2), [
        "บน `main` ทีมตั้ง `test_size=0.25` ได้ commit `ed5424c`",
        "บน `exp/test-size-30` เพื่อนตั้ง `test_size=0.3` ได้ commit `73f155c`",
        "ทั้งสองแก้บรรทัดเดียวกันของ `train.py`",
        "Git จึงหยุดการ merge และให้เราตัดสิน เรียกว่า **conflict**"]))
    add(wide("Git ใส่เครื่องหมาย 3 บรรทัดไว้ในไฟล์ เพื่อบอกว่าส่วนใดขัดกัน", D.g_markers(1),
             "เครื่องหมายทั้งสามบรรทัดเป็นข้อความธรรมดาที่ Git เขียนลงในไฟล์ ถ้าไม่ลบออก Python จะรันไฟล์นี้ไม่ได้", pg="1/2"))
    add(wide("ส่วนบนของบล็อกคือของ branch ที่เราอยู่ และส่วนล่างคือของ branch ที่กำลังรวมเข้ามา", D.g_markers(2),
             "ระหว่าง `<<<<<<< HEAD` กับ `=======` คือของ branch ที่เราอยู่ · ระหว่าง `=======` กับ `>>>>>>> exp/test-size-30` คือของ branch ที่กำลังรวมเข้ามา", pg="2/2"))
    add(wide("วิธีแก้ conflict มี 3 ขั้น: แก้ไฟล์ แล้ว git add แล้ว git commit", D.g_resolve(),
             "ขั้นแรกทำโดยคน: แก้ไฟล์ให้เหลือเนื้อหาที่ต้องการ และลบเครื่องหมายทั้งสามบรรทัด"))
    add(widget("ทดลอง: เลือกค่า test_size ที่จะเก็บ แล้วปิดการ merge ให้ครบทุกขั้น", D.w_conflict(),
               "ลองกด `python train.py` หรือ `git commit --no-edit` ก่อนแก้ไฟล์ เพื่อดูข้อความที่จะพบเมื่อทำผิดลำดับ"))

    CTX["kicker"] = "ทฤษฎี Git · 1.6 remote branch และ pull request"
    add(dia("branch ที่สร้างในเครื่องยังไม่อยู่บน GitHub จนกว่าจะ push branch นั้นขึ้นไป", D.g_remote(1), [
        "ในเครื่องมี branch `exp/oversample` และ commit ใหม่หนึ่งตัว",
        "GitHub มีเฉพาะ `main`",
        "คนอื่นในทีมจึงยังไม่เห็นงานบน branch นี้"], pg="1/2"))
    add(dia("git push -u origin ส่ง branch ขึ้น GitHub ครั้งแรก และจำคู่ของ branch ไว้", D.g_remote(2), [
        "พิมพ์ `git push -u origin exp/oversample`",
        "GitHub ได้ branch `exp/oversample` พร้อม commit ใหม่",
        "`-u` ทำให้ Git จำไว้ว่า branch นี้คู่กับ branch บน GitHub ครั้งต่อไปพิมพ์แค่ `git push`"], pg="2/2"))
    add(wide("pull request คือคำขอบน GitHub ให้รวม branch หนึ่งเข้ากับอีก branch หนึ่ง", D.g_pr(1),
             "ในภาพคือคำขอให้รวม `exp/oversample` เข้า `main` · GitHub เรียกปลายทางว่า `base` และเรียก branch ที่ขอรวมว่า `compare`", pg="1/3"))
    add(wide("ก่อนรวม คนในทีมเปิดดูบรรทัดที่เปลี่ยน เขียนความเห็นที่บรรทัดนั้น และขอให้แก้", D.g_pr(2),
             "pull request จึงเป็นด่านตรวจก่อนงานเข้า `main` · ตราบใดที่ยังไม่กดรวม `main` ยังเป็นรุ่นเดิม", pg="2/3"))
    add(wide("เมื่อแก้และตรวจผ่านแล้ว ปุ่ม Merge pull request รวม branch เข้า main บน GitHub", D.g_pr(4),
             "การรวมเกิดบน GitHub เครื่องของเรายังไม่มี commit นี้ จนกว่าจะพิมพ์ `git pull` เพื่อดึง commit ใหม่ลงมา", pg="3/3"))
    add(E.tbl("การทำงานกับ pull request ใช้ 2 คำสั่ง และ 3 ปุ่มบน GitHub", table("1.6", "คำสั่งหรือปุ่ม"), tag=""))
    add(widget("ทดลอง: พา branch exp/oversample ผ่านด่าน pull request จนถึง main", D.w_pr(),
               "สังเกตค่า recall ของ `main` ทั้งสองฝั่ง: เปลี่ยนเมื่อกด **Merge pull request** บน GitHub ก่อน แล้วจึงเปลี่ยนในเครื่องเมื่อ `git pull`"))
    CTX["kicker"] = "ทฤษฎี Git · คำสั่งของสัปดาห์นี้"
    add(E.tbl("คำสั่งของสัปดาห์นี้ และ LAB ที่ใช้", week_cmds(), tag=""))

    # ============================================================ 2 · ทฤษฎี MLOps
    CTX.update(kicker="", group="2 · ทฤษฎี MLOps")
    add(art(E.divider("ส่วนที่ 2", "ทฤษฎี MLOps<br>ทดลองอย่างไรไม่ให้ของที่ใช้อยู่พัง",
                      "<p>หนึ่งการทดลองต่อหนึ่ง branch · accuracy กับ recall · data leakage · ไฟล์ผลที่สร้างจากโค้ด</p>"
                      "<p>จบส่วนนี้ ผู้เรียนอธิบายได้ว่าทำไม accuracy อย่างเดียวไม่พอ และ data leakage คืออะไร</p>")))
    CTX["kicker"] = "ทฤษฎี MLOps · 2.1 การทดลองหนึ่งแนว = หนึ่ง branch"
    add(dtop("ถ้าทดลองบน main ตรง ๆ รุ่นที่ใช้ได้จะปนกับรุ่นที่ยังไม่รู้ผล", D.g_exp_main(), [
        "งาน ML คือการทดลองซ้ำ: ลองปรับข้อมูล ลองโมเดลใหม่ ลองตัววัดใหม่",
        "การทดลองส่วนใหญ่ได้ผลไม่ดีกว่าเดิม",
        "ถ้าทุกการทดลองเป็น commit บน `main` เราจะบอกไม่ได้ว่ารุ่นใดคือรุ่นที่ใช้ได้"], pg="1/2"))
    add(dtop("แนวปฏิบัติ: main เป็นรุ่นที่ทีมยอมรับแล้วเสมอ การทดลองแต่ละแนวอยู่บน branch ของตัวเอง", D.g_exp_branch(2), [
        "`main` เป็นรุ่นที่ทีมยอมรับแล้วเสมอ",
        "การทดลองแต่ละแนวอยู่บน branch ของตัวเอง",
        "ได้ผลดีจึง merge กลับ",
        "ได้ผลไม่ดีก็ทิ้ง branch นั้นไป โดย `main` ไม่ถูกแตะ"], pg="2/2"))

    CTX["kicker"] = "ทฤษฎี MLOps · 2.2 accuracy อย่างเดียวหลอกเราได้"
    add(dia("ชุดทดสอบมี 400 เรื่อง และเป็นคำร้องเร่งด่วนจริง 80 เรื่อง", D.g_grid("base"), [
        "โมเดลบน `main` ตอนจบ Week 02 วัดผลบนชุดทดสอบ 400 เรื่อง",
        "ในจำนวนนี้เป็นคำร้องเร่งด่วนจริง 80 เรื่อง",
        "อีก 320 เรื่องไม่เร่งด่วน สองกลุ่มมีจำนวนต่างกันมาก เรียกว่า **ข้อมูลไม่สมดุล**"], pg="1/4"))
    add(dia("accuracy ถามว่าทำนายถูกกี่เรื่องจากทั้งหมด โมเดลตอนจบ Week 02 ได้ 0.880", D.g_grid("acc"), [
        "**accuracy** ถามว่า ทำนายถูกกี่เรื่องจากทั้งหมด",
        "โมเดลทำนายถูก 352 เรื่องจาก 400 เรื่อง จึงได้ 0.880",
        "ตัวเลขนี้ฟังดูดี แต่ยังไม่ได้บอกว่าเรื่องที่ผิดอยู่ในกลุ่มใด"], pg="2/4"))
    add(dia("recall ถามว่าคำร้องเร่งด่วนจริง 80 เรื่อง โมเดลจับได้กี่เรื่อง คำตอบคือ 51", D.g_grid("recall"), [
        "**recall** ดูเฉพาะคำร้องเร่งด่วนจริง 80 เรื่อง",
        "โมเดลจับได้ 51 เรื่อง และพลาด 29 เรื่อง",
        "recall จึงเป็น 0.637 ทั้งที่ accuracy เป็น 0.880",
        "งานนี้ต้องการไม่ให้คำร้องเร่งด่วนหลุด จึงต้องดู recall"], pg="3/4"))
    add(dia("โมเดลที่ตอบ \"ไม่เร่งด่วน\" ทุกเรื่อง ได้ accuracy ถึง 0.800", D.g_grid("allno"), [
        "สมมติโมเดลตอบว่า \"ไม่เร่งด่วน\" ทุกเรื่อง",
        "โมเดลนี้ตอบถูก 320 เรื่อง เพราะคำร้องส่วนใหญ่ไม่เร่งด่วน",
        "accuracy จึงได้ 0.800 ทั้งที่จับคำร้องเร่งด่วนไม่ได้เลย",
        "เมื่อข้อมูลไม่สมดุล ต้องดูตัววัดที่ตรงกับเป้าของงาน"], pg="4/4"))
    add(widget("ทดลอง: นับ accuracy และ recall ของสองโมเดลบนชุดทดสอบ 400 เรื่อง", D.w_metric(),
               "จำนวน 51 และ 29 มาจากผลรันจริง · จำนวนเรื่องไม่เร่งด่วนที่ทำนายผิด 19 เรื่อง คำนวณจาก accuracy 0.880 (ถูก 352 จาก 400)"))

    CTX["kicker"] = "ทฤษฎี MLOps · 2.3 data leakage: ผลดีเพราะโมเดลเห็นคำตอบล่วงหน้า"
    add(dia("เพื่อนแก้ข้อมูลไม่สมดุลด้วยการคัดลอกแถวคำร้องเร่งด่วนเพิ่มอีก 3 ชุด", D.g_leak("bad", 2), [
        "ข้อมูลมีแถวเร่งด่วนน้อยกว่าแถวไม่เร่งด่วนมาก",
        "เพื่อนคัดลอกแถวเร่งด่วนเพิ่มอีก 3 ชุด รวมเป็น 4 เท่าของเดิม",
        "แต่ทำขั้นนี้ **ก่อน** แบ่ง train/test"], pg="1/4"))
    add(dia("เมื่อคัดลอกก่อนแบ่ง แถวเดียวกันจะไปอยู่ทั้งในชุด train และชุด test", D.g_leak("bad", 3), [
        "การแบ่ง train/test สุ่มเลือกแถวจากข้อมูลที่คัดลอกแล้ว",
        "แถวที่คัดลอกจึงกระจายไปอยู่ทั้งสองฝั่ง",
        "**Data leakage** คือการที่ข้อมูลของชุดทดสอบหลุดเข้าไปในการเทรน",
        "ผลวัดจึงสูงกว่าที่จะได้เมื่อใช้งานจริง"], pg="2/4"))
    add(dia("ลำดับที่ถูก: แบ่ง train/test ก่อน แล้วปรับเฉพาะฝั่ง train", D.g_leak("good", 3), [
        "แบ่ง train/test ก่อนเป็นขั้นแรก",
        "ปรับเฉพาะฝั่ง train เช่น ใช้ `class_weight=\"balanced\"` ให้โมเดลให้น้ำหนักกับกลุ่มน้อยมากขึ้น",
        "ชุดทดสอบไม่ถูกแตะ ผลวัดจึงเชื่อได้"], pg="3/4"))
    add(dia("recall 0.991 ไม่ใช่ความสามารถของโมเดล ตัวเลขที่เชื่อได้คือ 0.843", D.g_bars(3), [
        "โมเดลบน `main` ได้ recall 0.627",
        "วิธีที่รั่วได้ 0.991 เพราะโมเดลเคยเห็นแถวเดียวกับในชุดทดสอบมาแล้ว",
        "วิธีที่ไม่รั่วได้ 0.843",
        "สัญญาณเตือนคือผลที่ดีขึ้นมากผิดปกติจากการแก้เพียงไม่กี่บรรทัด"],
            post=note("ตัวเลขของ `main` ในหน้านี้ต่างจากหัวข้อ 2.2 เล็กน้อย เพราะระหว่างทางเราจะปรับสเกลใน LAB 1 และเปลี่ยน `test_size` ใน LAB 2", label="หมายเหตุ"),
            tag="ผลรันจริงของบทนี้", pg="4/4"))
    add(widget("ทดลอง: สลับลำดับของการคัดลอกแถวกับการแบ่งข้อมูล แล้วดู recall", D.w_leak(),
               "ตัวเลข accuracy และ recall ทั้ง 3 ชุดคือผลรันจริงของบทนี้ ส่วนช่องสี่เหลี่ยมเป็นภาพประกอบขนาดย่อ"))

    CTX["kicker"] = "ทฤษฎี MLOps · 2.4 ไฟล์ผลที่สร้างจากโค้ด ไม่ต้องแก้ด้วยมือ"
    add(dia("ถ้า result.txt เกิด conflict ให้แก้ train.py ให้ถูกก่อน แล้วรันใหม่", D.g_generated(), [
        "`result.txt` ถูกเขียนโดย `train.py`",
        "ถ้าไฟล์นี้เกิด conflict เราไม่เลือกตัวเลขด้วยมือ",
        "ให้แก้ `train.py` ให้ถูกก่อน แล้วรันใหม่",
        "ไฟล์ผลจะถูกสร้างใหม่ตรงกับโค้ดเสมอ"]))

    # ============================================================ 3 · Git ช่วยงาน ML ตรงไหน
    CTX.update(kicker="", group="3 · Git ช่วยงาน ML ตรงไหน")
    add(art(E.divider("ส่วนที่ 3", "Git ช่วยงาน ML ตรงไหน",
                      "<p>จับคู่สิ่งที่ต้องการในงาน ML กับเครื่องมือของ Git ทีละข้อ รวม 5 ข้อ</p><p>ปิดท้ายด้วยสิ่งที่ Git ไม่ได้ช่วย</p>")))
    CTX["kicker"] = "Git ช่วยงาน ML ตรงไหน · สิ่งที่ต้องการในงาน ML กับคำตอบของ Git"
    heads = ["ทดลองโดยไม่ทำให้รุ่นที่ใช้อยู่เสียหาย: branch ต่อหนึ่งการทดลอง",
             "นำการทดลองที่ได้ผลเข้ารุ่นหลัก: git merge",
             "รวมงานของหลายคนที่ทำพร้อมกัน: merge แบบ 3-way",
             "สองคนตั้งค่าไม่ตรงกัน: conflict บังคับให้ทีมตัดสิน",
             "ตรวจหาความผิดพลาดก่อนโมเดลเข้ารุ่นหลัก: pull request และความเห็นรายบรรทัด"]
    for k, h in enumerate(heads):
        add(wide(h, D.match(k + 1), pg="%d/5" % (k + 1)))
    add(dia("Git แสดงว่าบรรทัดใดเปลี่ยน แต่ไม่บอกว่าการเปลี่ยนนั้นถูกหลัก ML หรือไม่", D.no_help(), [
        "Git แสดงว่าบรรทัดใดเปลี่ยน",
        "Git **ไม่บอก** ว่าการเปลี่ยนนั้นถูกหลัก ML หรือไม่",
        "data leakage ใน LAB 2 ถูกพบเพราะมีคนอ่านโค้ด ไม่ใช่เพราะ Git เตือน"]))

    # ============================================================ 4 · สถานการณ์
    CTX.update(kicker="", group="4 · สถานการณ์ของสัปดาห์นี้")
    add(art(E.divider("ส่วนที่ 4", "สถานการณ์ของสัปดาห์นี้<br>สองคนแก้โมเดลเดียวกัน",
                      "<p>เรื่องต่อจาก Week 02: โมเดลทำนายคำร้องเร่งด่วนของร้านค้าออนไลน์</p>"
                      "<p>ผู้เรียนรับบทนักศึกษาฝึกงานในทีม ML และมีเพื่อนฝึกงานอีกหนึ่งคน</p>")))
    CTX["kicker"] = "สถานการณ์ของสัปดาห์นี้ · สองคนแก้โมเดลเดียวกัน"
    add(dia("โมเดลที่รายงานว่าได้ accuracy 0.880 ปล่อยคำร้องเร่งด่วนหลุดไปเกินหนึ่งในสาม", D.g_report(), [
        "ทีม ML รายงานว่าโมเดลได้ accuracy 0.880",
        "หัวหน้าทีมบริการลูกค้าแจ้งว่า คำร้องเร่งด่วนหลุดไปเกินหนึ่งในสาม",
        "ตัวเลขในชุดทดสอบตรงกับที่แจ้ง: คำร้องเร่งด่วนจริง 80 เรื่อง โมเดลพลาด 29 เรื่อง"]))
    add(dia("พี่เลี้ยงให้คุณกับเพื่อนช่วยกันแก้ โดยโมเดลบน main ต้องใช้งานได้ตลอดเวลา", D.g_roles(), [
        "เงื่อนไขมีข้อเดียว: โมเดลบน `main` ต้องใช้งานได้ตลอดเวลา",
        "งานของคุณ: แก้คำเตือน `ConvergenceWarning` ที่ค้างมาจากสัปดาห์ก่อน และเพิ่มการวัด recall",
        "งานของเพื่อน: เขียนเอกสารอธิบายข้อมูล แล้วลองวิธีเพิ่ม recall",
        "ใน LAB ผู้เรียนคนเดียวเล่นทั้งสองบทบาท โดยสลับ branch แทนการสลับคน"]))
    add(wide("LAB ทั้งสองมี 4 สถานการณ์ แต่ละสถานการณ์ฝึกเครื่องมือหนึ่งอย่าง", D.labmap(),
             "ทุก LAB ทำต่อจาก repository `complaint-urgency` ของ Week 02 ใน container `devtools`"))

    # ============================================================ LAB 1
    WEB, TERM, EDIT = "ทำในเบราว์เซอร์ที่ github.com", "ทำใน Terminal ของ JupyterLab", "แก้ไฟล์ใน JupyterLab"
    TG = "ภาพเคลื่อนไหวจากภาพหน้าจอจริงของ Terminal ใน JupyterLab แถบคำแนะนำเพิ่มเข้าไปภายหลัง"
    L = lab_steps(1)
    title, ps = lab_head(1)
    CTX.update(kicker="", group="LAB 1 · ทดลองบน branch แล้ว merge กลับ")
    add(art(E.divider("LAB 1", title, small="LAB 1 จาก 2", sub_html="".join(p(x) for x in ps[:3]))))

    def k1(n, where=TERM):
        CTX["kicker"] = "LAB 1 · ขั้นที่ %d จาก 10 · %s" % (n, where)

    CTX["kicker"] = "LAB 1 · ก่อนเริ่ม · ข้อควรระวังตลอดสัปดาห์นี้"
    add(dia("ปิดแท็บ train.py ก่อนสลับ branch ทุกครั้ง แล้วเปิดใหม่เมื่อจะแก้", D.g_tabs(), [
        "เริ่มที่โฟลเดอร์ `/workspace/complaint-urgency` ซึ่งอยู่ที่ commit สุดท้ายของ Week 02",
        "เมื่อสั่ง `git switch` หรือ `git merge` ไฟล์ในโฟลเดอร์จะเปลี่ยน แต่แท็บ `train.py` ที่เปิดค้างไว้ยังแสดงเนื้อหาเดิม",
        "ถ้า JupyterLab ขึ้นกล่อง **File Changed** ให้กด **Revert** ห้ามกด **Overwrite**",
        "ถ้า Git ถาม token ระหว่าง LAB ให้วาง token เดิมของ Week 02"]))

    k1(1)
    add(lab("ดู branch ที่มีด้วย git branch แล้วสร้าง branch ใหม่ด้วย git switch -c", [
        cmd(cb(L[1], "bash", 0)), out(cb(L[1], "text", 0)),
        p("มี branch เดียว และ `*` บอกว่าเราอยู่บน `main` (ถ้าหน้าจอค้างที่ `(END)` ให้กด `q`) จากนั้นสร้าง branch สำหรับการทดลอง"),
        cmd(cb(L[1], "bash", 1)), out(cb(L[1], "text", 1)), out(cb(L[1], "text", 2), hl=["* fix/scaling"]),
        p("ชื่อ branch ควรบอกว่าทำอะไร วิชานี้ใช้คำนำหน้า `fix/` สำหรับการแก้ปัญหา `metric/` สำหรับตัววัด `docs/` สำหรับเอกสาร และ `exp/` สำหรับการทดลองโมเดล")],
        gif(A + "lab1-a-branch-create.gif", TG), lf=1, rf=1.05))
    k1(2, EDIT)
    add(lab("สถานการณ์ ก: เพิ่ม StandardScaler ใน train.py เพื่อแก้คำเตือน", [
        p("เปิด `train.py` แก้ 2 จุด แล้วกด `Ctrl+S`"),
        lb("เพิ่ม 2 บรรทัดต่อจากบรรทัด import เดิม"), py(cb(L[2], "python", 0)),
        lb("เปลี่ยนบรรทัดสร้างโมเดล"), py(cb(L[2], "python", 1))],
        side(["คำเตือนของ scikit-learn แนะนำเองว่า `You might also want to scale the data`",
              "สาเหตุคือ `order_value` มีค่าหลักพัน ขณะที่ `is_vip` มีค่า 0 หรือ 1",
              "`StandardScaler` ปรับทุก feature ให้อยู่ในช่วงใกล้กันก่อนส่งให้โมเดล",
              "`make_pipeline` ทำให้การปรับสเกลเรียนรู้จากชุด train เท่านั้น"]), lf=1.2, rf=1))
    k1(2)
    add(lab("รัน train.py อีกครั้ง คำเตือนหายไป และ accuracy เป็น 0.877", [
        cmd(cb(L[2], "bash")), lb("ผลที่ต้องได้ ไม่มีคำเตือนแล้ว"), out(cb(L[2], "text")),
        p("accuracy เปลี่ยนจาก 0.880 เป็น 0.877 ซึ่งต่างกันเพียง 1 เรื่องจาก 400 เรื่อง"),
        p("ไฟล์เต็มของขั้นนี้: [`starter/train_v3_scaling.py`](starter/train_v3_scaling.py)")],
        gif(A + "lab1-b-scaling-commit.gif", "ภาพเคลื่อนไหวจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 2 ถึง 4"), lf=0.85, rf=1.15))
    k1(3)
    add(lab("commit งานแก้คำเตือนบน branch fix/scaling", [
        cmd(cb(L[3], "bash")), lb("ผลที่ต้องได้"), out(cb(L[3], "text"), hl=["fix/scaling b37feed"]),
        p("ชื่อในวงเล็บเหลี่ยมคือ `fix/scaling` commit นี้อยู่บน branch ของเรา ส่วน `main` ยังเป็นรุ่นเดิม")],
        svgbox(D.g_head(3)), lf=1.3, rf=1))
    k1(4)
    add(lab("git log --oneline --graph --all แสดงประวัติของทุก branch", [
        cmd(cb(L[4], "bash")), out(cb(L[4], "text"), hl=["fix/scaling"], cls="sm")],
        side(["`--graph` วาดเส้นเชื่อม commit ด้วยเครื่องหมาย `*`",
              "`--all` แสดงทุก branch ไม่ใช่เฉพาะ branch ที่เราอยู่",
              "`fix/scaling` อยู่ข้างหน้า `main` หนึ่ง commit",
              "`origin/main` ยังอยู่ที่ `f1f4b8a` เพราะยังไม่ได้ `push`"]), lf=1.6, rf=1))
    k1(5)
    add(lab("กลับไป main แล้วไฟล์ในโฟลเดอร์เปลี่ยนตาม: ผลยังเป็น 0.880", [
        cmd(cb(L[5], "bash")), out(cb(L[5], "text", 0)), out(cb(L[5], "text", 1)), out(cb(L[5], "text", 2)),
        p("ไฟล์ในโฟลเดอร์กลับเป็นรุ่นของ `main`: ผลยังเป็น 0.880 และ `grep -c` นับคำว่า `StandardScaler` ได้ 0 บรรทัด"),
        p("งานบน `fix/scaling` ไม่ได้หายไป แค่อยู่บนอีก branch")],
        gif(A + "lab1-c-switch-back.gif", TG), lf=0.95, rf=1.1))
    k1(6)
    add(lab("merge fix/scaling เข้า main แบบ fast-forward แล้วลบ branch", [
        cmd(cb(L[6], "bash", 0)), out(cb(L[6], "text", 0), hl=["Fast-forward"]),
        p("คำว่า **Fast-forward** บอกว่า Git แค่เลื่อนป้าย `main` ไปที่ `b37feed` จากนั้นลบ branch ที่รวมแล้ว"),
        cmd(cb(L[6], "bash", 1)), out(cb(L[6], "text", 1)),
        p("สิ่งที่ถูกลบคือป้ายชื่อ commit `b37feed` ยังอยู่ใน `main`")],
        gif(A + "lab1-d-merge-ff.gif", TG), lf=0.95, rf=1.1))
    k1(7, EDIT)
    add(lab("สถานการณ์ ข งานของคุณ: สร้าง branch metric/recall แล้วเพิ่มการวัด recall", [
        cmd(cb(L[7], "bash", 0)), p("เปิด `train.py` แก้ 2 จุด แล้วกด `Ctrl+S`"),
        lb("เปลี่ยนบรรทัด import ของ `accuracy_score`"), py(cb(L[7], "python", 0)),
        lb("แทนที่ส่วนท้ายของไฟล์ ตั้งแต่บรรทัด `accuracy = ...` ลงไป ด้วยโค้ดนี้"), py(cb(L[7], "python", 1), "sm")],
        side(["`recall_score` คือฟังก์ชันวัด recall ของ scikit-learn",
              "เก็บผลทำนายไว้ในตัวแปร `pred` แล้วใช้วัดทั้ง accuracy และ recall",
              "`result.txt` มี 2 บรรทัด คือ accuracy และ recall",
              "ไฟล์เต็มของขั้นนี้: [`starter/train_v4_recall.py`](starter/train_v4_recall.py)"]), lf=1.3, rf=1))
    k1(7)
    add(lab("รันแล้วได้ recall 0.625: คำร้องเร่งด่วน 80 เรื่อง โมเดลจับได้ 50 เรื่อง", [
        cmd(cb(L[7], "bash", 1)), lb("ผลที่ต้องได้"), out(cb(L[7], "text", 0), hl=["recall"]), out(cb(L[7], "text", 1)),
        p("recall 0.625 ยืนยันสิ่งที่หัวหน้าทีมบริการลูกค้าแจ้ง: คำร้องเร่งด่วน 80 เรื่องในชุดทดสอบ โมเดลจับได้ 50 เรื่อง")],
        gif(A + "lab1-e-recall-branch.gif", TG), lf=0.95, rf=1.1))
    k1(8, EDIT)
    add(lab("สถานการณ์ ข งานของเพื่อน: สร้าง branch docs/data-columns จาก main แล้วเขียนเอกสาร", [
        cmd(cb(L[8], "bash", 0)),
        p("เปิด `README.md` ของ repository คัดลอกข้อความนี้ไปวางต่อท้ายไฟล์ แล้วกด `Ctrl+S`"),
        text(cb(L[8], "markdown"))],
        side(["สลับไปเล่นบทเพื่อน และปิดแท็บ `train.py` ก่อนสลับ branch",
              "เพื่อนเริ่มงานจาก `main` เช่นกัน จึงยังไม่เห็นงาน recall ของคุณ",
              "ข้อความที่วางขึ้นต้นด้วยบรรทัดว่างหนึ่งบรรทัด เพื่อเว้นจากเนื้อหาเดิมของไฟล์"]), lf=1.25, rf=1))
    k1(8)
    add(lab("commit เอกสารของเพื่อน แล้วกลับมาที่ main: ตอนนี้มีสอง branch ที่แยกจากจุดเดียวกัน", [
        cmd(cb(L[8], "bash", 1)), lb("ผลที่ต้องได้"), out(cb(L[8], "text"), hl=["docs/data-columns 3023e05"]),
        p("ตอนนี้มีสอง branch ที่แยกจาก `main` จุดเดียวกัน และแต่ละ branch มี commit ของตัวเอง")],
        svgbox(D.g_3way(1)), lf=0.9, rf=1.1))
    k1(9)
    add(lab("รวมงานของสองคน: ครั้งแรกเป็น Fast-forward ครั้งที่สองได้ merge commit", [
        cmd(cb(L[9], "bash")), out(cb(L[9], "text", 0), hl=["Fast-forward"]), out(cb(L[9], "text", 1), hl=["Merge made"]),
        p("ครั้งที่สองเป็น fast-forward ไม่ได้ เพราะ `main` เลื่อนไปแล้ว Git จึงสร้าง merge commit สองฝั่งแก้คนละไฟล์ จึงไม่มี conflict"),
        p("`--no-edit` บอก Git ให้ใช้ข้อความ merge ที่ตั้งให้อัตโนมัติ ถ้าไม่ใส่ Git จะเปิดโปรแกรมแก้ข้อความขึ้นมา")],
        gif(A + "lab1-f-three-way.gif", "ภาพเคลื่อนไหวจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 9 และ 10"), lf=1, rf=1.05))
    k1(10)
    add(lab("git log --graph แสดงเส้นที่แยกเป็นสองทางแล้วรวมกัน จากนั้นลบ branch และ push", [
        cmd(cb(L[10], "bash")), out(cb(L[10], "text"), hl=["37100a4", "b37feed"], cls="sm"),
        p("`git push` ส่ง 4 commit ใหม่ขึ้น GitHub ต้องจบด้วยบรรทัดรูปแบบ `f1f4b8a..37100a4  main -> main`")],
        svgbox(D.g_3way(4)) + cap("เส้นแยกออกเป็นสองทางที่ `b37feed` แล้วกลับมารวมที่ merge commit `37100a4`"), lf=1.25, rf=1))
    CTX["kicker"] = "LAB 1 · ถ้าไม่ได้ผลตามนี้"
    add(E.tbl("อาการที่พบบ่อยของ LAB 1 มี 5 แบบ", tb(L[10], "อาการ"), tag=""))

    # ============================================================ LAB 2
    L = lab_steps(2)
    title, ps = lab_head(2)
    CTX.update(kicker="", group="LAB 2 · แก้ conflict และตรวจงานด้วย pull request")
    add(art(E.divider("LAB 2", title, small="LAB 2 จาก 2", sub_html="".join(p(x) for x in ps[:3])
                      + "<p>ขั้นที่ 1–6, 9 และ 11 ทำใน Terminal ของ JupyterLab · ขั้นที่ 7, 8 และ 10 ทำในเบราว์เซอร์ที่ github.com</p>")))

    def k2(n, where=TERM):
        CTX["kicker"] = "LAB 2 · ขั้นที่ %d จาก 11 · %s" % (n, where)

    k2(1)
    add(lab("สถานการณ์ ก: เพื่อนลอง test_size=0.3 บน branch exp/test-size-30", [
        cmd(cb(L[1], "bash", 0)),
        p("เปิด `train.py` เปลี่ยน `test_size=0.2` เป็น `test_size=0.3` แล้วกด `Ctrl+S`"),
        cmd(cb(L[1], "bash", 1)), lb("ผลที่ต้องได้"), out(cb(L[1], "text"))],
        svgbox(D.g_step1()) + cap("commit `73f155c` อยู่บน `exp/test-size-30` เท่านั้น"), lf=0.9, rf=1.1))
    k2(2)
    add(lab("สถานการณ์ ก: ทีมตกลงใช้ test_size=0.25 บน main", [
        cmd(cb(L[2], "bash", 0)),
        p("เปิด `train.py` (ตอนนี้กลับเป็น `test_size=0.2`) เปลี่ยนเป็น `test_size=0.25` แล้วกด `Ctrl+S`"),
        cmd(cb(L[2], "bash", 1)), lb("ผลที่ต้องได้"), out(cb(L[2], "text")),
        p("สอง branch แก้บรรทัดเดียวกันของ `train.py` เป็นคนละค่า และ `result.txt` ของสองฝั่งก็ต่างกัน")],
        svgbox(D.g_conflict(2)), lf=1.2, rf=1))
    k2(3)
    add(lab("merge แล้ว Git แจ้ง CONFLICT ในสองไฟล์ และหยุดรอให้เราตัดสิน", [
        cmd(cb(L[3], "bash", 0)), out(cb(L[3], "text", 0), hl=["CONFLICT"]), out(cb(L[3], "text", 1), hl=["both modified"]),
        p("conflict ไม่ใช่ความผิดพลาดของ Git แต่เป็นการแจ้งว่ามีเรื่องที่คนต้องตัดสิน ถ้าต้องการยกเลิกการ merge ทั้งหมด ใช้ `git merge --abort`")],
        gif(A + "lab2-a-conflict.gif", TG), lf=1.1, rf=1))
    add(lab("อ่านเครื่องหมาย conflict: บรรทัด 17 คือของ main และบรรทัด 19 คือของ exp/test-size-30", [
        cmd(cb(L[3], "bash", 1)), out(cb(L[3], "text", 2), hl=["<<<<<<<", "=======", ">>>>>>>"], cls="sm"),
        out(cb(L[3], "text", 3), hl=["<<<<<<<", "=======", ">>>>>>>"]),
        p("`result.txt` ขัดกันเฉพาะบรรทัด recall เพราะ accuracy ของสองฝั่งเท่ากันพอดี")],
        gif(A + "lab2-b-markers.gif", TG), lf=1.45, rf=1))
    k2(4, EDIT)
    CTX["kicker"] = "LAB 2 · ขั้นที่ 4 จาก 11 · แก้ไฟล์ใน JupyterLab"
    add(S("แก้ conflict ใน train.py ให้เหลือบรรทัด test_size=0.25 บรรทัดเดียว",
          '<div class="svgfull">%s</div>' % D.g_resolve() + steps([
              "เปิด `train.py` ลบ 4 บรรทัด คือบรรทัด `<<<<<<< HEAD`, บรรทัด `=======`, บรรทัดที่มี `test_size=0.3` และบรรทัด `>>>>>>> exp/test-size-30` ให้เหลือบรรทัด `test_size=0.25` บรรทัดเดียวตามที่ทีมตกลง แล้วกด `Ctrl+S` (เลขบรรทัดดูได้จากผลของ `grep -n` ในขั้นที่ 3)",
              "ไม่ต้องแก้ `result.txt` ด้วยมือ ให้รันโค้ดใหม่ ไฟล์จะถูกเขียนทับ"]), maxfs=1.1))
    k2(4)
    add(lab("รันใหม่ แล้ว git add และ git commit --no-edit เพื่อปิดการ merge", [
        cmd(cb(L[4], "bash")), out(cb(L[4], "text", 0)), out(cb(L[4], "text", 1), hl=["3e369df"]), out(cb(L[4], "text", 2), hl=["3e369df", "73f155c", "ed5424c"], cls="sm"),
        p("`git add` หลังแก้ไฟล์ คือการบอก Git ว่า conflict ของไฟล์นั้นแก้แล้ว ประวัติเก็บไว้ทั้งสองทาง จึงย้อนดูได้ว่าเคยมีคนลอง 0.3")],
        gif(A + "lab2-c-resolve.gif", TG), lf=1.15, rf=1))
    k2(5)
    add(lab("ลบ branch ที่รวมแล้ว และส่ง main ขึ้น GitHub", [
        cmd(cb(L[5], "bash")),
        p("`git push` ต้องจบด้วยบรรทัดรูปแบบ `37100a4..3e369df  main -> main`"),
        p("ตอนนี้ `main` บน GitHub มี merge commit `3e369df` ซึ่งใช้ `test_size=0.25` ตามที่ทีมตกลง")],
        svgbox(D.g_pushmain()), lf=0.8, rf=1.2))
    k2(6)
    add(lab("สถานการณ์ ข: เพื่อนสร้าง branch exp/oversample แล้วดึงไฟล์ที่คัดลอกแถวเร่งด่วน", top=[
        cmd(cb(L[6], "bash", 0)),
        '<p class="lead2">%s</p>' % md("ปิดแท็บ `train.py` แล้วดึงไฟล์ของเพื่อน [`train_v6_oversample_leak.py`](starter/train_v6_oversample_leak.py) มาแทนที่ `train.py`"),
        cmd(cb(L[6], "bash", 1))], left=[
        lb("ส่วนที่ต่างจากเดิมคือ"), py(cb(L[6], "python", 0), "sm"), py(cb(L[6], "python", 1), "sm"), py(cb(L[6], "python", 2), "sm")],
        right=side(["สลับไปเล่นบทเพื่อน เพื่อนอ่านเจอว่าข้อมูลไม่สมดุลแก้ได้ด้วยการเพิ่มจำนวนแถวของกลุ่มน้อย",
                    "`urgent_rows` คือแถวคำร้องเร่งด่วนทั้งหมด",
                    "`pd.concat` ต่อ `urgent_rows` เพิ่มอีก 3 ชุด ก่อนถึงบรรทัดที่แบ่ง train/test",
                    "เปลี่ยนโมเดลเป็น `RandomForestClassifier`"]), lf=1.35, rf=1))
    add(lab("รันแล้วได้ recall 0.991 เพื่อน commit และ push branch ขึ้น GitHub", [
        cmd(cb(L[6], "bash", 2)), lb("ผลของ `python train.py`"), out(cb(L[6], "text", 0), hl=["recall"]),
        lb("ผลของ `git push` มีบรรทัดรูปแบบนี้"), out(cb(L[6], "text", 1), hl=["new branch"], cls="sm"),
        p("recall 0.991 ดีกว่า `main` มาก เพื่อนจึงอยากรวมเข้า `main` ทันที")],
        svgbox(D.g_bars(2)), lf=1.5, rf=1))
    k2(7, WEB)
    add(shot("เปิด pull request จาก branch ที่เพิ่ง push: ภาพรวมของขั้นนี้", A + "lab2-d-open-pr.gif", [
        "เปิดหน้า repository บน GitHub แล้วกด **Compare & pull request**",
        "ตั้งชื่อ เขียนผลที่ได้และวิธีที่ใช้ แล้วกด **Create pull request**",
        "ได้ pull request หมายเลข 1 สถานะ **Open**",
        "ภาพเคลื่อนไหวนี้ประกอบจากภาพหน้าจอจริงของ GitHub 3 ภาพ กรอบแดงและแถบคำอธิบายเพิ่มเข้าไปภายหลัง"]))
    add(two("กด Compare & pull request แล้วตรวจว่าเป็น base: main ← compare: exp/oversample", A + "lab2-pr-01-banner.png", A + "lab2-pr-02-form.png", [
        "เปิดหน้า repository บน GitHub จะเห็นแถบสีเหลืองว่า `exp/oversample had recent pushes` กด **Compare & pull request**",
        "ตรวจว่าด้านบนเป็น `base: main` ← `compare: exp/oversample`",
        "ตั้งชื่อ เขียนผลที่ได้และวิธีที่ใช้ แล้วกด **Create pull request**"]))
    add(shot("ได้ pull request หมายเลข 1 สถานะ Open", A + "lab2-pr-03-created.png", [
        "ได้ pull request หมายเลข 1 สถานะ **Open**",
        "คำอธิบายที่ดีของ pull request ในงาน ML มี 2 อย่าง: ผลวัดก่อนและหลัง และวิธีที่ทำให้ได้ผลนั้น",
        "ในภาพ pull request ทดสอบมี 2 commit เพราะโค้ดกับไฟล์ผลถูกส่งแยกกัน ของผู้เรียนจะมี 1 commit"]))
    k2(8, WEB)
    add(shot("ตรวจโค้ดในแท็บ Files changed: ภาพรวมของขั้นนี้", A + "lab2-e-review.gif", [
        "สลับกลับมาเล่นบทของคุณ ซึ่งเป็นผู้ตรวจ",
        "คลิกแท็บ **Files changed** แล้วอ่านบรรทัดที่เปลี่ยน",
        "เขียนความเห็นที่บรรทัดที่คัดลอกแถว",
        "ความเห็นจะติดอยู่กับบรรทัดนั้น"]))
    add(shot("บรรทัด 11–12 คัดลอกแถวก่อนบรรทัด 16 ที่แบ่ง train/test นี่คือ data leakage", A + "lab2-pr-04-files.png", [
        "คลิกแท็บ **Files changed** บรรทัดพื้นแดงคือของเดิมที่ถูกลบ บรรทัดพื้นเขียวคือของใหม่",
        "อ่านลำดับของโค้ด: บรรทัด 11–12 คัดลอกแถวคำร้องเร่งด่วน และบรรทัด 16 จึงแบ่ง train/test",
        "แถวที่คัดลอกจึงกระจายไปอยู่ทั้งสองฝั่ง นี่คือ data leakage ตามหัวข้อ 2.3"]))
    add(two("เขียนความเห็นที่บรรทัด 12 แล้วกด Comment", A + "lab2-pr-05-comment.png", A + "lab2-pr-06-posted.png", [
        "ชี้เมาส์ที่บรรทัด 12 กดปุ่ม **+** สีน้ำเงินที่ขึ้นมา เขียนสิ่งที่พบ แล้วกด **Comment** (บางหน้าจอใช้ชื่อ **Add single comment**)",
        "อย่ากดปุ่มสีเขียว **Start a review** เพราะความเห็นจะค้างเป็น Pending ถ้าเผลอกด ให้กด **Submit review** ที่มุมขวาบนเพื่อส่ง",
        "pull request ยังไม่ถูกรวม `main` จึงยังปลอดภัย ถ้าไม่มีขั้นตรวจนี้ ทีมจะรายงาน recall 0.991 แล้วพบภายหลังว่าใช้งานจริงไม่ได้ผลแบบนั้น"]))
    k2(9)
    add(S("เพื่อนแก้บน branch เดิม: ดึงไฟล์ที่ใช้ class_weight=\"balanced\" แทนการคัดลอกแถว",
          '<p class="lead2">%s</p>' % md("ตรวจก่อนว่ายังอยู่บน `exp/oversample` แล้วดึงไฟล์ [`train_v7_balanced.py`](starter/train_v7_balanced.py) มาแทนที่ `train.py`")
          + cmd(cb(L[9], "bash", 0))
          + '<p class="lead2">%s</p>' % md("ไฟล์ใหม่นี้เหมือนรุ่นบน `main` ทุกบรรทัด ยกเว้นบรรทัดสร้างโมเดล")
          + py(cb(L[9], "python"))
          + '<div class="row3" style="--n:3">%s</div>' % steps([
              "สลับไปเล่นบทเพื่อน เพื่อนอ่านความเห็นแล้วเปลี่ยนวิธี",
              "`git branch` ต้องมี `*` อยู่หน้า `exp/oversample`",
              "ไม่คัดลอกแถว แต่ให้โมเดลให้น้ำหนักกับกลุ่มน้อยมากขึ้นด้วย `class_weight=\"balanced\"`"]), cls="mid", maxfs=1.05))
    add(lab("รันแล้วได้ recall 0.843 ที่เชื่อได้ แล้ว push บน branch เดิม", top=[cmd(cb(L[9], "bash", 1))], left=[
        lb("ผลของ `python train.py`"), out(cb(L[9], "text"), hl=["recall"]),
        p("recall 0.843 ต่ำกว่า 0.991 แต่เป็นตัวเลขที่เชื่อได้ และยังดีกว่า `main` ที่ได้ 0.627 อย่างชัดเจน accuracy ลดจาก 0.882 เป็น 0.854 ซึ่งเป็นราคาที่ทีมยอมจ่ายเพื่อไม่ให้คำร้องเร่งด่วนหลุด"),
        p("ไม่ต้องเปิด pull request ใหม่ commit ที่ push เพิ่มบน branch เดิมจะเข้าไปใน pull request เดิมเอง")],
        right=svgbox(D.g_bars(3)), lf=1.15, rf=1))
    k2(10, WEB)
    add(shot("merge pull request บน GitHub: ภาพรวมของขั้นนี้", A + "lab2-f-merge.gif", [
        "กลับไปที่หน้า pull request แท็บ **Conversation** แล้วกด **Merge pull request**",
        "กด **Confirm merge**",
        "เมื่อขึ้นข้อความว่า merge แล้ว กด **Delete branch**",
        "ภาพเคลื่อนไหวนี้ประกอบจากภาพหน้าจอจริงของ GitHub 3 ภาพ"]))
    add(two("ตรวจว่ามี commit ที่แก้แล้ว กด Merge pull request แล้วกด Confirm merge", A + "lab2-pr-07-updated.png", A + "lab2-pr-08-confirm.png", [
        "ในแท็บ **Conversation** จะเห็น commit ใหม่ต่อท้าย และข้อความ **No conflicts with base branch**",
        "กด **Merge pull request**",
        "กด **Confirm merge**"]))
    add(shot("เมื่อ merge สำเร็จ กด Delete branch เพื่อลบ exp/oversample บน GitHub", A + "lab2-pr-09-merged.png", [
        "รอจนขึ้น **Pull request successfully merged and closed**",
        "กด **Delete branch** เพื่อลบ `exp/oversample` บน GitHub",
        "`main` บน GitHub มี merge commit ของ pull request แล้ว"]))
    k2(11)
    add(lab("git pull ดึง merge commit จาก GitHub ลงมาที่เครื่อง", [
        p("การ merge เกิดบน GitHub เครื่องของเรายังไม่มี merge commit นั้น"),
        cmd(cb(L[11], "bash")),
        p("`git pull` ต้องขึ้นคำว่า `Fast-forward` และรายการไฟล์ `result.txt`, `train.py`"),
        lb("ผลของ `cat result.txt`"), out(cb(L[11], "text")),
        p("`main` ทั้งบน GitHub และในเครื่องเป็นรุ่นที่ผ่านการตรวจแล้ว")],
        svgbox(D.g_pull(2)), lf=0.85, rf=1.15))
    CTX["kicker"] = "LAB 2 · ถ้าไม่ได้ผลตามนี้"
    add(E.tbl("อาการที่พบบ่อยของ LAB 2 มี 6 แบบ", tb(L[11], "อาการ"), tag=""))

    # ============================================================ สรุป
    CTX.update(kicker="สรุปของสัปดาห์", group="สรุป")
    add(E.tbl("ปัญหาทั้ง 5 ข้อของสัปดาห์นี้ แก้ด้วย branch, merge และ pull request", table("สรุปของสัปดาห์", "ปัญหา"), tag=""))
    CTX["kicker"] = "สิ่งที่ต้องส่ง"
    add(dtop("สิ่งที่ต้องส่งมี 3 อย่าง: ลิงก์ pull request, ภาพ git log และคำตอบสั้น 2 ข้อ", D.g_pr(4), [
        "ลิงก์ pull request ที่ merge แล้ว",
        "ภาพหน้าจอผลของ `git log --oneline --graph -10` บน `main`",
        "คำตอบสั้น ๆ 2 ข้อ: (ก) ทำไม recall 0.991 จึงเชื่อไม่ได้ (ข) ถ้า `result.txt` เกิด conflict ควรทำอย่างไร"]))
    CTX.update(kicker="", group="สรุป")
    add(art(E.divider("จบ Week 03", "ถัดไป Week 04<br>ย้อนกลับเมื่อรุ่นที่ผิดเข้า main ไปแล้ว",
                      "<p>สัปดาห์นี้ pull request จับความผิดพลาดได้ก่อนเข้า <code>main</code></p>"
                      "<p>Week 04: เมื่อรุ่นที่ผิดหลุดเข้า <code>main</code> ไปแล้ว เราจะย้อนกลับอย่างไรโดยไม่ทำลายประวัติของทีม</p>"
                      '<p>รายละเอียดทุกขั้นตอน: <a href="README.md" target="_blank">README.md</a></p>')))
    return E.SL


if __name__ == "__main__":
    for st in (sys.stdout, sys.stderr):
        if hasattr(st, "reconfigure"):
            st.reconfigure(encoding="utf-8", errors="replace")
    E.write(build(), out=OUT, title=TITLE)
    if "--linked" not in sys.argv:      # ค่าเริ่มต้น = ไฟล์เดียวจบ · ใส่ --linked เพื่ออ้างภาพจาก assets/ (ไฟล์เล็ก ใช้ตอนตรวจ)
        embed_assets(os.path.join(E.ROOT, OUT))

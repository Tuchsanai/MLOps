#!/usr/bin/env python3
"""แผนภาพ SVG และ widget ของสไลด์ Week 04 (เขียนด้วยโค้ดทั้งหมด ไม่ใช้ภาพจาก image gen)

ภาษาภาพเดียวกับสไลด์ Week 02 เพื่อให้เด็ค Git ทั้ง 3 สัปดาห์อ่านเป็นชุดเดียวกัน
  Working directory = ส้ม · Staging area = เขียวน้ำทะเล · Repository = กรมท่า · GitHub (remote) = ม่วง
  ไฟล์ = กล่องขาวตัวอักษร mono (แดง = ยังไม่ได้ stage · เขียว = stage แล้ว · เทา = ไม่มีอะไรค้าง)
  commit = แคปซูลกรมท่าที่มีรหัส 7 ตัว (แดง = commit ที่ผิด · เขียว = commit ที่ย้อน · เส้นประแดง = ถูกถอดออกจากประวัติ)
  ป้าย main = เขียว · origin/main = แดง · HEAD = เขียวน้ำทะเล · tag v1.0 = น้ำตาลทอง
ตัวเลขและรหัส commit ทุกตัวคัดจาก README.md ของ Week 04
"""
import html
import random
import re

INK, MUT, LINE, FAINT = "#1c2533", "#5b6b80", "#c4d1da", "#b8c4d0"
WD, WDS = "#b4530a", "#fff4e6"
ST, STS = "#0b7f7c", "#e2f5f4"
RP, RPS = "#12305e", "#e9eef7"
GH, GHS = "#5b3fa6", "#f1ecfa"
GREEN, RED, ORANGE = "#15803d", "#c92a2a", "#e87f1c"
COMB = re.compile("[ัิ-ฺ็-๎]")


def esc(s):
    return html.escape(str(s), quote=False)


def vis(s):
    return len(COMB.sub("", s))


def svg(w, h, body):
    return '<svg class="dg" viewBox="0 0 %d %d" role="img" preserveAspectRatio="xMidYMid meet">%s</svg>' % (w, h, body)


def t(x, y, s, size=20, a="start", fill=INK, w=400, mono=False, op=1, extra=""):
    return '<text x="%.1f" y="%.1f" font-size="%g" text-anchor="%s" fill="%s" font-weight="%d"%s%s%s>%s</text>' % (
        x, y, size, a, fill, w, ' class="m"' if mono else "", ' opacity="%g"' % op if op != 1 else "", extra, esc(s))


def rich(x, y, parts, size=20, a="start", fill=INK, w=400):
    """ข้อความที่ผสมตัวอักษรปกติกับ mono · parts = [(ข้อความ, เป็น mono หรือไม่)]"""
    sp = "".join('<tspan%s>%s</tspan>' % (' class="m" font-weight="600"' if m else "", esc(s)) for s, m in parts)
    return '<text x="%.1f" y="%.1f" font-size="%g" text-anchor="%s" fill="%s" font-weight="%d" xml:space="preserve">%s</text>' % (x, y, size, a, fill, w, sp)


def r(x, y, w, h, fill="#fff", stroke="none", rx=8, sw=2, dash="", op=1):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%g" fill="%s" stroke="%s" stroke-width="%g"%s%s/>' % (
        x, y, w, h, rx, fill, stroke, sw, ' stroke-dasharray="%s"' % dash if dash else "", ' opacity="%g"' % op if op != 1 else "")


def ln(x1, y1, x2, y2, color=MUT, sw=2, dash=""):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%g" stroke-linecap="round"%s/>' % (
        x1, y1, x2, y2, color, sw, ' stroke-dasharray="%s"' % dash if dash else "")


def _head(x, y, ux, uy, color, size):
    px, py = -uy, ux
    bx, by = x - ux * size, y - uy * size
    return '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>' % (
        x, y, bx + px * size * .55, by + py * size * .55, bx - px * size * .55, by - py * size * .55, color)


def arrow(x1, y1, x2, y2, color=MUT, sw=3, dash="", size=14):
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5 or 1
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    return ln(x1, y1, x2 - ux * size * .8, y2 - uy * size * .8, color, sw, dash) + _head(x2, y2, ux, uy, color, size)


def curve(x1, y1, x2, y2, cx, cy, color=MUT, sw=3, size=14):
    d = ((x2 - cx) ** 2 + (y2 - cy) ** 2) ** .5 or 1
    ux, uy = (x2 - cx) / d, (y2 - cy) / d
    return ('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round"/>'
            % (x1, y1, cx, cy, x2 - ux * size * .7, y2 - uy * size * .7, color, sw)) + _head(x2, y2, ux, uy, color, size)


def num(cx, cy, n, color=ST, rad=17):
    return ('<circle cx="%.1f" cy="%.1f" r="%g" fill="%s"/>' % (cx, cy, rad, color)
            + t(cx, cy + rad * .38, n, rad * 1.1, "middle", "#fff", 700))


def cross(cx, cy, rad=20):
    k = rad * .42
    return ('<circle cx="%.1f" cy="%.1f" r="%g" fill="%s"/>' % (cx, cy, rad, RED)
            + ln(cx - k, cy - k, cx + k, cy + k, "#fff", 4) + ln(cx - k, cy + k, cx + k, cy - k, "#fff", 4))


def tick(cx, cy, rad=20):
    return ('<circle cx="%.1f" cy="%.1f" r="%g" fill="%s"/>' % (cx, cy, rad, GREEN)
            + '<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            % (cx - rad * .45, cy, cx - rad * .1, cy + rad * .35, cx + rad * .48, cy - rad * .35))


# ------------------------------------------------------------------ ชิ้นส่วนร่วม
CHIP = {"": ("#fff", MUT, INK, ""), "untracked": ("#fff", RED, RED, "untracked"), "modified": ("#fff", RED, RED, "modified"),
        "new": ("#fff", GREEN, GREEN, "new file"), "staged": ("#fff", GREEN, GREEN, "modified"),
        "idle": ("#f4f6f8", "#a9b5c2", "#6b7a8c", ""), "ignored": ("#f4f6f8", "#a9b5c2", "#8b99a8", "ignored"),
        "gone": ("none", "#a9b5c2", "#a9b5c2", "")}


def chip(x, y, name, kind="", w=230, h=44, state=True, fs=19):
    fill, stroke, ink, st = CHIP[kind]
    dash = "5 4" if kind in ("ignored", "gone") else ""
    o = r(x, y, w, h, fill, stroke, 6, 2, dash)
    o += '<path d="M%.1f %.1f h8 l5 5 v12 h-13 z" fill="none" stroke="%s" stroke-width="1.6"/>' % (x + 10, y + h / 2 - 8.5, ink)
    o += t(x + 31, y + h / 2 + fs * .35, name, fs, fill=ink, w=600, mono=True)
    if state and st and 31 + len(name) * fs * .61 + len(st) * 8.6 + 16 <= w:
        o += t(x + w - 9, y + h / 2 + 5, st, 14, "end", ink, 500, True)
    return o


def cm(x, y, h_, kind="", w=130, h=48, fs=19):
    """commit · kind: "" ปกติ · "new" เพิ่งสร้าง (ขอบส้ม) · "ahead" ยังไม่ได้ push (พื้นส้ม) · "ghost" ยังไม่มี · "lost" หายไป"""
    if kind == "ghost":
        return r(x, y, w, h, "none", FAINT, h / 2, 2, "6 5")
    if kind == "lost":
        return r(x, y, w, h, "#fff", RED, h / 2, 2.5, "6 5") + t(x + w / 2, y + h / 2 + fs * .35, h_, fs, "middle", RED, 700, True)
    fill = "#b4530a" if kind == "ahead" else RP
    o = r(x, y, w, h, fill, ORANGE if kind == "new" else "none", h / 2, 5 if kind == "new" else 0)
    return o + t(x + w / 2, y + h / 2 + fs * .35, h_, fs, "middle", "#fff", 700, True)


def tag(cx, y, text, color, pointer=True, fs=16):
    w = len(text) * fs * .62 + 16
    o = r(cx - w / 2, y, w, 26, color, "none", 4)
    if pointer:
        o += '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>' % (cx - 6, y + 25, cx + 6, y + 25, cx, y + 33, color)
    return o + t(cx, y + 13 + fs * .36, text, fs, "middle", "#fff", 700, True)


def panel(x, y, w, h, title, sub, color, soft, dash="", fs=21):
    return (r(x, y, w, h, soft, color, 12, 2.5, dash) + t(x + 16, y + 13 + fs, title, fs, fill=color, w=700, mono=True)
            + (t(x + 16, y + 39 + fs, sub, 17, fill=MUT) if sub else ""))


def sterm(x, y, w, lines, title="", size=16):
    """เทอร์มินัลขนาดเล็กใน SVG · lines = [ข้อความ หรือ (ข้อความ, สี)]"""
    h = 20 + len(lines) * size * 1.5 + (26 if title else 0)
    o = r(x, y, w, h, "#0e1a2b", "none", 8)
    yy = y + 14
    if title:
        o += t(x + 14, yy + 12, title, 13, fill="#8ea3c4", w=600)
        yy += 26
    for k, l in enumerate(lines):
        s, c = l if isinstance(l, tuple) else (l, "#dbe7ff")
        o += t(x + 14, yy + size + k * size * 1.5, s, size, fill=c, mono=True, extra=' xml:space="preserve"')
    return o



WCSS_BASE = r"""
.svgbox{flex:1.75 1 0;min-width:0;min-height:0;display:flex;align-items:center;justify-content:center}
.svgbox svg,.svgfull svg{width:100%;height:100%;display:block}
.svgfull{flex:1 1 0;min-height:0;display:flex}
.dg text{font-family:var(--font)}.dg .m{font-family:var(--mono);font-variant-ligatures:none}
.wg,.wg *{font-variant-ligatures:none}
.wg{flex:1 1 0;min-height:0;display:flex;gap:28px;align-items:stretch}
.wg .wl{flex:1.55 1 0;min-width:0;min-height:0;display:flex;flex-direction:column;gap:.55em}
.wg .wr{flex:1 1 0;min-width:0;min-height:0;display:flex;flex-direction:column;gap:.45em}
.wbar{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.wbtn{font-family:var(--mono);font-size:.8em;font-weight:600;background:#12305e;color:#fff;border:2px solid #12305e;border-radius:6px;padding:.42em .85em;cursor:pointer;line-height:1.3}
.wbtn:hover:not(:disabled){background:#0f8f8c;border-color:#0f8f8c}
.wbtn:disabled{opacity:.3;cursor:not-allowed}
.wbtn.alt{background:#fff;color:#12305e;border-color:#9fb0c2;font-family:var(--font)}
.wbtn.alt:hover:not(:disabled){background:#e9eef7;border-color:#12305e}
.wbtn.bad{background:#c92a2a;border-color:#c92a2a;font-family:var(--font)}
.wbtn.on{background:#15803d;border-color:#15803d;color:#fff}
.wbtn.th{font-family:var(--font)}.wbtn.th span{font-family:var(--mono)}
.whint,.wmsg{font-size:.8em;color:#5b6b80;line-height:1.45;min-height:1.45em}
.wmsg b{color:#12305e}.wmsg code{font-size:.9em}
.lbl2{font-size:.74em;font-weight:700;color:#12305e;font-family:var(--mono)}
.lbl2 span{font-family:var(--font);font-weight:500;color:#5b6b80;margin-left:.6em}
.term{margin:0;flex:1 1 0;min-height:0;background:#0e1a2b;color:#dbe7ff;font-family:var(--mono);font-size:.62em;line-height:1.55;white-space:pre-wrap;overflow-wrap:anywhere;padding:.8em 1em;tab-size:8;overflow:hidden}
#w-areas .wl{flex:1.25 1 0}#w-areas .wr{flex:1.15 1 0}#w-areas .term{font-size:.53em}#w-areas .wbtn{font-size:.72em}
#w-run .wl{flex:1.25 1 0}
.term .g{color:#86e3ae}.term .r{color:#ff9b9b}.term .y{color:#ffd28a}.term .c{color:#8fd3ff}.term .d{color:#8ea3c4}
.areas{flex:1 1 0;min-height:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.area{min-height:0;border:2.5px solid var(--c);background:var(--s);border-radius:12px;display:flex;flex-direction:column;overflow:hidden}
.area h5{margin:0;padding:.45em .7em .2em;font:700 .78em var(--mono);color:var(--c)}
.area .slot{flex:1;display:flex;flex-direction:column;gap:8px;padding:.4em .6em .6em}
.area.wd{--c:#b4530a;--s:#fff4e6}.area.st{--c:#0b7f7c;--s:#e2f5f4}.area.rp{--c:#12305e;--s:#e9eef7}
.area.keep{--c:#15803d;--s:#eef9f1}.area.skip{--c:#b4530a;--s:#fff4e6}.area.ban{--c:#c92a2a;--s:#fdf1f1}
.area.keep h5,.area.skip h5,.area.ban h5{font-family:var(--font);font-size:.86em}
.fchip{font:600 .74em var(--mono);background:#fff;border:2px solid #5b6b80;color:#1c2533;border-radius:6px;padding:.32em .6em;display:flex;justify-content:space-between;gap:.5em}
.fchip small{font-weight:500;font-size:.82em}
.fchip.red{border-color:#c92a2a;color:#c92a2a}.fchip.green{border-color:#15803d;color:#15803d}
.fchip.idle{border-color:#a9b5c2;color:#6b7a8c;background:#f4f6f8}
.cpill{align-self:flex-start;font:700 .74em var(--mono);background:#12305e;color:#fff;border-radius:999px;padding:.3em .9em;border:3px solid #12305e}
.cpill.new{border-color:#e87f1c}.cpill.ahead{background:#b4530a;border-color:#b4530a}
.chainbox{flex:1 1 0;min-height:0;display:flex;flex-direction:column;justify-content:center;gap:1.1em}
.chainx{display:flex;align-items:flex-start;gap:0}
.cnode{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;gap:.4em;position:relative}
.cnode .cpill{align-self:center}
.cnode .msg{font-size:.6em;line-height:1.35;color:#5b6b80;text-align:center;padding:0 .4em}
.cnode+.cnode::before{content:"";position:absolute;left:-9%;top:2.55em;width:18%;border-top:3px solid #12305e}
.cnode .ptag{font:700 .62em var(--mono);color:#fff;background:#15803d;border-radius:4px;padding:.1em .5em;visibility:hidden}
.cnode.head .ptag{visibility:visible}
.cnode.empty .cpill{background:none;border:2px dashed #b8c4d0;color:transparent}
.cnode.empty+.cnode.empty::before,.cnode.empty::before{border-top-color:#b8c4d0!important;border-top-style:dashed!important}
.axis{display:flex;align-items:center;gap:12px;font-size:.74em;font-weight:600;color:#5b6b80}
.axis i{flex:1;border-top:2px solid #8b99a8}
.site{flex:1 1 0;min-height:0;border:2.5px solid var(--c);background:var(--s);border-radius:12px;padding:.4em .7em .6em;display:flex;flex-direction:column;gap:.3em}
.site h5{margin:0;font:700 .78em var(--mono);color:var(--c)}.site h5 span{font-weight:500;color:#5b6b80;margin-left:.6em}
.site.gh{--c:#5b3fa6;--s:#f1ecfa}.site.lo{--c:#12305e;--s:#e9eef7}
.site.dead{--c:#c92a2a;--s:#fdf1f1;border-style:dashed}
.site .rowx{flex:1;display:flex;align-items:flex-end;gap:14px;padding-bottom:.2em}
.site .gone{align-self:center;margin:auto;font-size:.86em;font-weight:600;color:#c92a2a}
.cstack{display:flex;flex-direction:column;align-items:center;gap:3px}
.cstack .ptag{font:700 .58em var(--mono);color:#fff;border-radius:4px;padding:.08em .45em}
.cstack .ptag.m{background:#15803d}.cstack .ptag.o{background:#c92a2a}
.codeline{font-size:.66em!important;padding:.7em 1em!important;white-space:pre-wrap}
.codeline .seed{display:none;color:#86e3ae;font-weight:700}
.codeline.on .seed{display:inline}
.plot{flex:1 1 0;min-height:0;display:flex}.plot svg{width:100%;height:100%}
.ask{display:flex;flex-direction:column;gap:.3em;align-items:flex-start}
.ask .q{font-size:.9em;color:#5b6b80;font-weight:600}
.ask .cur{font:700 1.9em var(--mono);color:#12305e;border:3px solid #12305e;border-radius:10px;padding:.15em .6em;background:#fff}
#w-sort .wl{justify-content:center;flex:1 1 0}#w-sort .wr{flex:1.35 1 0}
#w-sort .wmsg{font-size:.9em;min-height:4.5em}
#w-sort .wmsg .okx{color:#15803d;font-weight:700}#w-sort .wmsg .nox{color:#c92a2a;font-weight:700}
#w-run .term{flex:1 1 0}
"""


# ====================================================================== Week 04
# commit ของสัปดาห์นี้ (รหัสและข้อความคัดจาก README.md ของ Week 04)
COMMITS = [("af1c8f3", "Initial commit"),
           ("f1f4b8a", "Put days_late back: accuracy returns to 0.880"),
           ("4cd0187", "Remove leakage: use class_weight balanced instead of oversampling"),
           ("2a40b16", "Merge pull request #1 from student/exp/oversample"),
           ("640d4e0", "wip"),
           ("90d304a", "Try DecisionTree without depth limit"),
           ("c64a626", "Add refund_approved as a feature"),
           ("ee9586f", 'Revert "Add refund_approved as a feature"')]
AF, F1, C4, MG, WIP, TREE, BAD, REV = [c[0] for c in COMMITS]
HEADC, TAGC = "#0b7f7c", "#8a5a00"
M, OM, HD, TG = ("main", GREEN), ("origin/main", RED), ("HEAD", HEADC), ("v1.0", TAGC)
OR2 = "#b35c0a"


def chip(x, y, name, kind="", w=230, h=44, state=True, fs=19, label=None):
    """ไฟล์ · label = ข้อความสถานะที่ใช้แทนค่าเริ่มต้นของชนิดนั้น"""
    fill, stroke, ink, st = CHIP[kind]
    if label is not None:
        st = label
    dash = "5 4" if kind in ("ignored", "gone") else ""
    fs = min(fs, (w - 44) / (len(name) * .61))
    o = r(x, y, w, h, fill, stroke, 6, 2, dash)
    o += '<path d="M%.1f %.1f h8 l5 5 v12 h-13 z" fill="none" stroke="%s" stroke-width="1.6"/>' % (x + 10, y + h / 2 - 8.5, ink)
    o += t(x + 31, y + h / 2 + fs * .35, name, fs, fill=ink, w=600, mono=True)
    if state and st and 31 + len(name) * fs * .61 + vis(st) * 8.8 + 16 <= w:
        o += t(x + w - 9, y + h / 2 + 5, st, 14, "end", ink, 500, True)
    return o


def cm(x, y, h_, kind="", w=130, h=48, fs=19):
    """commit · "" ปกติ · "new" วงส้ม (จุดที่กำลังพูดถึง) · "ahead" ยังไม่ได้ push · "bad" commit ที่ผิด · "fix" commit ที่ย้อน
    "ghost" ยังไม่มี · "lost" ถูกถอดออกจากประวัติ"""
    if kind == "ghost":
        return r(x, y, w, h, "none", FAINT, h / 2, 2, "6 5") + (t(x + w / 2, y + h / 2 + fs * .32, h_, fs - 3, "middle", "#8b99a8", 600) if h_ else "")
    if kind == "lost":
        return r(x, y, w, h, "#fff", RED, h / 2, 2.5, "6 5") + t(x + w / 2, y + h / 2 + fs * .35, h_, fs, "middle", RED, 700, True)
    fill = {"ahead": "#b4530a", "bad": RED, "fix": GREEN}.get(kind, RP)
    o = r(x, y, w, h, fill, ORANGE if kind == "new" else "none", h / 2, 5 if kind == "new" else 0)
    return o + t(x + w / 2, y + h / 2 + fs * .35, h_, fs, "middle", "#fff", 700, True)


def gtag(cx, y, text, color, fs=16):
    """ป้ายเส้นประ = ตำแหน่งเดิมของป้ายก่อนถูกย้าย"""
    w = len(text) * fs * .62 + 16
    return r(cx - w / 2, y, w, 26, "#fff", color, 4, 2, "5 4") + t(cx, y + 13 + fs * .36, text, fs, "middle", color, 700, True)


def chain(items, tags=None, x0=40, y=200, pw=136, step=170, dots=(), subs=None, fs=19, sfs=15):
    """สายของ commit เรียงจากเก่าทางซ้ายไปใหม่ทางขวา · items = [(รหัส, ชนิด)] · tags = {ลำดับ: [(ป้าย, สี)]} ล่างขึ้นบน
    dots = ลำดับที่เส้นเชื่อมจากตัวก่อนหน้าเป็นจุดไข่ปลา (มี commit อื่นคั่น) · subs = {ลำดับ: [บรรทัดใต้ commit]}"""
    o = ""
    for k, (h_, kind) in enumerate(items):
        x = x0 + k * step
        if k:
            a, b = x - (step - pw) + 6, x - 6
            if k in dots:
                o += ln(a + 4, y + 24, b - 4, y + 24, MUT, 5, "0.1 13")
            else:
                o += ln(a, y + 24, b, y + 24, RED if kind == "lost" else FAINT if kind == "ghost" else RP, 3, "6 5" if kind in ("lost", "ghost") else "")
        o += cm(x, y, h_, kind, pw, 48, fs)
        for j, (txt, col) in enumerate((tags or {}).get(k, [])):
            o += tag(x + pw / 2, y - 36 - j * 35, txt, col, True)
        for i, line in enumerate((subs or {}).get(k, [])):
            s, col = line if isinstance(line, tuple) else (line, MUT)
            o += t(x + pw / 2, y + 72 + i * 22, s, sfs, "middle", col, 600)
    return o


def mini(items, tags=None, dots=(), subs=None, pw=124, tagrows=2, sfs=16):
    """สาย commit ฉบับแคบ (กว้าง 640) สำหรับวางข้างผลจากเทอร์มินัลในหน้า LAB"""
    n = len(items)
    step = min((640 - 40 - pw) / max(n - 1, 1), 230)
    x0 = (640 - (pw + step * (n - 1))) / 2
    y = 22 + tagrows * 35
    nsub = max([len(v) for v in (subs or {}).values()] + [0])
    return svg(640, y + 48 + (14 + nsub * 22 if nsub else 0) + 14, chain(items, tags, x0, y, pw, step, dots, subs, 17, sfs))


def parts(s):
    """ข้อความ Markdown ที่มี `โค้ด` -> [(ข้อความ, เป็น mono หรือไม่)]"""
    return [(seg, i % 2 == 1) for i, seg in enumerate(s.replace("**", "").split("`")) if seg]


def cmdbox(x, y, w, text, h=58, fs=20, on=False, col="#ffd28a"):
    return r(x, y, w, h, "#0e1a2b", ORANGE if on else "none", 8, 4 if on else 0) + t(x + w / 2, y + h / 2 + fs * .35, text, fs, "middle", col, 700, True)


# ------------------------------------------------------------------ (a) งานอยู่ได้ 4 จุด และคำสั่งย้อนของแต่ละจุด
PLACES = [("Working directory", "ไฟล์ที่เรากำลังแก้", WD, WDS, "แก้ไฟล์แล้ว ยังไม่ได้ add", "git restore <ไฟล์>", ["ไม่เกี่ยวกับประวัติ"]),
          ("Staging area", "ไฟล์ที่เลือกแล้วว่าจะเก็บ", ST, STS, "add ไปแล้ว ยังไม่ได้ commit", "git restore --staged <ไฟล์>", ["ไม่เกี่ยวกับประวัติ"]),
          ("Repository ในเครื่อง", "ประวัติ commit ในเครื่องของเรา", RP, RPS, "commit แล้ว ยังไม่ได้ push", "git reset", ["commit ถูกถอดออกจากประวัติ"]),
          ("GitHub", "repository ที่ทีมใช้ร่วมกัน", GH, GHS, "push ไปแล้ว", "git revert", ["ประวัติเดิมอยู่ครบ", "และมี commit ใหม่เพิ่ม"])]


def places(n=0):
    """n = จำนวนคำสั่งย้อนที่เปิดแล้ว (0 = แสดงเฉพาะ 4 จุดที่งานเดินผ่าน) · ตัวล่าสุดถูกเน้น"""
    PW, gap = 328, 34
    o = ""
    for i, (name, sub, c, soft, state, cmd_, hist) in enumerate(PLACES):
        x = 20 + i * (PW + gap)
        o += panel(x, 70, PW, 236, name, sub, c, soft)
        if i == 0:
            o += chip(x + 39, 160, "train.py", "modified", 250, 46, fs=21)
        elif i == 1:
            o += chip(x + 39, 160, "train.py", "staged", 250, 46, fs=21)
        else:
            o += cm(x + 89, 158, "commit", "", 150, 50, 21)
        o += t(x + PW / 2, 276, state, 22, "middle", c, 700)
        if i < 3:
            x1, x2 = x + PW / 2 + 30, x + PW + gap + PW / 2 - 30
            o += curve(x1, 62, x2, 62, (x1 + x2) / 2, 6, FAINT, 2.5, 13)
            o += t((x1 + x2) / 2, 28, ("git add", "git commit", "git push")[i], 19, "middle", "#8b99a8", 700, True)
        cur = i == n - 1
        if i < n:
            o += arrow(x + PW / 2, 314, x + PW / 2, 360, ORANGE if cur else MUT, 5 if cur else 3)
            o += cmdbox(x, 366, PW, cmd_, 70, 19.5, cur)
            o += t(x + PW / 2, 478, "ประวัติเปลี่ยนไหม", 16, "middle", MUT, 600)
            for j, l in enumerate(hist):
                o += t(x + PW / 2, 512 + j * 30, l, 22, "middle", INK, 600)
        else:
            o += r(x, 366, PW, 70, "none", FAINT, 8, 2, "7 6")
    return svg(1456, 600, o)


# ------------------------------------------------------------------ (b) พื้นที่ 3 ส่วน พร้อมลูกศรย้อนกลับ
ANAMES = [("Working directory", "ไฟล์ที่เรากำลังแก้", WD, WDS), ("Staging area", "รุ่นที่ Git จำไว้", ST, STS),
          ("Repository", "ประวัติ commit", RP, RPS)]


def areas(wd=(), st=(), repo=(), back="", small=False, same=False, two=False):
    """wd, st = [(ชื่อไฟล์, ชนิด, ป้ายใต้ไฟล์)] · repo = [(รหัส, หมายเหตุ, ชนิด)] ใหม่สุดอยู่บน
    back = ข้อความคำสั่งของลูกศรย้อนจาก Staging area กลับ Working directory (วาดใต้กล่อง สีส้ม)
    small=True = ฉบับแคบสำหรับหน้า LAB · same=True = เครื่องหมายเท่ากับระหว่างสองช่องแรก · two=True = ไม่วาดช่อง Repository"""
    if small:
        W, gap, PY, top, pad, fs, ch, stepy, tfs = 640, 12, 50, 52, 9, 16, 38, 46, 16
    else:
        W, gap, PY, top, pad, fs, ch, stepy, tfs = 900, 25, 80, 92, 18, 19, 44, 56, 21
    ncol = 2 if two else 3
    labeled = any(isinstance(it, tuple) and len(it) > 2 for it in list(wd) + list(st))
    if labeled:
        stepy += 30
    rows = max(len(wd), len(st), 2)
    PH = top + rows * stepy + (10 if small else 16)
    PW = (W - 40 - (ncol - 1) * gap) / ncol
    X = [20 + i * (PW + gap) for i in range(ncol)]
    o = "".join(panel(X[i], PY, PW, PH, n, "" if small else s, c, soft, fs=tfs) for i, (n, s, c, soft) in enumerate(ANAMES[:ncol]))
    for i, label in enumerate(("git add", "git commit")[:ncol - 1]):
        x1, x2 = X[i] + PW / 2 + 24, X[i + 1] + PW / 2 - 24
        o += curve(x1, PY - 8, x2, PY - 8, (x1 + x2) / 2, PY - (44 if small else 62), FAINT, 2.5, 13)
        o += t((x1 + x2) / 2, PY - (36 if small else 50), label, 15 if small else 18, "middle", "#8b99a8", 700, True)
    for i, items in enumerate((wd, st)):
        for k, it in enumerate(items):
            name, kind, lab_ = (list(it) + ["", None])[:3] if isinstance(it, tuple) else (it, "", None)
            y = PY + top + k * stepy
            o += chip(X[i] + pad, y, name, kind, PW - 2 * pad, ch, state=lab_ is None, fs=fs)
            if lab_:
                o += t(X[i] + pad + 4, y + ch + 21, lab_, 14 if small else 16, fill=CHIP[kind][2], w=600)
    pw = 112 if small else 130
    for k, it in enumerate(repo if not two else ()):
        h_, note, kind = (list(it) + ["", ""])[:3]
        y = PY + top + k * (stepy + 12)
        if k < len(repo) - 1:
            o += ln(X[2] + pad + pw / 2, y + ch, X[2] + pad + pw / 2, y + stepy + 12, RP, 3)
        o += cm(X[2] + pad, y, h_, kind, pw, ch + 2, 16 if small else 19)
        if note:
            o += t(X[2] + pad + 4, y + ch + 23, note, 13 if small else 16, fill=MUT, w=600)
    H = PY + PH + 14
    if back:
        x1, x2, yb = X[1] + PW / 2 - 20, X[0] + PW / 2 + 20, PY + PH + 10
        o += curve(x1, yb, x2, yb, (x1 + x2) / 2, yb + (50 if small else 70), ORANGE, 5, 16)
        o += t((x1 + x2) / 2, yb + (60 if small else 80), back, 17 if small else 22, "middle", OR2, 700, True)
        H += 70 if small else 92
    if same:
        o += t(X[0] + PW + gap / 2, PY + top + ch / 2 + 10, "=", 32, "middle", RED, 700)
    return svg(W, H, o)


# ------------------------------------------------------------------ (c) git checkout <commit>: HEAD ย้าย ป้าย main อยู่ที่เดิม
def checkout_dia(mode="main", ask=False):
    det = mode == "detached"
    items = [(AF, ""), (F1, "new" if det or ask else ""), (MG, "")]
    tags = {1: [HD], 2: [M]} if det else {2: [M, HD]}
    o = chain(items, tags, 70, 170, 150, 305, (1, 2), {1: ["รุ่นท้าย Week 02"], 2: ["รุ่นบน main"]}, 21, 16)
    if ask:
        o += r(310, 300, 280, 150, "#fff8ef", ORANGE, 12, 3) + ln(450, 264, 450, 300, ORANGE, 2.5, "5 5")
        o += t(450, 346, "รายงานไว้ว่าได้", 20, "middle", INK, 600) + t(450, 392, "accuracy = 0.880", 25, "middle", OR2, 700, True)
        o += t(450, 430, "จริงหรือไม่", 20, "middle", INK, 600)
        return svg(900, 480, o)
    k = 1 if det else 2
    cx = 70 + k * 305 + 75
    bx = min(max(cx - 190, 20), 500)
    o += ln(cx, 264, cx, 300, MUT, 2.5, "5 5") + r(bx, 300, 380, 178, WDS, WD, 12, 2.5)
    o += t(bx + 18, 334, "Working directory", 19, fill=WD, w=700, mono=True)
    o += chip(bx + 18, 350, "train.py", "idle", 344, 44, label="รุ่นของ " + (F1 if det else MG))
    o += t(bx + 18, 432, "$ python train.py", 17, fill=MUT, w=600, mono=True)
    o += t(bx + 18, 460, "accuracy = 0.880" if det else "accuracy = 0.854  recall = 0.843", 17, fill=RP, w=700, mono=True, extra=' xml:space="preserve"')
    if det:
        o += gtag(755, 64, "HEAD", HEADC) + curve(712, 70, 500, 128, 590, 40, ORANGE, 4, 15)
        o += t(450, 34, "detached HEAD", 22, "middle", OR2, 700, True)
    return svg(900, 500, o)


def checkout_vs():
    o = t(20, 72, "git checkout f1f4b8a", 21, fill=RP, w=700, mono=True) + t(20, 112, "ย้ายเฉพาะ HEAD", 22, fill=OR2, w=700)
    o += t(20, 144, "ป้าย main อยู่ที่เดิม", 20, fill=INK, w=600) + t(20, 174, "ไม่มี commit ใดออกจากประวัติ", 17, fill=MUT)
    o += chain([(F1, "new"), (MG, "")], {0: [HD], 1: [M]}, 380, 150, 150, 300, (1,), fs=21)
    o += gtag(755, 79, "HEAD", HEADC) + curve(712, 86, 500, 112, 600, 50, ORANGE, 4, 15)
    o += ln(20, 262, 880, 262, LINE, 2)
    o += t(20, 352, "git reset HEAD~1", 21, fill=RP, w=700, mono=True) + t(20, 392, "ย้ายป้าย main จริง", 22, fill=OR2, w=700)
    o += t(20, 424, "HEAD ตามป้าย main ไปด้วย", 20, fill=INK, w=600) + t(20, 454, "commit ที่ถูกข้ามออกจากประวัติของ branch", 17, fill=MUT)
    o += chain([(MG, "new"), (WIP, "lost")], {0: [M, HD]}, 380, 440, 150, 300, fs=21)
    o += gtag(755, 404, "main", GREEN) + curve(712, 410, 500, 398, 600, 350, ORANGE, 4, 15)
    return svg(900, 540, o)


# ------------------------------------------------------------------ (d) git reset --soft กับ --hard
def reset_dia(mode="before"):
    soft, hard = mode == "soft", mode == "hard"
    moved = soft or hard
    o = panel(20, 14, 860, 236, "Repository", "ประวัติของ branch main", RP, RPS)
    o += chain([(C4, ""), (MG, "new" if moved else ""), (WIP, "lost" if moved else "")], {1: [M, HD]} if moved else {2: [M, HD]},
               170, 158, 150, 240, subs={2: ['ข้อความ "wip"']}, fs=21)
    if moved:
        o += gtag(725, 122, "main", GREEN) + curve(686, 128, 540, 118, 610, 78, ORANGE, 4, 15)
        o += t(864, 50, "git reset --%s HEAD~1" % mode, 20, "end", OR2, 700, True)
    wdv = "เขียนทับเป็นรุ่นก่อน" if hard else "ไม่เปลี่ยน" if soft else ""
    stv = "ล้าง" if hard else "งานยังอยู่ พร้อม commit ใหม่" if soft else ""
    o += panel(20, 286, 418, 274, "Working directory", "", WD, WDS) + panel(462, 286, 418, 274, "Staging area", "", ST, STS)
    old = "รุ่นของ " + MG
    o += chip(38, 344, "train.py", "idle", 382, 46, label=old if hard else "รุ่น DecisionTree")
    o += chip(38, 402, "result.txt", "idle" if hard else "modified", 382, 46, label=old if hard else None)
    if soft:
        o += chip(480, 344, "train.py", "staged", 382, 46)
    else:
        o += r(480, 344, 382, 46, "none", FAINT, 6, 2, "6 5") + t(671, 374, "ว่าง", 18, "middle", "#8b99a8", 600)
    if moved:
        o += t(38, 530, wdv, 23, fill=WD, w=700) + t(480, 530, stv, 23, fill=ST, w=700)
    return svg(900, 575, o)


def reflog_dia(lines, mark=TREE):
    o = panel(20, 14, 860, 244, "Repository", "ประวัติของ branch main หลัง git reset --hard HEAD~1", RP, RPS)
    o += chain([(C4, ""), (MG, ""), (TREE, "lost")], {1: [M, HD]}, 170, 136, 150, 240,
               subs={2: [("ถอดออกจากประวัติแล้ว", RED), ("แต่ยังค้างอยู่ในเครื่อง", RED)]}, fs=21, sfs=16)
    rows = [("$ git reflog -4", "#ffd28a")] + [(l, "#ffd28a" if l.startswith(mark) else "#b6c4dc") for l in lines]
    o += sterm(20, 290, 860, rows, size=15.5)
    return svg(900, 290 + 20 + len(rows) * 15.5 * 1.5 + 10, o)


# ------------------------------------------------------------------ (e) git revert
def revert_dia(mode="before"):
    aft = mode == "after"
    items = [(MG, ""), (BAD, "bad"), (REV, "fix") if aft else ("", "ghost")]
    subs = {1: ["Add refund_approved", "as a feature"]}
    if aft:
        subs[2] = ['Revert "Add refund_approved', 'as a feature"']
    o = chain(items, {2: [M, OM]} if aft else {1: [M, OM]}, 55, 96, 160, 310, subs=subs, fs=21, sfs=16)
    boxes = [(135, '  … "is_vip"]', INK, "0.854", "0.843"), (445, '+ "refund_approved"', GREEN, "0.962", "0.951"), (755, '- "refund_approved"', RED, "0.854", "0.843")]
    for k, (cx, l1, col, acc, rec) in enumerate(boxes):
        if k == 2 and not aft:
            o += r(cx - 125, 236, 250, 170, "none", FAINT, 10, 2, "7 6")
            continue
        o += r(cx - 125, 236, 250, 170, "#fff", (RED if k == 1 else MUT), 10, 2.5 if k == 1 else 2)
        o += t(cx - 108, 268, "FEATURES ใน train.py", 15, fill=MUT, w=600)
        o += t(cx - 108, 300, l1, 17, fill=col, w=700, mono=True, extra=' xml:space="preserve"')
        o += ln(cx - 112, 318, cx + 112, 318, LINE, 1.5) + t(cx - 108, 346, "result.txt", 15, fill=MUT, w=600, mono=True)
        o += t(cx - 108, 372, "accuracy = " + acc, 17, fill=INK, w=600, mono=True) + t(cx - 108, 396, "recall = " + rec, 17, fill=INK, w=600, mono=True)
    if aft:
        o += curve(755, 414, 460, 414, 605, 478, ORANGE, 5, 16) + t(605, 492, "ทำตรงข้ามกับ c64a626", 21, "middle", OR2, 700)
    else:
        o += cross(555, 250, 17) + t(445, 440, "commit ที่ผิด และ push ไปแล้ว", 20, "middle", RED, 700)
    return svg(900, 510, o)


def revert_vs():
    o = t(20, 82, "git revert", 23, fill=RP, w=700, mono=True) + t(20, 122, "เพิ่ม commit ใหม่", 22, fill=OR2, w=700)
    o += t(20, 154, "ประวัติเดิมอยู่ครบ", 20, fill=INK, w=600) + t(20, 184, "ใช้กับ commit ที่ push ไปแล้ว", 17, fill=MUT)
    o += chain([(MG, ""), (BAD, "bad"), (REV, "fix")], {2: [M]}, 330, 110, 150, 200, fs=21, subs={1: [("ยังอยู่ในประวัติ", RED)], 2: [("commit ที่ย้อน", GREEN)]}, sfs=16)
    o += ln(20, 262, 880, 262, LINE, 2)
    o += t(20, 352, "git reset", 23, fill=RP, w=700, mono=True) + t(20, 392, "ถอด commit ออกจากประวัติ", 22, fill=OR2, w=700)
    o += t(20, 424, "ใช้ได้กับ commit ที่ยังไม่ได้ push", 20, fill=INK, w=600) + t(20, 454, "ห้ามใช้กับ commit ที่ push ไปแล้ว", 17, fill=RED, w=600)
    o += chain([(MG, ""), (BAD, "lost")], {0: [M]}, 330, 380, 150, 200, fs=21, subs={1: [("หายจากประวัติของเรา", RED)]}, sfs=16)
    return svg(900, 520, o)


def team_dia(mode="pushed", banner=None):
    """ประวัติของ 3 ที่: เครื่องเรา · GitHub · เครื่องเพื่อน · mode = "pushed" | "reset" | "revert" """
    cols = [("เครื่องเรา", "devtools (local)", RP, RPS), ("GitHub", "origin ที่ทีมใช้ร่วมกัน", GH, GHS), ("เครื่องเพื่อน", "ดึงรุ่นนี้ไปแล้ว", RP, RPS)]
    full = [(MG, ""), (BAD, "bad")] + ([(REV, "fix")] if mode == "revert" else [])
    o = ""
    for i, (name, sub, c, soft) in enumerate(cols):
        x = 20 + i * 297
        o += panel(x, 20, 266, 372, name, sub, c, soft)
        stack = [(MG, ""), (BAD, "lost")] if (mode == "reset" and i == 0) else full
        for k, (h_, kind) in enumerate(stack):
            y = 322 - k * 78
            if k:
                o += ln(x + 171, y + 48, x + 171, y + 78, RED if kind == "lost" else RP, 3, "6 5" if kind == "lost" else "")
            o += cm(x + 96, y, h_, kind, 150, 48, 20)
        top = 0 if (mode == "reset" and i == 0) else len(stack) - 1
        o += tag(x + 46, 322 - top * 78 + 11, "main", GREEN, False) + ln(x + 76, 322 - top * 78 + 24, x + 94, 322 - top * 78 + 24, GREEN, 3)
    text, col = {"pushed": ("commit ที่ push ไปแล้วเป็นของทีม", OR2), "reset": ("ประวัติของเราไม่ตรงกับของเพื่อน", RED),
                 "revert": ("ประวัติตรงกันทุกที่ และมี commit ที่ย้อน", GREEN)}[mode]
    o += r(130, 418, 640, 62, "#fff", col, 31, 3) + t(450, 458, banner or text, 23, "middle", col, 700)
    return svg(900, 496, o)


# ------------------------------------------------------------------ (f) git tag: ป้ายชื่อที่ไม่เลื่อน
def tag_dia(mode="now"):
    later = mode == "later"
    items = [(BAD, ""), (REV, ""), ("commit ใหม่", "new" if later else "ghost")]
    o = chain(items, {1: [TG], 2: [M]} if later else {1: [TG, M]}, 60, 170, 170, 305, fs=20,
              subs={1: ['Revert "Add refund_approved', 'as a feature"']}, sfs=16)
    if later:
        o += gtag(450, 99, "main", GREEN) + curve(490, 106, 700, 122, 600, 70, ORANGE, 4, 15)
        o += t(600, 52, "main เลื่อนตาม commit ใหม่", 20, "middle", OR2, 700)
        o += t(450, 296, "v1.0 อยู่ที่เดิม", 21, "middle", TAGC, 700)
    o += tag(80, 360, "v1.0", TAGC, False) + rich(128, 380, [("tag", True), (" ติดอยู่กับ commit เดิมตลอดไป", False)], 21, fill=INK, w=600)
    o += tag(80, 410, "main", GREEN, False) + rich(128, 430, [("branch", True), (" เลื่อนตาม commit ใหม่", False)], 21, fill=INK, w=600)
    return svg(900, 460, o)


def tag_push(mode=1):
    """mode 1 = หลัง git push ปกติ (GitHub ยังไม่มี tag) · mode 2 = หลัง git push origin v1.0"""
    o = panel(20, 14, 860, 220, "GitHub (remote)", "repository ที่ทีมใช้ร่วมกัน", GH, GHS)
    o += panel(20, 330, 860, 220, "devtools (local)", "repository ในเครื่องของเรา", RP, RPS)
    o += chain([(BAD, ""), (REV, "")], {1: [M, TG]} if mode == 2 else {1: [M]}, 420, 150, 150, 240, fs=20)
    o += chain([(BAD, ""), (REV, "")], {1: [M, TG]}, 420, 466, 150, 240, fs=20)
    if mode == 1:
        o += gtag(735, 79, "v1.0", FAINT) + t(735, 66, "ยังไม่มี tag", 17, "middle", RED, 700)
    o += arrow(300, 322, 300, 242, ORANGE, 6, size=20)
    o += t(322, 292, "git push origin v1.0" if mode == 2 else "git push", 22, fill=OR2, w=700, mono=True)
    return svg(900, 565, o)


# ------------------------------------------------------------------ (g) (h) กราฟแท่งแนวนอนของผลวัด (ค่าทุกตัวคัดจาก README.md)
TRAIN_C, TEST_C, REC_C = "#8fa6c7", RP, ST


def hbars(groups, n=None, gap=None, foot=""):
    """groups = [(ชื่อกลุ่ม, คำอธิบาย, [(ป้าย, ค่า, สี)])] · n = จำนวนกลุ่มที่เปิดแล้ว · gap = (ลำดับกลุ่ม, ค่าต่ำ, ค่าสูง, ข้อความ)
    แกนเริ่มที่ 0 ทุกกราฟ"""
    X0, X1 = 230, 790
    fx = lambda v: X0 + v * (X1 - X0)
    body, y = "", 26
    for gi, (name, sub, rows) in enumerate(groups):
        on = n is None or gi < n
        body += t(20, y + 24, name, 23, fill=RP if on else "#a9b5c2", w=700) + (t(20 + vis(name) * 13.2 + 16, y + 24, sub, 17, fill=MUT if on else "#a9b5c2") if sub else "")
        y += 44
        for lab_, v, col in rows:
            if on:
                body += r(X0, y, fx(v) - X0, 42, col, "none", 3) + t(fx(v) + 12, y + 31, "%.3f" % v, 26, fill=INK, w=700, mono=True)
            else:
                body += r(X0, y, fx(0.5) - X0, 42, "none", FAINT, 3, 2, "6 5")
            body += t(X0 - 12, y + 28, lab_, 17, "end", MUT if on else "#a9b5c2", 600)
            y += 54
        if gap and gap[0] == gi and on:
            a, b = fx(gap[1]), fx(gap[2])
            body += '<path d="M%.1f %.1f v14 h%.1f v-14" fill="none" stroke="%s" stroke-width="3"/>' % (a, y - 6, b - a, RED)
            body += t(b, y + 36, gap[3], 19, "end", RED, 700)
            y += 34
        y += 28
    grid = ""
    for g in range(6):
        v = g / 5
        grid += ln(fx(v), 60, fx(v), y - 10, "#e3e9ef", 1.5) + t(fx(v), y + 16, "%.1f" % v, 16, "middle", MUT, 500, True)
    if foot:
        body += t(X0, y + 50, foot, 17, fill=MUT, w=600)
    return svg(900, y + (64 if foot else 30), grid + body)


def overfit(n=2):
    return hbars([("LogisticRegression", "รุ่นบน main", [("ชุดเทรน", 0.857, TRAIN_C), ("ชุดทดสอบ", 0.854, TEST_C)]),
                  ("DecisionTree", "ไม่จำกัดความลึก", [("ชุดเทรน", 1.000, TRAIN_C), ("ชุดทดสอบ", 0.802, TEST_C)])],
                 n, gap=(1, 0.802, 1.000, "ช่องว่างระหว่าง 1.000 กับ 0.802"), foot="accuracy (แกนเริ่มที่ 0)")


def overfit_recall():
    return hbars([("LogisticRegression", "รุ่นบน main", [("accuracy", 0.854, TEST_C), ("recall", 0.843, REC_C)]),
                  ("DecisionTree", "ไม่จำกัดความลึก", [("accuracy", 0.802, TEST_C), ("recall", 0.578, REC_C)])],
                 foot="ผลบนชุดทดสอบ (แกนเริ่มที่ 0)")


def leak_bars():
    return hbars([("ไม่ใช้ refund_approved", "รุ่นบน main", [("accuracy", 0.854, TEST_C), ("recall", 0.843, REC_C)]),
                  ("ใช้ refund_approved เป็น feature", "", [("accuracy", 0.962, TEST_C), ("recall", 0.951, REC_C)])],
                 foot="ผลบนชุดทดสอบ (แกนเริ่มที่ 0)")


def leak(n=2):
    rows = [("ตอนเก็บข้อมูลย้อนหลัง", ["คำร้อง", "จัดว่าเร่งด่วน", "อนุมัติคืนเงิน"], "มีค่าครบทุกแถว", GREEN, "#eef9f1", ["", "รู้คำตอบแล้ว", "กรอกค่าหลังรู้คำตอบ"]),
            ("ตอนใช้งานจริง", ["คำร้องใหม่", "โมเดลต้องทำนาย", "?"], "ยังไม่มีค่า", RED, "#fdf1f1", ["", "ต้องทำนายตรงนี้", "ยังไม่เกิดขึ้น"])]
    o = t(760, 38, "refund_approved", 21, "middle", RP, 700, True)
    for k, (name, st_, val, col, soft, under) in enumerate(rows):
        y = 60 + k * 250
        on = k < n
        o += t(20, y + 28, name, 23, fill=OR2 if on else "#a9b5c2", w=700)
        for j, s in enumerate(st_):
            x = 20 + j * 205
            if j:
                o += arrow(x - 33, y + 92, x - 4, y + 92, MUT if on else FAINT, 3, size=11)
            if not on or s == "?":
                o += r(x, y + 50, 170, 84, "none", FAINT if not on else MUT, 10, 2, "7 6")
            else:
                o += r(x, y + 50, 170, 84, "#fff", ORANGE if (k == 1 and j == 1) else RP, 10, 4 if (k == 1 and j == 1) else 2.5)
            if on:
                o += t(x + 85, y + 100, s, 30 if s == "?" else 20, "middle", MUT if s == "?" else INK, 700)
                if under[j]:
                    o += t(x + 85, y + 162, under[j], 17, "middle", col if j == 2 else MUT, 700 if j == 2 else 500)
        if on:
            o += ln(604, y + 92, 636, y + 92, col, 2.5, "5 5") + r(640, y + 50, 240, 84, soft, col, 10, 3)
            o += (tick if k == 0 else cross)(674, y + 92, 17) + t(702, y + 100, val, 21, fill=col, w=700)
        else:
            o += r(640, y + 50, 240, 84, "none", FAINT, 10, 2, "7 6")
    return svg(900, 500, o)


# ------------------------------------------------------------------ ทฤษฎี MLOps: rollback และขอบเขตของ tag
def rollback(n=1):
    o = r(50, 110, 310, 170, "#fff", GREEN, 14, 3) + tick(96, 160, 22) + t(132, 170, "รุ่นเดิม", 27, fill=GREEN, w=700)
    o += t(76, 222, "รุ่นที่ดีล่าสุด", 21, fill=INK, w=600) + t(76, 254, "ใช้งานได้ตามที่ทีมตกลง", 17, fill=MUT)
    o += arrow(372, 195, 528, 195, MUT, 4) + t(450, 176, "ปล่อยรุ่นใหม่", 19, "middle", MUT, 600)
    o += r(540, 110, 310, 170, "#fff", RED, 14, 3) + cross(586, 160, 22) + t(622, 170, "รุ่นใหม่", 27, fill=RED, w=700)
    o += t(566, 222, "แย่กว่ารุ่นเดิม", 21, fill=INK, w=600) + t(566, 254, "บ่อยครั้งรู้หลังปล่อยไปแล้ว", 17, fill=MUT)
    if n >= 2:
        o += curve(695, 292, 215, 292, 455, 420, ORANGE, 6, 20) + t(455, 400, "rollback", 30, "middle", OR2, 700, True)
        o += t(455, 438, "กลับไปใช้รุ่นก่อน", 21, "middle", INK, 600)
    return svg(900, 470, o) if n >= 2 else '<svg class="dg" viewBox="0 40 900 320" role="img">%s</svg>' % o


def tag_scope(n=2):
    o = panel(20, 20, 420, 420, "Git", "tag v1.0 ชี้ที่ commit นี้", RP, RPS)
    o += tag(230, 120, "v1.0", TAGC) + cm(150, 156, REV, "", 160, 50, 21)
    o += ln(230, 206, 230, 246, RP, 2.5, "5 5")
    o += chip(60, 250, "train.py", "", 340, 48, label="โค้ดและค่าที่ตั้ง") + chip(60, 312, "result.txt", "", 340, 48, label="ผลวัด")
    o += t(230, 408, "ใครก็กลับมาที่จุดนี้และเทรนซ้ำได้", 19, "middle", RP, 700)
    if n >= 2:
        o += r(470, 20, 410, 420, "#fff", MUT, 12, 2.5, "9 6") + t(490, 56, "ไม่อยู่ใน Git", 21, fill=MUT, w=700)
        o += t(490, 82, "tag v1.0 จึงยังไม่ได้เก็บ", 17, fill=MUT)
        o += chip(500, 130, "model.pkl", "idle", 350, 48) + arrow(675, 184, 675, 214, MUT, 3, size=11)
        o += r(500, 218, 350, 52, GH, "none", 26) + t(675, 252, "Model Registry ใน MLflow", 20, "middle", "#fff", 700)
        o += chip(500, 300, "complaints.csv", "idle", 350, 48) + arrow(675, 354, 675, 384, MUT, 3, size=11)
        o += r(500, 388, 350, 44, GH, "none", 22) + t(675, 418, "DVC", 20, "middle", "#fff", 700)
    else:
        o += r(470, 20, 410, 420, "none", FAINT, 12, 2, "9 6")
    return svg(900, 460, o)


# ------------------------------------------------------------------ Git ช่วยงาน ML ตรงไหน (จับคู่ทีละข้อ · แถวอ่านจากตารางของ README)
def match(n, rows):
    o = t(30, 30, "สถานการณ์ในงาน ML", 20, fill=WD, w=700) + t(790, 30, "Git ตอบด้วย", 20, fill=RP, w=700)
    for k, (q, ans, lab_) in enumerate(rows):
        y = 46 + k * 95
        cur, done = k == n - 1, k < n
        o += r(20, y, 590, 78, "#fff", ORANGE if cur else WD, 10, 4 if cur else 2) + num(60, y + 39, k + 1, ORANGE if cur else WD, 19)
        o += t(96, y + 47, q, 22, fill=INK, w=600)
        if done:
            o += arrow(616, y + 39, 770, y + 39, ORANGE if cur else RP, 5 if cur else 3)
            o += r(778, y, 658, 78, "#fff8ef" if cur else "#fff", ORANGE if cur else RP, 10, 4 if cur else 2)
            o += rich(800, y + 47, parts(ans), 22, fill=INK, w=500) + r(1326, y + 22, 94, 34, RP, "none", 17) + t(1373, y + 45, "LAB " + lab_, 16, "middle", "#fff", 700)
        else:
            o += r(778, y, 658, 78, "none", FAINT, 10, 2, "8 6")
    return svg(1456, 46 + len(rows) * 95, o)


def no_help():
    o = panel(20, 30, 410, 400, "Git", "ประวัติของโค้ด", RP, RPS)
    o += chain([(BAD, "bad"), (REV, "fix")], {1: [M]}, 60, 190, 150, 180, fs=20, subs={1: [("ย้อนโค้ดแล้ว", GREEN)]}, sfs=17)
    o += tick(225, 350, 24)
    o += r(470, 30, 410, 400, "#fff", MUT, 12, 2.5, "9 6") + t(490, 66, "ระบบที่ให้บริการ", 21, fill=MUT, w=700)
    o += t(490, 94, "หัวข้อ deploy ยังไม่ถึงในวิชานี้", 17, fill=MUT)
    o += r(545, 160, 260, 110, "#fff", RED, 12, 2.5) + t(675, 206, "โมเดลที่กำลังให้บริการ", 19, "middle", INK, 600) + t(675, 242, "model.pkl", 20, "middle", RED, 700, True)
    o += cross(675, 350, 24) + t(675, 404, "ไม่ถูกย้อนตามโค้ด", 20, "middle", RED, 700)
    return svg(900, 450, o)


# ------------------------------------------------------------------ สถานการณ์ของสัปดาห์นี้
def story1():
    o = r(20, 215, 160, 130, RP, "none", 14) + t(100, 268, "main", 27, "middle", "#fff", 700, True) + t(100, 308, "recall = 0.843", 16, "middle", "#cfe0ff", 600, True)
    exps = [("เพิ่ม feature ใหม่", "พังตั้งแต่ยังไม่ได้ commit", WD, WDS), ("เปลี่ยนเป็น DecisionTree", "commit แล้ว ยังไม่ได้ push", RP, RPS),
            ("เพิ่มคอลัมน์ refund_approved", "push ขึ้น main ไปแล้ว", GH, GHS)]
    for k, (name, state, col, soft) in enumerate(exps):
        y = 40 + k * 180
        o += arrow(186, 280, 224, y + 60, MUT, 3) + r(230, y, 356, 120, "#fff", col, 12, 2.5) + num(264, y + 60, k + 1, ORANGE, 19)
        o += t(296, y + 68, name, 20, fill=INK, w=700)
        o += arrow(592, y + 60, 622, y + 60, col, 3, size=11) + r(628, y + 26, 258, 68, soft, col, 34, 2.5) + t(757, y + 67, state, 18, "middle", col, 700)
    return svg(900, 540, o)


def labmap():
    qs = ["ความผิดพลาดที่ยังไม่ได้ commit", "ต้องยืนยันว่ารุ่นแรกได้ 0.880 จริง", "commit ที่ยังอยู่ในเครื่อง ยังไม่ได้ push", "รุ่นที่ push ขึ้น main ไปแล้ว"]
    labs = [("LAB 1", "restore, restore --staged, checkout", 96), ("LAB 2", "reset --soft, reset --hard, reflog", 290), ("LAB 3", "revert, tag", 444)]
    o = t(30, 34, "สิ่งที่ต้องจัดการ", 20, fill=WD, w=700) + t(880, 34, "LAB ที่จัดการ", 20, fill=RP, w=700)
    ys = [70 + k * 132 for k in range(4)]
    for k, q in enumerate(qs):
        o += r(20, ys[k], 700, 96, "#fff", WD, 10, 2) + num(62, ys[k] + 48, k + 1, WD, 21) + t(100, ys[k] + 57, q, 23, fill=INK, w=600)
    for name, what, y in labs:
        o += r(880, y, 556, 120, RP, "none", 12) + t(906, y + 52, name, 30, fill="#fff", w=700) + t(906, y + 90, what, 20, fill="#cfe0ff", w=600, mono=True)
    for a, b in ((0, 0), (1, 0), (2, 1), (3, 2)):
        o += arrow(726, ys[a] + 48, 872, labs[b][2] + 60, ORANGE, 3.5)
    return svg(1456, 620, o)


# ------------------------------------------------------------------ ชิ้นส่วนของหน้า LAB และหน้าสรุป
def lab_plan(rows):
    """rows = [(ป้าย, งานอยู่ที่ไหน, คำสั่ง, ขั้นที่)] · แผนของ LAB หนึ่งตัว"""
    o = ""
    for k, (badge, where, cmd_, stp) in enumerate(rows):
        y = 20 + k * 150
        if k:
            o += ln(20, y - 16, 880, y - 16, LINE, 1.5)
        o += num(62, y + 58, badge, ORANGE, 30) + t(116, y + 50, where, 23, fill=INK, w=700) + t(116, y + 84, stp, 18, fill=MUT, w=600)
        o += arrow(420, y + 58, 468, y + 58, MUT, 3, size=12) + cmdbox(478, y + 22, 402, cmd_, 72, 21)
    return svg(900, 20 + len(rows) * 150, o)


def tab_warn():
    cmds = ["git restore", "git checkout", "git reset --hard", "git revert", "curl -fo train.py"]
    o = r(20, 60, 380, 330, "#fff", LINE, 10, 2) + r(20, 60, 380, 56, "#eef2f5", LINE, 10, 2)
    o += r(36, 70, 200, 46, "#fff", ORANGE, 6, 4) + t(56, 101, "train.py", 20, fill=INK, w=600, mono=True) + t(206, 103, "×", 27, "middle", RED, 700)
    for k in range(5):
        o += r(46, 150 + k * 40, (300, 240, 320, 200, 260)[k], 14, "#e3e9ef", "none", 4)
    o += t(210, 36, "แท็บ train.py ใน JupyterLab", 20, "middle", INK, 700) + t(210, 430, "ปิดแท็บนี้ก่อน แล้วเปิดใหม่เมื่อจะแก้", 20, "middle", OR2, 700)
    o += arrow(410, 225, 478, 225, ORANGE, 5, size=16) + t(685, 36, "คำสั่งที่เขียนทับไฟล์", 20, "middle", INK, 700)
    for k, c in enumerate(cmds):
        o += cmdbox(490, 60 + k * 70, 390, c, 56, 20)
    return svg(900, 450, o)


def three_cmds():
    rows = ["git checkout <commit>", "git reflog", "git tag"]
    o = ""
    for k, c in enumerate(rows):
        y = 20 + k * 170
        if k:
            o += ln(20, y - 16, 880, y - 16, LINE, 1.5)
        o += cmdbox(20, y + 44, 370, c, 68, 22) + arrow(404, y + 78, 446, y + 78, MUT, 3, size=12)
        a, b = [(F1, ""), (MG, "")], {0: [HD], 1: [M]}
        if k == 1:
            a, b = [(MG, ""), (TREE, "lost")], {0: [M]}
        elif k == 2:
            a, b = [(BAD, ""), (REV, "")], {1: [TG]}
        o += chain(a, b, 480, y + 56, 150, 230, (1,) if k == 0 else (), fs=20)
    return svg(900, 3 * 170, o)


def cover_art():
    """ลายประกอบหน้าปกและหน้าคั่น: สาย commit ของสัปดาห์นี้ จบที่ commit ที่ย้อนและป้าย v1.0"""
    o = ""
    data = [(F1, "#0f8f8c"), (MG, "#0f8f8c"), (BAD, "#c92a2a"), (REV, "#e87f1c")]
    for k, (h_, col) in enumerate(data):
        x, y = 80 + k * 140, 440 - k * 104
        if k:
            o += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#7fe3dc" stroke-width="4" opacity=".7"/>' % (x - 140 + 80, y + 104 + 4, x + 46, y + 50)
        o += r(x, y, 150, 50, col, "#ffffff", 25, 2, op=.95) + t(x + 75, y + 33, h_, 19, "middle", "#fff", 700, True)
    o += r(486, 54, 70, 28, "#15803d", "none", 4) + t(521, 74, "main", 16, "middle", "#fff", 700, True)
    o += r(566, 54, 70, 28, "#8a5a00", "none", 4) + t(601, 74, "v1.0", 16, "middle", "#fff", 700, True)
    return '<svg class="dg art" viewBox="0 0 700 560" aria-hidden="true">%s</svg>' % o


# ------------------------------------------------------------------ widget (DOM + JavaScript เล็กน้อย ไม่ใช้ไลบรารี ไม่ใช้เครือข่าย)
def _areas(defs, cls=""):
    return '<div class="areas %s">%s</div>' % (cls, "".join('<div class="area %s"><h5>%s</h5><div class="slot"></div></div>' % d for d in defs))


def w_undo():
    btn = "".join('<button class="wbtn th" data-a="%d">%s</button>' % (k, p[4]) for k, p in enumerate(PLACES))
    btn += '<button class="wbtn alt" data-a="reset">เริ่มใหม่</button>'
    return ('<div class="wg" id="w-undo"><div class="wl"><div class="lbl2 th">งานที่ผิดอยู่ที่ไหน <span>เลือก 1 ข้อ</span></div><div class="wbar">%s</div>%s'
            '<div class="wmsg"></div></div><div class="wr"><div class="lbl2 th">คำสั่งที่ใช้ <span>ผลจริงจาก LAB ของสัปดาห์นี้</span></div>'
            '<pre class="term"></pre><div class="verdict"></div></div></div>') % (
        btn, _areas((("wd", "Working directory"), ("st", "Staging area"), ("rp", "Repository ในเครื่อง"), ("gh", "GitHub")), "four"))


def w_head():
    return ('<div class="wg" id="w-head"><div class="wl"><div class="wbar"><button class="wbtn" data-a="co:f1f4b8a">git checkout f1f4b8a</button>'
            '<button class="wbtn" data-a="co:af1c8f3">git checkout af1c8f3</button><button class="wbtn" data-a="sw">git switch main</button>'
            '<button class="wbtn" data-a="run">python train.py</button><button class="wbtn alt" data-a="reset">เริ่มใหม่</button></div>'
            '<div class="chainbox"><div class="hrow"></div><div class="axis"><span>เก่า</span><i></i><span>ใหม่</span></div></div>'
            '<div class="wmsg"></div></div><div class="wr"><div class="lbl2">Terminal <span>ข้อความตามผลจริงของ LAB 1</span></div><pre class="term"></pre></div></div>')


def w_reset():
    return ('<div class="wg" id="w-reset"><div class="wl"><div class="wbar"><button class="wbtn" data-a="soft">git reset --soft HEAD~1</button>'
            '<button class="wbtn" data-a="add">git add result.txt</button><button class="wbtn" data-a="commit">git commit</button>'
            '<button class="wbtn bad" data-a="hard">git reset --hard HEAD~1</button><button class="wbtn alt" data-a="reset">เริ่มใหม่</button></div>'
            '<div class="hrow"></div>%s<div class="wmsg"></div></div>'
            '<div class="wr"><div class="lbl2">git log --oneline -3</div><pre class="term t1"></pre><div class="lbl2">git status --short</div><pre class="term t2"></pre>'
            '<div class="lbl2">git reflog</div><pre class="term t3"></pre></div></div>') % _areas((("wd", "Working directory"), ("st", "Staging area")), "two")


def w_team():
    return ('<div class="wg" id="w-team"><div class="wl"><div class="wbar"><button class="wbtn" data-a="revert">git revert HEAD</button>'
            '<button class="wbtn bad" data-a="hard">git reset --hard HEAD~1</button><button class="wbtn" data-a="push">git push</button>'
            '<button class="wbtn th" data-a="pull">เพื่อนสั่ง <span>git pull</span></button><button class="wbtn alt" data-a="reset">เริ่มใหม่</button></div>%s</div>'
            '<div class="wr"><div class="lbl2">Terminal ของเรา</div><pre class="term"></pre><div class="verdict"></div><div class="wmsg"></div></div></div>') % _areas(
        (("rp", "เครื่องเรา"), ("gh", "GitHub (origin)"), ("rp", "เครื่องเพื่อน")), "team")


def w_feat():
    return ('<div class="wg" id="w-feat"><div class="wl"><div class="ask"><span class="q">ตอนที่โมเดลต้องทำนาย เรารู้ค่าของคอลัมน์นี้แล้วหรือยัง</span><span class="cur"></span>'
            '<span class="mean"></span></div><div class="wbar"><button class="wbtn th" data-a="know">รู้แล้ว</button><button class="wbtn bad" data-a="unk">ยังไม่รู้</button>'
            '<button class="wbtn alt" data-a="reset">เริ่มใหม่</button></div><div class="wmsg"></div></div><div class="wr">%s</div></div>') % _areas(
        (("know", "รู้แล้วตอนทำนาย: ใช้เป็น feature ได้"), ("unk", "ยังไม่รู้ตอนทำนาย: ห้ามใช้เป็น feature")), "two")


WCSS = WCSS_BASE + r"""
.area.gh{--c:#5b3fa6;--s:#f1ecfa}.area.know{--c:#15803d;--s:#eef9f1}.area.unk{--c:#c92a2a;--s:#fdf1f1}
.area.know h5,.area.unk h5{font-family:var(--font);font-size:.8em;line-height:1.35}
.areas.two{grid-template-columns:repeat(2,minmax(0,1fr))}.areas.four{grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.areas.four .area h5{font-size:.66em;min-height:3em}.area.cur{outline:5px solid #e87f1c;outline-offset:1px}
.lbl2.th{font-family:var(--font);font-size:.86em}
.verdict{font-size:.82em;line-height:1.5;color:#1c2533;min-height:4.4em}.verdict b{color:#12305e}
.verdict .okx{color:#15803d;font-weight:700}.verdict .nox{color:#c92a2a;font-weight:700}
.cpill.bad{background:#c92a2a;border-color:#c92a2a}.cpill.fix{background:#15803d;border-color:#15803d}
.cpill.lost{background:#fff;color:#c92a2a;border:2px dashed #c92a2a}
.hrow{display:flex;align-items:flex-end;justify-content:center;padding:.2em 0}
.hnode{flex:0 0 auto;display:flex;flex-direction:column;align-items:center;gap:4px}
.hnode .cpill{align-self:center}
.hnode .tags{display:flex;flex-direction:column;align-items:center;gap:3px;min-height:3.2em;justify-content:flex-end}
.ptag2{font:700 .6em var(--mono);color:#fff;border-radius:4px;padding:.1em .5em}
.ptag2.h{background:#0b7f7c}.ptag2.m{background:#15803d}.ptag2.o{background:#c92a2a}.ptag2.t{background:#8a5a00}
.lk{flex:0 1 70px;min-width:24px;border-top:3px solid #12305e;margin-bottom:1em}.lk.dot{border-top:5px dotted #5b6b80}.lk.cut{border-top:3px dashed #c92a2a}
.svgfull svg,.svgbox svg{min-width:0}
.side .stp code{white-space:nowrap}
#w-undo .wl{flex:1.35 1 0}#w-undo .wbtn{font-size:.72em}#w-undo .term{font-size:.56em}
#w-undo .area .slot{justify-content:center;align-items:stretch}#w-undo .areas{flex:0 1 11.5em}#w-undo .cpill{align-self:center}
#w-undo .here{font-size:.72em;font-weight:700;color:#c92a2a;text-align:center;line-height:1.3}#w-undo .wmsg{min-height:4.4em}
#w-head .wl{flex:1.2 1 0}#w-head .wbtn{font-size:.72em}#w-head .term{font-size:.52em}#w-head .wmsg{min-height:3em}
#w-reset .wl{flex:1.35 1 0}#w-reset .wbtn{font-size:.68em}#w-reset .term{font-size:.5em;flex:1 1 0}#w-reset .t2{flex:.6 1 0}
#w-reset .areas{flex:1 1 0}#w-reset .wmsg{min-height:3em}
#w-team .wl{flex:1.5 1 0}#w-team .wbtn{font-size:.68em}#w-team .term{font-size:.52em}
.areas.team .slot{flex-direction:column-reverse;align-items:center;justify-content:center;gap:10px}
.areas.team .cpill{align-self:center}.areas.team .res{font:600 .62em var(--mono);color:#5b6b80;text-align:center;order:9}
.areas.team .res.bad{color:#c92a2a}
#w-feat .wl{justify-content:center;flex:1 1 0}#w-feat .wr{flex:1.2 1 0}
#w-feat .ask .q{font-size:.86em}#w-feat .ask .cur{font-size:1.6em}#w-feat .ask .mean{font-size:.86em;color:#1c2533;min-height:1.5em}
#w-feat .wmsg{font-size:.9em;min-height:5.6em}
#w-feat .wmsg .okx{color:#15803d;font-weight:700}#w-feat .wmsg .nox{color:#c92a2a;font-weight:700}
"""

WJS = r"""
(function(){
  const $=(r,s)=>r.querySelector(s), $$=(r,s)=>[...r.querySelectorAll(s)];
  const MSG=__C__;
  const E=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  const Y=s=>'<span class="y">$ '+E(s)+'</span>';
  /* ตัวจับเวลาของ widget ถูกยกเลิกทันทีเมื่อสไลด์ไม่ได้เป็นหน้าที่กำลังแสดง */
  const timers=new Map();
  function later(root,fn,ms){
    const slide=root.closest('.slide');
    if(!timers.has(slide)){ timers.set(slide,new Set());
      new MutationObserver(()=>{ if(!slide.classList.contains('active')){ timers.get(slide).forEach(clearTimeout); timers.get(slide).clear(); slide.dispatchEvent(new Event('wg-stop')); } })
        .observe(slide,{attributes:true,attributeFilter:['class']}); }
    const set=timers.get(slide); const id=setTimeout(()=>{ set.delete(id); fn(); },ms); set.add(id);
  }
  window.__wgTimers=()=>[...timers.values()].reduce((a,s)=>a+s.size,0);
  function bind(root,fn){ $$(root,'.wbtn').forEach(b=>b.addEventListener('click',e=>{ e.stopPropagation(); fn(b.dataset.a,b); b.blur(); })); }
  const pill=(h,cls)=>'<span class="cpill '+(cls||'')+'">'+h+'</span>';
  const ptag=(txt,c)=>'<span class="ptag2 '+c+'">'+txt+'</span>';

  /* 1 · เลือกคำสั่งย้อนตามว่างานไปถึงไหนแล้ว */
  (function(){ const w=document.getElementById('w-undo'); if(!w) return; let k=-1;
    const U=[
      {t:[Y('git restore train.py'),Y('git status'),'nothing to commit, working tree clean'],
       what:'<code>git restore &lt;ไฟล์&gt;</code> เขียนทับไฟล์ใน working directory ด้วยรุ่นที่อยู่ใน staging area การแก้ที่ทิ้งไปกู้คืนไม่ได้ จึงควรดู <code>git diff</code> ก่อนเสมอ',
       hist:'ไม่เกี่ยวกับประวัติ',lab:'LAB 1 สถานการณ์ ก: เพิ่ม feature แล้วโค้ดพัง'},
      {t:[Y('git restore --staged complaints_sample.csv'),Y('git status'),'Untracked files:','  (use "git add &lt;file&gt;..." to include in what will be committed)','<span class="r">\tcomplaints_sample.csv</span>'],
       what:'<code>git restore --staged &lt;ไฟล์&gt;</code> ยกเลิกเฉพาะ <code>git add</code> ตัวไฟล์ใน working directory ไม่ถูกแตะ',
       hist:'ไม่เกี่ยวกับประวัติ',lab:'LAB 1 สถานการณ์ ข: ไฟล์ตัวอย่างข้อมูลติดเข้า staging area'},
      {t:[Y('git reset --hard HEAD~1'),'HEAD is now at 2a40b16 Merge pull request #1 from student/exp/oversample'],
       what:'<code>git reset HEAD~1</code> ย้ายป้ายของ branch ถอยไป 1 commit ใช้ <code>--soft</code> เมื่อต้องการเก็บงานไว้ และใช้ <code>--hard</code> เมื่อต้องการทิ้งการทดลองทั้งหมด',
       hist:'commit ถูกถอดออกจากประวัติ',lab:'LAB 2: commit ของ DecisionTree ที่ยังไม่ได้ push'},
      {t:[Y('git revert HEAD'),'(nano เปิด กด Ctrl+X)','[main ee9586f] Revert "Add refund_approved as a feature"'],
       what:'<code>git revert &lt;commit&gt;</code> สร้าง commit ใหม่ที่เปลี่ยนไฟล์กลับในทางตรงข้ามกับ commit ที่ระบุ commit ที่ผิดยังอยู่ในประวัติ',
       hist:'ประวัติเดิมอยู่ครบ และมี commit ใหม่เพิ่ม',lab:'LAB 3: รุ่นที่ใช้ refund_approved ถูก push ขึ้น main ไปแล้ว'}];
    function draw(){
      $$(w,'.wbtn').forEach(b=>b.classList.toggle('on',b.dataset.a===String(k)));
      $$(w,'.area').forEach((a,i)=>{ a.classList.toggle('cur',i===k);
        $(a,'.slot').innerHTML=(i<2?'<div class="fchip '+(i===k?'red':'idle')+'"><span>train.py</span></div>':pill('commit',i===k?'bad':''))+(i===k?'<div class="here">งานที่ผิดอยู่ที่นี่</div>':''); });
      if(k<0){ $(w,'.term').innerHTML='<span class="d">เลือกว่างานที่ผิดอยู่ที่ไหน แล้วคำสั่งที่ใช้จะแสดงที่นี่</span>'; $(w,'.verdict').innerHTML=''; $(w,'.wmsg').innerHTML='งานเดินผ่าน 4 จุดจากซ้ายไปขวา การย้อนจึงมี 4 ระดับ'; return; }
      const u=U[k];
      $(w,'.term').innerHTML=u.t.join('\n');
      $(w,'.verdict').innerHTML='<b>ประวัติเปลี่ยนไหม</b> '+u.hist+'<br><b>ตัวอย่างของสัปดาห์นี้</b> '+u.lab;
      $(w,'.wmsg').innerHTML=u.what;
    }
    bind(w,a=>{ k=a==='reset'?-1:+a; draw(); });
    draw(); })();

  /* 2 · detached HEAD: checkout commit เก่า แล้วดูว่า HEAD ย้าย ป้าย main อยู่ที่เดิม */
  (function(){ const w=document.getElementById('w-head'); if(!w) return; const N=['af1c8f3','f1f4b8a','2a40b16']; let head,log,busy;
    const R={'f1f4b8a':'<span class="d">(มีคำเตือน ConvergenceWarning เพราะรุ่นนั้นยังไม่ปรับสเกล)</span>\naccuracy = 0.880','2a40b16':'accuracy = 0.854\nrecall = 0.843',
             'af1c8f3':'<span class="d">(commit แรกมีเฉพาะ README.md จึงยังไม่มี train.py ให้รัน)</span>'};
    const at=()=>head==='main'?'2a40b16':head;
    function draw(){
      $(w,'.hrow').innerHTML=N.map((h,i)=>(i?'<i class="lk dot"></i>':'')+'<div class="hnode"><div class="tags">'+(at()===h?ptag('HEAD','h'):'')+(h==='2a40b16'?ptag('main','m'):'')+'</div>'+pill(h,at()===h?'new':'')+'</div>').join('');
      $(w,'.term').innerHTML=log.length?log.slice(-2).map(x=>Y(x.c)+'\n'+(x.o===null?'<span class="d">กำลังเทรน ...</span>':x.o)).join('\n'):'<span class="d">กดปุ่มคำสั่งด้านซ้าย</span>';
      $(w,'.wmsg').innerHTML=head==='main'?'HEAD ชี้ที่ branch <code>main</code> ไฟล์ในโฟลเดอร์เป็นรุ่นของ <b>2a40b16</b> และ <code>git status</code> ขึ้น <code>On branch main</code>'
        :'<b>detached HEAD</b>: HEAD ชี้ที่ commit <b>'+head+'</b> โดยตรง ป้าย <code>main</code> ยังอยู่ที่ 2a40b16 ไม่มีอะไรถูกลบ และ <code>git status</code> ขึ้น <code>HEAD detached at '+head+'</code>';
      $(w,'[data-a=run]').disabled=busy;
    }
    function reset(){ head='main'; log=[]; busy=false; }
    w.closest('.slide').addEventListener('wg-stop',()=>{ log=log.filter(x=>x.o!==null); busy=false; draw(); });
    bind(w,a=>{
      if(a==='reset') reset();
      else if(a==='sw'){ log.push({c:'git switch main',o:head==='main'?"Already on 'main'\nYour branch is up to date with 'origin/main'.":'Previous HEAD position was '+head+' '+E(MSG[head])+"\nSwitched to branch 'main'\nYour branch is up to date with 'origin/main'."}); head='main'; }
      else if(a==='run'){ if(busy) return; const x={c:'python train.py',o:null}, h=at(); log.push(x); busy=true; later(w,()=>{ x.o=R[h]; busy=false; draw(); },450); }
      else { const h=a.slice(3);
        if(head===h) log.push({c:'git checkout '+h,o:'HEAD is now at '+h+' '+E(MSG[h])});
        else { log.push({c:'git checkout '+h,o:(head==='main'?"Note: switching to '"+h+"'.\n\nYou are in 'detached HEAD' state. You can look around, make experimental\nchanges and commit them, and you can discard any commits you make in this\nstate without impacting any branches by switching back to a branch.\n…\n":'Previous HEAD position was '+head+' '+E(MSG[head])+'\n')+'HEAD is now at '+h+' '+E(MSG[h])}); head=h; } }
      draw(); });
    reset(); draw(); })();

  /* 3 · git reset --soft กับ --hard (ลำดับเดียวกับ LAB 2) */
  (function(){ const w=document.getElementById('w-reset'); if(!w) return; let s;
    const T={wip:'640d4e0',full:'90d304a'}, IN={wip:['train.py'],full:['train.py','result.txt']};
    const init=()=>({tip:'wip',st:[],mod:['result.txt'],tree:true,gone:[],ref:[['640d4e0','commit: wip']],msg:'เริ่มต้น: เพิ่ง commit แบบรีบด้วยข้อความ <code>wip</code> และลืม <code>result.txt</code> ไว้นอก commit'});
    function draw(){
      const base=s.tip==='base';
      $(w,'.hrow').innerHTML='<div class="hnode"><div class="tags"></div>'+pill('4cd0187')+'</div><i class="lk"></i><div class="hnode"><div class="tags">'+(base?ptag('HEAD','h')+ptag('main','m'):'')+ptag('origin/main','o')+'</div>'+pill('2a40b16',base?'new':'')+'</div>'
        +(base?'':'<i class="lk"></i><div class="hnode"><div class="tags">'+ptag('HEAD','h')+ptag('main','m')+'</div>'+pill(T[s.tip],'ahead')+'</div>')
        +s.gone.map(h=>'<i class="lk cut"></i><div class="hnode"><div class="tags"></div>'+pill(h,'lost')+'</div>').join('');
      const [wd,st]=$$(w,'.slot');
      const ver=s.tree?'รุ่น DecisionTree':'รุ่นของ 2a40b16';
      wd.innerHTML=['result.txt','train.py'].map(f=>'<div class="fchip '+(s.mod.includes(f)?'red':'idle')+'"><span>'+f+'</span><small>'+(s.mod.includes(f)?'modified':ver)+'</small></div>').join('');
      st.innerHTML=['result.txt','train.py'].filter(f=>s.st.includes(f)).map(f=>'<div class="fchip green"><span>'+f+'</span><small>modified</small></div>').join('');
      $(w,'.t1').innerHTML=(base?'':'<span class="y">'+T[s.tip]+'</span> <span class="c">(HEAD -> </span><span class="g">main</span><span class="c">)</span> '+E(MSG[T[s.tip]])+'\n')
        +'<span class="y">2a40b16</span> <span class="c">('+(base?'HEAD -> </span><span class="g">main</span><span class="c">, ':'')+'</span><span class="r">origin/main</span><span class="c">, </span><span class="r">origin/HEAD</span><span class="c">)</span> '+E(MSG['2a40b16'])+'\n<span class="y">4cd0187</span> '+E(MSG['4cd0187']);
      const lines=['result.txt','train.py'].map(f=>s.st.includes(f)?'<span class="g">M</span>  '+f:s.mod.includes(f)?' <span class="r">M</span> '+f:'').filter(x=>x);
      $(w,'.t2').innerHTML=lines.length?lines.join('\n'):'<span class="d">(ไม่มีบรรทัดใด: working tree clean)</span>';
      $(w,'.t3').innerHTML=s.ref.slice(0,4).map((x,i)=>'<span class="y">'+x[0]+'</span> HEAD@{'+i+'}: '+E(x[1])).join('\n');
      $(w,'.wmsg').innerHTML=s.msg;
      $(w,'[data-a=soft]').disabled=base; $(w,'[data-a=hard]').disabled=base; $(w,'[data-a=commit]').disabled=!base||!s.st.length; $(w,'[data-a=add]').disabled=!s.mod.length;
    }
    bind(w,a=>{
      if(a==='reset') s=init();
      else if(a==='soft'){ const h=T[s.tip]; IN[s.tip].forEach(f=>{ if(!s.st.includes(f)) s.st.push(f); }); s.gone=[h]; s.tip='base'; s.ref.unshift(['2a40b16','reset: moving to HEAD~1']);
        s.msg='<code>--soft</code>: commit <b>'+h+'</b> หายจากประวัติ แต่งานของ commit นั้นยังอยู่ใน staging area พร้อม commit ใหม่ และ working directory ไม่เปลี่ยน'; }
      else if(a==='hard'){ const h=T[s.tip], lost=s.mod.length>0; s.st=[]; s.mod=[]; s.tree=false; s.gone=[h]; s.tip='base'; s.ref.unshift(['2a40b16','reset: moving to HEAD~1']);
        s.msg='<code>--hard</code>: ถอย commit <b>'+h+'</b> ล้าง staging area และเขียนทับไฟล์เป็นรุ่นของ 2a40b16 '+(lost?'การแก้ <code>result.txt</code> ที่ยังไม่ได้ commit ถูกลบและกู้คืนไม่ได้ ':'')+'ส่วน commit ที่ถอดออกยังหารหัสได้จาก <code>git reflog</code>'; }
      else if(a==='add'){ s.mod=[]; if(!s.st.includes('result.txt')) s.st.push('result.txt'); s.msg='<code>git add result.txt</code> เลือกไฟล์ที่ลืมเข้า staging area'; }
      else if(a==='commit'){ const k=s.st.length===2?'full':'wip'; s.tip=k; s.st=[]; s.gone=[]; s.ref.unshift([T[k],'commit: '+MSG[T[k]]]);
        s.msg=k==='full'?'commit ใหม่ <b>90d304a</b> มีทั้ง <code>train.py</code> และ <code>result.txt</code> และมีข้อความที่บอกว่าทำอะไร':'commit <b>640d4e0</b> มีเฉพาะ <code>train.py</code> เหมือนตอนเริ่มต้น'; }
      draw(); });
    s=init(); draw(); })();

  /* 4 · revert กับ reset เมื่อเพื่อนดึง commit ที่ผิดไปแล้ว */
  (function(){ const w=document.getElementById('w-team'); if(!w) return; let s;
    const init=()=>({me:['2a40b16','c64a626'],gh:['2a40b16','c64a626'],fr:['2a40b16','c64a626'],did:'',out:[Y('git log --oneline -1'),'<span class="y">c64a626</span> Add refund_approved as a feature'],msg:'เริ่มต้น: commit ที่ผิด <b>c64a626</b> ถูก push ขึ้น GitHub แล้ว และเพื่อนดึงไปแล้ว'});
    const cls=h=>h==='c64a626'?'bad':h==='ee9586f'?'fix':'';
    function draw(){
      [s.me,s.gh,s.fr].forEach((a,i)=>{ const badTip=a[a.length-1]==='c64a626';
        $$(w,'.slot')[i].innerHTML=a.map(h=>pill(h,cls(h))).join('')+(i===0&&s.did==='hard'?pill('c64a626','lost'):'')+'<span class="res'+(badTip?' bad':'')+'">result.txt: recall = '+(badTip?'0.951':'0.843')+'</span>'; });
      $(w,'.term').innerHTML=s.out.join('\n');
      const same=s.me.join()===s.gh.join()&&s.gh.join()===s.fr.join();
      $(w,'.verdict').innerHTML=!s.did?'ประวัติของทั้งสามที่ตรงกัน แต่ทุกที่ใช้รุ่นที่ผิด':same?'<span class="okx">ประวัติของทั้งสามที่ตรงกัน</span> ทุกที่ได้รุ่นที่ถูก และยังเห็นว่าเคยเกิดอะไรขึ้น':s.did==='hard'?'<span class="nox">ประวัติของเราไม่ตรงกับของทีม</span> GitHub และเพื่อนยังมี c64a626':'ประวัติยังไม่ตรงกัน: ยังมีที่ที่ยังไม่ได้รับ commit ที่ย้อน';
      $(w,'.wmsg').innerHTML=s.msg;
      $(w,'[data-a=revert]').disabled=!!s.did; $(w,'[data-a=hard]').disabled=!!s.did; $(w,'[data-a=push]').disabled=s.did!=='revert'||s.gh.length===3;
    }
    bind(w,a=>{
      if(a==='reset') s=init();
      else if(a==='revert'){ s.did='revert'; s.me.push('ee9586f'); s.out=[Y('git revert HEAD'),'(nano เปิด กด Ctrl+X)','[main ee9586f] Revert "Add refund_approved as a feature"',Y('git status'),"Your branch is ahead of 'origin/main' by 1 commit."];
        s.msg='<code>git revert</code> สร้าง commit ใหม่ <b>ee9586f</b> ที่ทำตรงข้ามกับ c64a626 ประวัติเดิมอยู่ครบ ขั้นต่อไปคือ <code>git push</code>'; }
      else if(a==='hard'){ s.did='hard'; s.me=['2a40b16']; s.out=[Y('git reset --hard HEAD~1'),'HEAD is now at 2a40b16 Merge pull request #1 from student/exp/oversample',Y('git status'),"Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded."];
        s.msg='<code>git reset</code> ถอด c64a626 ออกจากเครื่องเราเท่านั้น commit นี้ยังอยู่บน GitHub และในเครื่องเพื่อน จึงห้ามใช้ <code>reset</code> กับ commit ที่ push ไปแล้ว (กลับมาได้ด้วย <code>git pull</code>)'; }
      else if(a==='push'){ s.gh.push('ee9586f'); s.out=[Y('git push'),'   c64a626..ee9586f  main -> main']; s.msg='<code>git push</code> ครั้งนี้เป็นการ push ปกติ และจบด้วย <code>main -> main</code>'; }
      else if(a==='pull'){ if(s.gh.length===3&&s.fr.length<3){ s.fr.push('ee9586f'); s.msg='เพื่อนสั่ง <code>git pull</code> แล้วได้รุ่นที่ถูกโดยไม่มีอะไรขัดกัน'; } else s.msg='เพื่อนสั่ง <code>git pull</code> แล้วไม่มีอะไรใหม่: GitHub ยังไม่มี commit ที่ย้อน'+(s.fr.length===3?' เพิ่มจากที่ดึงไปแล้ว':''); }
      draw(); });
    s=init(); draw(); })();

  /* 5 · ตอนที่โมเดลต้องทำนาย เรารู้ค่านี้แล้วหรือยัง */
  (function(){ const w=document.getElementById('w-feat'); if(!w) return;
    const ON='เป็น feature ของรุ่นบน main';
    const F=[['order_value','know','มูลค่าคำสั่งซื้อ (บาท)',ON],['days_late','know','จำนวนวันที่ส่งของช้า',ON],
      ['refund_approved','unk','อนุมัติคืนเงินแล้วหรือไม่','เจ้าหน้าที่กรอกค่านี้หลังจากจัดความเร่งด่วนและดำเนินการแล้ว ตอนที่คำร้องเข้ามาจึงยังไม่มีค่าของคอลัมน์นี้'],
      ['prev_complaints','know','จำนวนครั้งที่ลูกค้าคนนี้เคยร้องเรียน',ON],['contact_count','know','จำนวนครั้งที่ติดต่อเข้ามาเรื่องนี้',ON],
      ['message_length','know','ความยาวข้อความ',ON],['is_vip','know','ลูกค้า VIP หรือไม่',ON],
      ['urgent','unk','คำตอบ: 1 = เร่งด่วน','คอลัมน์นี้คือคำตอบที่โมเดลต้องทำนาย']];
    const NM={know:'รู้แล้วตอนทำนาย',unk:'ยังไม่รู้ตอนทำนาย'}; let i,ok,placed;
    function draw(msg){
      $(w,'.cur').textContent=i<F.length?F[i][0]:'ครบทุกคอลัมน์'; $(w,'.mean').textContent=i<F.length?'ความหมาย: '+F[i][2]:'';
      ['know','unk'].forEach(k=>{ $(w,'.area.'+k+' .slot').innerHTML=placed.filter(f=>f[1]===k).map(f=>'<div class="fchip"><span>'+f[0]+'</span></div>').join(''); $(w,'[data-a='+k+']').disabled=i>=F.length; });
      $(w,'.wmsg').innerHTML=msg||'เลือกคำตอบ แล้วคอลัมน์จะย้ายไปอยู่ในกลุ่มที่ถูกต้องพร้อมเหตุผล';
    }
    bind(w,a=>{
      if(a==='reset'){ i=0; ok=0; placed=[]; draw(); return; }
      if(i>=F.length) return;
      const f=F[i], right=a===f[1]; if(right) ok++; placed.push(f); i++;
      draw((right?'<span class="okx">ถูกต้อง</span>':'<span class="nox">ยังไม่ถูก</span>')+' <code>'+f[0]+'</code> '+NM[f[1]]+': '+f[3]+(i>=F.length?'<br>ตอบถูก <b>'+ok+' จาก '+F.length+'</b> คอลัมน์':''));
    });
    i=0; ok=0; placed=[]; draw(); })();
})();
"""

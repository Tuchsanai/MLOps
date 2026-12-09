#!/usr/bin/env python3
"""แผนภาพ SVG และ widget ของสไลด์ Week 03 (เขียนด้วยโค้ดทั้งหมด ไม่ใช้ภาพจาก image gen)

ภาษาภาพเดียวกับสไลด์ Week 02
  Working directory = ส้ม · Staging area = เขียวน้ำทะเล · Repository = กรมท่า · GitHub (remote) = ม่วง
  commit = แคปซูลกรมท่าที่มีรหัส 7 ตัว · ป้าย main = เขียว · ป้าย origin/... = แดง (สีเดียวกับที่ git log ใช้)
  เพิ่มในสัปดาห์นี้: ป้ายของ branch อื่น = น้ำเงิน · ป้าย HEAD = ส้ม วางข้างป้ายของ branch ที่ HEAD ชี้อยู่
ตัวเลข รหัส commit และชื่อ branch ทุกตัวคัดจาก README.md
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


# commit จริงของ Week 02 และ Week 03 (README.md)
W2 = [("af1c8f3", "Initial commit"), ("ed212b4", "Add training script with fixed random_state"),
      ("bfc8b3e", "Ignore data and model files, track result"), ("b0a5430", "Experiment: train without days_late"),
      ("f1f4b8a", "Put days_late back: accuracy returns to 0.880")]
AF, B0, F1 = "af1c8f3", "b0a5430", "f1f4b8a"
B3, C1, D3, M1 = "b37feed", "1cf15f8", "3023e05", "37100a4"      # fix/scaling · metric/recall · docs/data-columns · merge commit
E5, T7, E3 = "ed5424c", "73f155c", "3e369df"                     # main (test_size 0.25) · exp/test-size-30 · merge commit
BR = "#1d5fd0"
MAIN, OMAIN = ("main", GREEN), ("origin/main", RED)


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



# ------------------------------------------------------------------ กราฟของ commit และป้าย branch
PILL_H = 46


def tagbox(cx, y, text, color, ptr="down", fs=16, ghost=False):
    """ป้าย branch · ptr = ทิศของหัวลูกศร ("down" ป้ายอยู่เหนือ commit · "up" ป้ายอยู่ใต้ commit · "" ไม่มี) · คืน (svg, ความกว้าง)"""
    w = len(text) * fs * .62 + 16
    if ghost:
        o = r(cx - w / 2, y, w, 26, "none", color, 4, 2, "5 4")
        return o + t(cx, y + 13 + fs * .36, text, fs, "middle", color, 700, True), w
    o = r(cx - w / 2, y, w, 26, color, "none", 4)
    if ptr == "down":
        o += '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>' % (cx - 6, y + 25, cx + 6, y + 25, cx, y + 33, color)
    elif ptr == "up":
        o += '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>' % (cx - 6, y + 1, cx + 6, y + 1, cx, y - 7, color)
    return o + t(cx, y + 13 + fs * .36, text, fs, "middle", "#fff", 700, True), w


def headpill(x, y, side="right"):
    """ป้าย HEAD วางข้างป้าย branch ที่ HEAD ชี้อยู่ · x = ขอบของป้าย branch ด้านที่จะวาง"""
    if side == "right":
        o = '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>' % (x + 4, y + 13, x + 15, y + 6, x + 15, y + 20, ORANGE)
        return o + ln(x + 15, y + 13, x + 24, y + 13, ORANGE, 3) + r(x + 24, y, 62, 26, ORANGE, "none", 4) + t(x + 55, y + 19, "HEAD", 16, "middle", "#fff", 700, True)
    o = '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>' % (x - 4, y + 13, x - 15, y + 6, x - 15, y + 20, ORANGE)
    return o + ln(x - 15, y + 13, x - 24, y + 13, ORANGE, 3) + r(x - 86, y, 62, 26, ORANGE, "none", 4) + t(x - 55, y + 19, "HEAD", 16, "middle", "#fff", 700, True)


def gbody(nodes, edges=(), tags=None, head=None, below=(), kinds=None, pw=130, headside="right", fs=19, tfs=16):
    """nodes = {รหัส: (cx, cy)} · รหัสที่ขึ้นต้นด้วย … = จุดไข่ปลา · edges = [(เก่า, ใหม่[, "hl" | "dash"])]
    tags = {รหัส: [(ชื่อ, สี)]} ตัวแรกอยู่ติด commit · head = ชื่อ branch ที่ HEAD ชี้ · below = รหัสที่ป้ายอยู่ใต้ commit
    kinds = {รหัส: "new" | "ghost" | "ahead" | "lost" | "ring"}"""
    kinds, tags = kinds or {}, tags or {}
    o = ""

    def half(n):
        return 24 if n.startswith("…") else pw / 2

    for e in edges:
        a, b, st = (list(e) + [""])[:3]
        (ax, ay), (bx, by) = nodes[a], nodes[b]
        x1, x2 = ax + half(a), bx - half(b)
        col, sw, dash = (ORANGE, 5, "") if st == "hl" else (FAINT, 3, "7 6") if st == "dash" else (RP, 3, "")
        if ay == by:
            o += ln(x1, ay, x2, by, col, sw, dash)
        else:
            mx = (x1 + x2) / 2
            o += '<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="%g"%s/>' % (
                x1, ay, mx, ay, mx, by, x2, by, col, sw, ' stroke-dasharray="%s"' % dash if dash else "")
    for n, (cx, cy) in nodes.items():
        if n.startswith("…"):
            o += t(cx, cy + 9, "…", 34, "middle", MUT, 700)
            continue
        k = kinds.get(n, "")
        if k == "ring":
            o += r(cx - pw / 2 - 8, cy - PILL_H / 2 - 8, pw + 16, PILL_H + 16, "none", ORANGE, (PILL_H + 16) / 2, 4)
            k = ""
        o += cm(cx - pw / 2, cy - PILL_H / 2, n if k != "ghost" else "", k, pw, PILL_H, fs)
        if k == "ghost":
            o += t(cx, cy + 8, "?", 24, "middle", FAINT, 700)
        for j, (txt, col) in enumerate(tags.get(n, [])):
            dn = n in below
            y = cy + PILL_H / 2 + 9 + j * 30 if dn else cy - PILL_H / 2 - 35 - j * 30
            s, w = tagbox(cx, y, txt, col, ("up" if dn else "down") if j == 0 else "", tfs)
            o += s
            if head == txt:
                o += headpill(cx + w / 2 if headside == "right" else cx - w / 2, y, headside)
    return o


def graph(nodes, edges=(), w=900, h=420, extra="", vb=None, **kw):
    body = gbody(nodes, edges, **kw) + extra
    if vb:
        return '<svg class="dg" viewBox="%s" role="img" preserveAspectRatio="xMidYMid meet">%s</svg>' % (vb, body)
    return svg(w, h, body)


def axis(y, x1=40, x2=860):
    return arrow(x1, y, x2, y, MUT, 2.5) + t(x1, y + 36, "เก่า", 21, fill=MUT, w=600) + t(x2, y + 36, "ใหม่", 21, "end", MUT, 600)


# ------------------------------------------------------------------ (a) branch คือป้ายที่ชี้ไปยัง commit · HEAD
def g_chain(stage=1):
    """README 1.1 · 1 = สายเดียวบน main · 2 = ป้าย main เลื่อนตาม commit ใหม่ (เหตุการณ์จริงของ Week 02)"""
    ids = [c[0] for c in W2]
    nodes = {h_: (85 + k * 182, 200) for k, h_ in enumerate(ids)}
    extra = axis(310)
    kinds = {}
    if stage == 2:
        kinds[F1] = "new"
        s, w = tagbox(nodes[B0][0], 119, "main", GREEN, ghost=True)
        extra += s + curve(nodes[B0][0] + w / 2 + 6, 126, nodes[F1][0] - 34, 126, (nodes[B0][0] + nodes[F1][0]) / 2, 86, ORANGE, 4)
    return graph(nodes, list(zip(ids, ids[1:])), tags={F1: [MAIN]}, kinds=kinds, extra=extra, vb="0 60 900 310", pw=140)


def g_twolabels():
    """README 1.1 · การสร้าง branch = เพิ่มป้ายอีกหนึ่งใบ ไม่ได้คัดลอกไฟล์"""
    nodes = {AF: (95, 330), "…": (215, 330), F1: (345, 330)}
    extra = panel(520, 130, 360, 330, "โฟลเดอร์งาน", "ไฟล์ชุดเดิม ไม่มีการคัดลอก", WD, WDS)
    for k, n in enumerate(("train.py", "result.txt", "README.md")):
        extra += chip(544, 232 + k * 66, n, "", 312, 50, False, 21)
    extra += t(345, 440, "commit เดียว มีป้าย 2 ใบ", 21, "middle", RP, 700)
    s, _ = tagbox(345, 180, "ป้ายใหม่", ORANGE, "", 15)
    extra += s + ln(345, 208, 345, 228, ORANGE, 3, "4 4")
    return graph(nodes, [(AF, "…"), ("…", F1)], tags={F1: [MAIN, ("fix/scaling", BR)]}, extra=extra, vb="0 100 900 390")


def g_head(stage=1):
    """README 1.2 · 1 = HEAD ชี้ main · 2 = git switch ย้าย HEAD · 3 = commit ใหม่ไปต่อท้าย branch ที่ HEAD ชี้"""
    nodes = {AF: (95, 260), "…": (215, 260), F1: (345, 260)}
    edges = [(AF, "…"), ("…", F1)]
    if stage < 3:
        return graph(nodes, edges, tags={F1: [MAIN, ("fix/scaling", BR)]}, head="main" if stage == 1 else "fix/scaling",
                     extra=t(345, 350, "ทั้งสอง branch ชี้ commit เดียวกัน", 20, "middle", MUT, 600), vb="-150 110 900 280")
    nodes[B3] = (590, 260)
    return graph(nodes, edges + [(F1, B3, "hl")], tags={F1: [MAIN], B3: [("fix/scaling", BR)]}, head="fix/scaling", below=(F1,),
                 kinds={B3: "new"}, extra=t(590, 350, "commit ใหม่อยู่บน fix/scaling เท่านั้น", 20, "middle", RP, 700), vb="-80 110 900 280")


# ------------------------------------------------------------------ (b) merge แบบ fast-forward
def _ffpanel(x, title, tags, head, color=RP, ghost=False, extra=""):
    o = r(x, 40, 420, 340, "#fff" if not ghost else "none", color if not ghost else FAINT, 12, 2.5, "" if not ghost else "8 6")
    o += t(x + 22, 80, title, 23, fill=color if not ghost else "#8b99a8", w=700)
    if ghost:
        return o + t(x + 210, 230, "?", 60, "middle", FAINT, 700)
    nodes = {"…": (x + 40, 270), F1: (x + 150, 270), B3: (x + 320, 270)}
    return o + gbody(nodes, [("…", F1), (F1, B3)], tags=tags, head=head, headside="left", pw=124, fs=18) + extra


def g_ff(stage=2):
    """README 1.3 · 1 = ก่อน merge · 2 = ก่อนและหลัง · 3 = ลบป้ายของ branch ที่รวมแล้ว"""
    o = _ffpanel(20, "ก่อน", {F1: [MAIN], B3: [("fix/scaling", BR)]}, "main")
    if stage == 1:
        o += _ffpanel(460, "หลัง git merge fix/scaling", None, None, ghost=True)
    elif stage == 2:
        o += _ffpanel(460, "หลัง git merge fix/scaling", {B3: [("fix/scaling", BR), MAIN]}, "main", GREEN)
        o += curve(180, 204, 770, 176, 450, 70, ORANGE, 4) + r(366, 106, 168, 34, "#fcfcfa", "none", 6) + t(450, 131, "เลื่อนป้าย main", 20, "middle", "#b35c0a", 700)
    else:
        s, w = tagbox(780, 178, "fix/scaling", BR, ghost=True)
        ex = s + ln(780 - w / 2 - 4, 191, 780 + w / 2 + 4, 191, RED, 3) + t(780, 166, "ลบป้าย", 17, "middle", RED, 700)
        o = _ffpanel(20, "ก่อน git branch -d", {B3: [("fix/scaling", BR), MAIN]}, "main") + _ffpanel(460, "หลัง git branch -d fix/scaling", {B3: [MAIN]}, "main", GREEN, extra=ex)
    return svg(900, 420, o)


# ------------------------------------------------------------------ (c) merge แบบ 3-way
def g_3way(stage=4, small=False):
    """README 1.4 · 1 = สอง branch แยกจาก b37feed · 2 = merge แรกเป็น fast-forward · 3 = เลื่อนป้ายเฉย ๆ ไม่ได้
    4 = merge commit 37100a4 · 5 = 3 จุดที่ Git เทียบ"""
    nodes = {"…": (40, 240), B3: (160, 240), C1: (420, 140), D3: (420, 340)}
    edges = [("…", B3), (B3, C1, "hl" if stage == 2 else ""), (B3, D3)]
    tags = {C1: [("metric/recall", BR)], D3: [("docs/data-columns", BR)]}
    kinds, extra = {}, ""
    extra += t(420, 196, "วัด recall", 18, "middle", MUT, 600) + t(420, 290, "เอกสารของเพื่อน", 18, "middle", MUT, 600)
    if stage == 1:
        tags[B3] = [MAIN]
    elif stage in (2, 3):
        tags[C1] = [MAIN, ("metric/recall", BR)]
    if stage == 3:
        nodes[M1] = (720, 240)
        kinds = {M1: "ghost", C1: "ring", D3: "ring"}
        edges += [(C1, M1, "dash"), (D3, M1, "dash")]
    if stage >= 4:
        nodes[M1] = (720, 240)
        edges += [(C1, M1, "hl" if stage == 4 else ""), (D3, M1, "hl" if stage == 4 else "")]
        tags[M1] = [MAIN]
        kinds[M1] = "new"
        extra += t(720, 300, "merge commit", 19, "middle", "#b35c0a", 700) + t(720, 326, "มี commit ก่อนหน้า 2 ตัว", 17, "middle", MUT, 600)
    if stage == 5:
        extra += num(510, 140, 1, ORANGE, 17) + num(510, 340, 2, ORANGE, 17) + num(160, 190, 3, ORANGE, 17)
        extra += t(160, 300, "commit ร่วมตัวล่าสุด", 17, "middle", MUT, 600)
        kinds[M1] = ""
    return graph(nodes, edges, tags=tags, head="main", below=(D3,), kinds=kinds, extra=extra, vb="0 30 900 400")


def g_autofiles():
    """README 1.4 · สองฝั่งแก้คนละไฟล์ Git รวมให้เอง"""
    o = ""
    for k, (br, h_, files, col) in enumerate((("metric/recall", C1, ["train.py", "result.txt"], RP), ("docs/data-columns", D3, ["README.md"], RP))):
        y = 40 + k * 250
        o += r(20, y, 500, 200, "#fff", col, 12, 2.5)
        s, _ = tagbox(130, y + 24, br, BR, "", 16)
        o += s + cm(350, y + 16, h_, w=130, h=44)
        o += t(44, y + 92, "ไฟล์ที่แก้", 18, fill=MUT, w=600)
        for j, f in enumerate(files):
            o += chip(44 + j * 232, y + 112, f, "staged", 216, 50, False, 20)
        o += arrow(530, y + 100, 640, 290 - (1 - k) * 30 + k * 30, MUT, 3)
    o += r(650, 190, 230, 200, GREEN, "none", 14) + t(765, 250, "Git รวมให้เอง", 24, "middle", "#fff", 700)
    o += t(765, 290, "ไม่มีไฟล์ใด", 19, "middle", "#d9f5e2", 500) + t(765, 318, "ถูกแก้ทั้งสองฝั่ง", 19, "middle", "#d9f5e2", 500)
    o += cm(700, 336, M1, "", 130, 40, 17)
    return svg(900, 540, o)


# ------------------------------------------------------------------ (d) conflict
L25 = "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)"
L30 = "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)"
MARKERS = ["<<<<<<< HEAD", L25, "=======", L30, ">>>>>>> exp/test-size-30"]


def g_conflict(stage=2):
    """README 1.5 · สอง branch แก้บรรทัดเดียวกันของ train.py เป็นคนละแบบ"""
    nodes = {"…": (40, 270), M1: (160, 270), E5: (400, 150), T7: (400, 390)}
    extra = ""
    for k, (val, col, soft) in enumerate((("test_size=0.25", GREEN, "#eef9f1"), ("test_size=0.3", BR, "#eaf1fd"))):
        y = 74 + k * 240
        extra += r(520, y, 360, 150, soft, col, 12, 2.5) + t(542, y + 40, "train.py บรรทัดที่แบ่งข้อมูล", 18, fill=MUT, w=600)
        extra += t(700, y + 104, val, 34, "middle", col, 700, True) + ln(470, 150 + k * 240, 514, 150 + k * 240, col, 3, "5 5")
    if stage == 2:
        extra += cross(700, 270, 26) + t(736, 262, "บรรทัดเดียวกัน", 19, fill=RED, w=700) + t(736, 288, "คนละค่า", 19, fill=RED, w=700)
    return graph(nodes, [("…", M1), (M1, E5), (M1, T7)], tags={E5: [MAIN], T7: [("exp/test-size-30", BR)]}, head="main", below=(T7,),
                 headside="left", extra=extra, vb="0 40 900 460")


def g_markers(stage=1):
    """README 1.5 · บล็อกเครื่องหมาย conflict · 1 = เครื่องหมาย 3 บรรทัด · 2 = สองส่วนของบล็อก"""
    o = r(20, 20, 1160, 380, "#0e1a2b", "none", 12) + t(46, 62, "train.py หลัง git merge exp/test-size-30", 18, fill="#8ea3c4", w=600)
    ys = [118 + k * 60 for k in range(5)]
    if stage == 2:
        o += r(30, ys[0] - 36, 1140, 110, "#17432b", "none", 6) + r(30, ys[2] + 24, 1140, 96, "#1c3566", "none", 6)
    for k, l in enumerate(MARKERS):
        mark = k in (0, 2, 4)
        if mark and stage == 1:
            o += r(30, ys[k] - 34, 1140, 50, "#5a3a10", "none", 6)
        col = "#ffd28a" if mark else ("#9af0bf" if k == 1 else "#a9c8ff") if stage == 2 else "#dbe7ff"
        o += t(48, ys[k], l, 20, fill=col, w=700 if mark else 500, mono=True, extra=' xml:space="preserve"')
    if stage == 1:
        for j, (k, a, b) in enumerate(((0, "เริ่มส่วนของ", "branch ที่เราอยู่"), (2, "เส้นคั่น", "ระหว่างสองฝั่ง"), (4, "จบส่วนของ branch", "ที่กำลังรวมเข้ามา"))):
            o += num(1212, ys[k] - 8, j + 1, ORANGE, 18) + t(1240, ys[k] - 14, a, 18, fill=INK, w=600) + t(1240, ys[k] + 12, b, 18, fill=INK, w=600)
    else:
        o += '<path d="M1192 %d h14 v110 h-14" fill="none" stroke="%s" stroke-width="3"/>' % (ys[0] - 36, GREEN)
        o += t(1222, ys[0] + 10, "ของ branch", 19, fill=GREEN, w=700) + t(1222, ys[0] + 38, "ที่เราอยู่", 19, fill=GREEN, w=700)
        o += rich(1222, ys[0] + 66, [("main", True)], 18, fill=GREEN, w=600)
        o += '<path d="M1192 %d h14 v96 h-14" fill="none" stroke="%s" stroke-width="3"/>' % (ys[2] + 24, BR)
        o += t(1222, ys[3] - 20, "ของ branch ที่", 19, fill=BR, w=700) + t(1222, ys[3] + 8, "กำลังรวมเข้ามา", 19, fill=BR, w=700)
        o += rich(1222, ys[3] + 36, [("exp/test-size-30", True)], 18, fill=BR, w=600)
    return svg(1456, 420, o)


def g_resolve():
    """README 1.5 · วิธีแก้ conflict 3 ขั้น"""
    o = ""
    heads = ["แก้ไฟล์ให้เหลือเนื้อหาที่ต้องการ", "บอก Git ว่าแก้แล้ว", "ปิดการ merge"]
    for k in range(3):
        x = 20 + k * 482
        o += r(x, 30, 430, 330, "#fff", RP, 12, 2.5) + num(x + 40, 72, k + 1, ORANGE, 21) + t(x + 74, 81, heads[k], 23, fill=RP, w=700)
        if k < 2:
            o += arrow(x + 436, 195, x + 478, 195, ORANGE, 5)
    rows = [("<<<<<<< HEAD", True), ("…test_size=0.25, random_state=42)", False), ("=======", True), ("…test_size=0.3, random_state=42)", True), (">>>>>>> exp/test-size-30", True)]
    for j, (l, gone) in enumerate(rows):
        y = 142 + j * 40
        o += t(44, y, l, 17, fill="#a9b5c2" if gone else GREEN, w=500 if gone else 700, mono=True)
        if gone:
            o += ln(40, y - 6, 48 + len(l) * 10.3, y - 6, RED, 2.5)
    o += t(235, 338, "ลบ 4 บรรทัด เหลือบรรทัดเดียว", 17, "middle", MUT, 600)
    o += sterm(526, 150, 382, [("$ git add train.py", "#ffd28a")], size=21) + t(717, 262, "git add หลังแก้ไฟล์", 19, "middle", INK, 600)
    o += t(717, 290, "= conflict ของไฟล์นี้แก้แล้ว", 19, "middle", INK, 600)
    o += sterm(1008, 150, 382, [("$ git commit", "#ffd28a")], size=21) + t(1199, 262, "ได้ merge commit", 19, "middle", INK, 600)
    o += t(1199, 290, "ประวัติเก็บไว้ทั้งสองทาง", 19, "middle", INK, 600)
    return svg(1456, 390, o)


# ------------------------------------------------------------------ (e) remote branch และ pull request
def g_remote(stage=1, small=False):
    """README 1.6 · 1 = branch อยู่ในเครื่องเท่านั้น · 2 = หลัง git push -u origin exp/oversample
    commit ของ exp/oversample ไม่มีรหัสใน README จึงเขียนว่า commit ใหม่"""
    PH, GAP = 230, 120
    RY, LY = 14, 14 + PH + GAP
    X = "commit ใหม่"
    o = panel(20, RY, 860, PH, "GitHub (remote)", "repository บน internet ชื่อที่ Git ตั้งให้คือ origin", GH, GHS)
    o += panel(20, LY, 860, PH, "devtools (local)", "repository ในเครื่องของเรา", RP, RPS)
    rn = {M1: (120, RY + 178), E3: (310, RY + 178)}
    re_ = [(M1, E3)]
    rt = {E3: [MAIN]}
    ln_ = {M1: (120, LY + 178), E3: (310, LY + 178), X: (560, LY + 178)}
    lt = {E3: [MAIN, OMAIN], X: [("exp/oversample", BR)]}
    lk = {X: "ahead"}
    if stage == 2:
        rn[X] = (560, RY + 178)
        re_.append((E3, X))
        rt[X] = [("exp/oversample", BR)]
        lt[X] = [("exp/oversample", BR), ("origin/exp/oversample", RED)]
        lk = {}
        o += arrow(660, LY - 10, 660, RY + PH + 10, ORANGE, 6, size=20)
        o += t(640, (LY + RY + PH) / 2 + 7, "git push -u origin exp/oversample", 20, "end", "#b35c0a", 700, True)
    else:
        o += r(470, RY + 150, 180, 56, "none", FAINT, 28, 2, "7 6") + t(560, RY + 185, "ยังไม่มี", 18, "middle", "#8b99a8", 600)
        o += arrow(660, LY - 10, 660, RY + PH + 10, FAINT, 3) + t(640, (LY + RY + PH) / 2 + 7, "git push", 20, "end", "#8b99a8", 700, True)
    o += gbody(rn, re_, tags=rt, kinds={X: "new"} if stage == 2 else {}, fs=17, pw=150)
    o += gbody(ln_, [(M1, E3), (E3, X)], tags=lt, head="exp/oversample", kinds=lk, fs=17, pw=150, tfs=15)
    return svg(900, LY + PH + 14, o)


def g_pr(stage=1):
    """README 1.6 · pull request เป็นด่านตรวจก่อนงานเข้า main
    1 = คำขอ · 2 = ตรวจและเขียนความเห็น · 3 = แก้บน branch เดิม · 4 = merge แล้ว"""
    o = panel(20, 30, 400, 440, "exp/oversample", "branch ที่ push ขึ้น GitHub แล้ว", BR, "#eaf1fd")
    o += r(44, 130, 352, 92, "#fff", RED if stage >= 2 else BR, 10, 2.5) + t(62, 164, "คัดลอกแถวก่อนแบ่งข้อมูล", 19, fill=INK, w=600)
    o += t(62, 200, "recall = 0.991", 21, fill=RED if stage >= 2 else INK, w=700, mono=True)
    if stage >= 3:
        o += ln(220, 222, 220, 262, BR, 3) + r(44, 262, 352, 92, "#fff", GREEN, 10, 3) + t(62, 296, "class_weight=\"balanced\"", 18, fill=INK, w=600, mono=True)
        o += t(62, 332, "recall = 0.843", 21, fill=GREEN, w=700, mono=True)
        o += t(220, 400, "commit ใหม่บน branch เดิม", 18, "middle", MUT, 600) + t(220, 428, "เข้า pull request เดิมเอง", 18, "middle", MUT, 600)
    # ด่านตรวจ
    gc = RED if stage == 2 else GREEN if stage >= 3 else ORANGE
    o += r(500, 30, 456, 440, "#fff", gc, 12, 3.5) + r(500, 30, 456, 64, gc, gc, 12, 3) + r(500, 70, 456, 24, gc, "none", 0)
    o += t(524, 72, "Pull request #1", 25, fill="#fff", w=700)
    st = {1: "Open", 2: "Open · มีความเห็น", 3: "Open · แก้แล้ว", 4: "Merged"}[stage]
    o += r(770 - (len(st) > 6) * 50, 44, 170 + (len(st) > 6) * 50, 36, "#fff", "none", 18) + t(855 - (len(st) > 6) * 25, 69, st, 17, "middle", gc, 700)
    o += rich(524, 140, [("base: main", True), ("  ←  ", False), ("compare: exp/oversample", True)], 18, fill=INK, w=600)
    rows = [("ดูว่าบรรทัดใดเปลี่ยน", stage >= 2), ("เขียนความเห็นที่บรรทัดนั้น", stage >= 2), ("ขอให้แก้ก่อนรวม", stage >= 3)]
    for k, (txt, done) in enumerate(rows):
        y = 190 + k * 70
        o += ln(524, y - 22, 932, y - 22, LINE, 1.5)
        o += (tick(548, y + 6, 17) if done else '<circle cx="548" cy="%d" r="15" fill="none" stroke="%s" stroke-width="2.5"/>' % (y + 6, FAINT))
        o += t(582, y + 14, txt, 22, fill=INK if done else MUT, w=600)
    msg = {1: "คำขอให้รวม branch เข้า main", 2: "ยังไม่รวม: main ยังปลอดภัย", 3: "No conflicts with base branch", 4: "Pull request successfully merged"}[stage]
    o += r(524, 396, 408, 52, gc, "none", 8) + t(728, 430, msg, 20, "middle", "#fff", 700)
    # main
    o += panel(1036, 30, 400, 440, "main", "รุ่นที่ทีมยอมรับแล้ว", GREEN, "#eef9f1")
    o += r(1060, 130, 352, 92, "#fff", GREEN, 10, 2.5) + cm(1078, 146, E3, "", 124, 40, 17) + t(1078, 210, "recall = 0.627", 19, fill=INK, w=600, mono=True)
    if stage == 4:
        o += ln(1236, 222, 1236, 262, GREEN, 3) + r(1060, 262, 352, 92, "#fff", ORANGE, 10, 4) + t(1078, 296, "Merge pull request #1", 19, fill=INK, w=700)
        o += t(1078, 332, "recall = 0.843", 21, fill=GREEN, w=700, mono=True)
    o += arrow(426, 250, 494, 250, gc, 5)
    if stage == 4:
        o += arrow(962, 250, 1030, 250, GREEN, 6)
    else:
        o += ln(962, 250, 990, 250, FAINT, 4, "7 6") + cross(1000, 250, 16) if stage == 2 else arrow(962, 250, 1030, 250, FAINT, 3, "7 6")
    return svg(1456, 500, o)


def g_pull(stage=1):
    """README 1.6 และ LAB 2 ขั้นที่ 11 · merge เกิดบน GitHub · git pull ดึงลงมา (รหัสของ merge commit ไม่มีใน README)"""
    PH, GAP = 220, 110
    RY, LY = 14, 14 + PH + GAP
    X = "merge PR #1"
    o = panel(20, RY, 860, PH, "GitHub (remote)", "กด Merge pull request ที่นี่", GH, GHS) + panel(20, LY, 860, PH, "devtools (local)", "repository ในเครื่องของเรา", RP, RPS)
    o += gbody({M1: (120, RY + 168), E3: (310, RY + 168), X: (560, RY + 168)}, [(M1, E3), (E3, X)], tags={X: [MAIN]}, kinds={X: "new"}, fs=17, pw=150)
    if stage == 1:
        o += gbody({M1: (120, LY + 168), E3: (310, LY + 168)}, [(M1, E3)], tags={E3: [MAIN, OMAIN]}, head="main", fs=17, pw=150)
        o += r(485, LY + 140, 150, 56, "none", FAINT, 28, 2, "7 6") + t(560, LY + 175, "ยังไม่มี", 18, "middle", "#8b99a8", 600)
        o += arrow(660, RY + PH + 10, 660, LY - 10, FAINT, 3) + t(640, (LY + RY + PH) / 2 + 7, "git pull", 20, "end", "#8b99a8", 700, True)
    else:
        o += gbody({M1: (120, LY + 168), E3: (310, LY + 168), X: (560, LY + 168)}, [(M1, E3), (E3, X, "hl")], tags={X: [MAIN, OMAIN]}, head="main",
                   kinds={X: "new"}, fs=17, pw=150)
        o += arrow(660, RY + PH + 10, 660, LY - 10, ORANGE, 6, size=20) + t(640, (LY + RY + PH) / 2 + 7, "git pull", 24, "end", "#b35c0a", 700, True)
    return svg(900, LY + PH + 14, o)


# ------------------------------------------------------------------ ทฤษฎี MLOps
def _dot(cx, cy, kind, rad=26):
    if kind == "ok":
        return tick(cx, cy, rad)
    if kind == "bad":
        return cross(cx, cy, rad)
    return '<circle cx="%.1f" cy="%.1f" r="%g" fill="#fff" stroke="%s" stroke-width="3" stroke-dasharray="6 5"/>' % (cx, cy, rad, MUT) + t(cx, cy + 9, "?", 26, "middle", MUT, 700)


def g_exp_main():
    """README 2.1 · ทดลองบน main ตรง ๆ รุ่นที่ใช้ได้ปนกับรุ่นที่ยังไม่รู้ผล"""
    kinds = ["ok", "?", "?", "ok", "?", "?"]
    labs = ["รุ่นที่ใช้ได้", "ลองปรับข้อมูล", "ลองโมเดลใหม่", "รุ่นที่ใช้ได้", "ลองตัววัดใหม่", "ลองอีกแบบ"]
    o = ln(80, 240, 820, 240, RP, 4)
    s, _ = tagbox(820, 150, "main", GREEN)
    o += s
    for k, kd in enumerate(kinds):
        x = 80 + k * 148
        o += _dot(x, 240, kd, 28) + t(x, 304, labs[k], 17, "middle", INK if kd == "ok" else MUT, 600)
    o += r(170, 370, 560, 70, "#fff", RED, 12, 2.5) + t(450, 414, "รุ่นใดคือรุ่นที่ใช้ได้ล่าสุด", 24, "middle", RED, 700)
    return '<svg class="dg" viewBox="0 110 900 360" role="img">%s</svg>' % o


def g_exp_branch(stage=2):
    """README 2.1 · main เป็นรุ่นที่ทีมยอมรับแล้วเสมอ · การทดลองแต่ละแนวอยู่บน branch ของตัวเอง"""
    o = ln(70, 270, 830, 270, GREEN, 5)
    s, _ = tagbox(830, 180, "main", GREEN)
    o += s
    for x in (70, 320, 640):
        o += tick(x, 270, 26)
    o += t(70, 330, "รุ่นที่ยอมรับแล้ว", 17, "middle", MUT, 600)
    # การทดลองที่ได้ผลดี
    o += '<path d="M96 262 C150 262 150 130 210 130 H470 C560 130 560 262 612 262" fill="none" stroke="%s" stroke-width="4"/>' % BR
    for x in (240, 420):
        o += '<circle cx="%d" cy="130" r="20" fill="%s"/>' % (x, BR)
    o += t(330, 92, "การทดลองแนวที่ 1", 20, "middle", BR, 700)
    if stage == 2:
        o += t(330, 182, "ได้ผลดี จึง merge กลับ", 19, "middle", GREEN, 700)
        # การทดลองที่ได้ผลไม่ดี
        o += '<path d="M346 278 C400 278 400 410 460 410 H640" fill="none" stroke="%s" stroke-width="4" stroke-dasharray="9 7"/>' % MUT
        for x in (480, 620):
            o += '<circle cx="%d" cy="410" r="20" fill="#fff" stroke="%s" stroke-width="3" stroke-dasharray="6 5"/>' % (x, MUT)
        o += cross(700, 410, 22) + t(550, 462, "การทดลองแนวที่ 2", 20, "middle", MUT, 700) + t(550, 490, "ได้ผลไม่ดี ทิ้ง branch นั้นไป", 19, "middle", RED, 700)
        o += t(760, 330, "main ไม่ถูกแตะ", 19, "middle", GREEN, 700)
    else:
        o += t(330, 182, "ทดลองบน branch ของตัวเอง", 19, "middle", MUT, 600)
    return '<svg class="dg" viewBox="0 60 900 450" role="img">%s</svg>' % o


def g_grid(mode="base"):
    """README 2.2 · ชุดทดสอบ 400 เรื่อง มีคำร้องเร่งด่วนจริง 80 เรื่อง · หนึ่งช่องแทนหนึ่งเรื่อง
    base = แบ่งกลุ่ม · acc = ถูก 352 ผิด 48 (352 = 0.880 × 400 และ 19 = 48 − 29 คำนวณจากตัวเลขของ README)
    recall = จับได้ 51 พลาด 29 · allno = ตอบไม่เร่งด่วนทุกเรื่อง"""
    S_, X0, X1, Y0 = 23, 30, 200, 120
    OKC, NOC, UR, NU = "#15803d", "#c92a2a", "#e87f1c", "#b9c8dc"
    o = t(X0, 70, "เร่งด่วนจริง", 20, fill="#b35c0a", w=700) + t(X0, 98, "80 เรื่อง", 20, fill="#b35c0a", w=700)
    o += t(X1, 70, "ไม่เร่งด่วน", 20, fill=MUT, w=700) + t(X1, 98, "320 เรื่อง", 20, fill=MUT, w=700)
    for i in range(80):
        c = {"base": UR, "acc": OKC if i < 51 else NOC, "recall": OKC if i < 51 else NOC, "allno": NOC}[mode]
        o += r(X0 + (i % 5) * S_, Y0 + (i // 5) * S_, S_ - 4, S_ - 4, c, "none", 3)
    for i in range(320):
        c = {"base": NU, "acc": "#7fc79a" if i < 301 else "#e59a9a", "recall": "#e3e9ef", "allno": "#7fc79a"}[mode]
        o += r(X1 + (i % 20) * S_, Y0 + (i // 20) * S_, S_ - 4, S_ - 4, c, "none", 3)
    o += r(X0 - 8, Y0 - 8, 5 * S_ + 12, 16 * S_ + 12, "none", UR, 6, 2.5)
    x = 690
    if mode == "base":
        o += t(x, 200, "ชุดทดสอบ", 22, fill=MUT, w=600) + t(x, 250, "400 เรื่อง", 40, fill=RP, w=700)
        o += t(x, 330, "เร่งด่วนจริง", 20, fill="#b35c0a", w=600) + t(x, 370, "80 เรื่อง", 32, fill="#b35c0a", w=700)
    elif mode == "acc":
        o += t(x, 180, "ทำนายถูก", 21, fill=GREEN, w=600) + t(x, 226, "352 เรื่อง", 36, fill=GREEN, w=700)
        o += t(x, 286, "ทำนายผิด", 21, fill=RED, w=600) + t(x, 332, "48 เรื่อง", 36, fill=RED, w=700)
        o += ln(x, 364, 880, 364, LINE, 2) + t(x, 404, "accuracy", 20, fill=MUT, w=600, mono=True) + t(x, 452, "0.880", 44, fill=RP, w=700, mono=True)
    elif mode == "recall":
        o += t(x, 180, "จับได้", 21, fill=GREEN, w=600) + t(x, 226, "51 เรื่อง", 36, fill=GREEN, w=700)
        o += t(x, 286, "พลาด", 21, fill=RED, w=600) + t(x, 332, "29 เรื่อง", 36, fill=RED, w=700)
        o += ln(x, 364, 880, 364, LINE, 2) + t(x, 404, "recall", 20, fill=MUT, w=600, mono=True) + t(x, 452, "0.637", 44, fill=RED, w=700, mono=True)
    else:
        o += t(x, 170, "accuracy", 20, fill=MUT, w=600, mono=True) + t(x, 218, "0.800", 44, fill=RP, w=700, mono=True)
        o += t(x, 250, "ถูก 320 จาก 400", 18, fill=MUT, w=600)
        o += ln(x, 280, 880, 280, LINE, 2) + t(x, 322, "จับคำร้องเร่งด่วนได้", 20, fill=RED, w=600) + t(x, 372, "0 เรื่อง", 40, fill=RED, w=700)
        o += t(x, 404, "พลาดทั้ง 80 เรื่อง", 18, fill=MUT, w=600)
    o += t(X0, 520, "หนึ่งช่องแทนคำร้องหนึ่งเรื่องในชุดทดสอบ ตำแหน่งของช่องเป็นภาพประกอบ", 16, fill=MUT)
    return '<svg class="dg" viewBox="0 30 900 510" role="img">%s</svg>' % o


def _cells(x, y, items, hl=()):
    """แถวของข้อมูล · items = "" (ไม่เร่งด่วน) หรือ ตัวอักษร (แถวเร่งด่วน) · hl = ลำดับที่วงแดง"""
    o = ""
    for k, it in enumerate(items):
        cx = x + k * 26
        o += r(cx, y, 22, 30, ORANGE if it else "#b9c8dc", RED if k in hl else "none", 3, 3.5 if k in hl else 0)
        if it:
            o += t(cx + 11, y + 22, it, 17, "middle", "#fff", 700, True)
    return o


def g_leak(mode="bad", stage=3):
    """README 2.3 · bad = คัดลอกแถวเร่งด่วนก่อนแบ่ง train/test · good = แบ่งก่อน แล้วปรับเฉพาะฝั่ง train
    ภาพประกอบ: 20 แถว (เร่งด่วน 4 แถว A–D) แทนข้อมูลจริง 2,000 แถว"""
    G = [""]
    o = ""

    def step(y, n, a, on=True):
        return num(40, y + 15, n, ORANGE if on else FAINT, 18) + t(70, y + 22, a, 21, fill=INK if on else "#8b99a8", w=700)

    o += step(30, 1, "ข้อมูล") + _cells(190, 30, G * 16 + list("ABCD")) + t(190, 88, "แถวเร่งด่วน 4 แถว จาก 20 แถว", 16, fill=MUT)
    if mode == "bad":
        o += step(150, 2, "คัดลอก", stage >= 2)
        o += t(70, 196, "แถวเร่งด่วน", 17, fill=MUT if stage >= 2 else "#8b99a8", w=600)
        if stage >= 2:
            o += _cells(190, 150, G * 16) + _cells(190 + 16 * 26, 132, list("ABCD")) + _cells(190 + 16 * 26, 166, list("ABCD"))
            o += _cells(190 + 20 * 26 + 8, 132, list("ABCD")) + _cells(190 + 20 * 26 + 8, 166, list("ABCD"))
            o += t(190, 226, "แถวเร่งด่วนรวมเป็น 4 เท่าของเดิม: A, B, C, D อย่างละ 4 แถว", 16, fill=MUT)
            o += arrow(110, 70, 110, 140, MUT, 3)
        o += step(300, 3, "แบ่ง", stage >= 3) + t(70, 346, "train/test", 17, fill=MUT if stage >= 3 else "#8b99a8", w=600, mono=True)
        if stage >= 3:
            o += arrow(110, 210, 110, 290, MUT, 3)
            o += r(180, 280, 432, 120, "#fff", RP, 10, 2.5) + t(196, 306, "train", 17, fill=RP, w=700, mono=True)
            o += _cells(196, 318, G * 12 + list("AAA")) + _cells(196, 356, list("BBBCCCDDD"))
            o += r(636, 280, 244, 120, "#fff", RED, 10, 3) + t(652, 306, "test", 17, fill=RED, w=700, mono=True)
            o += _cells(652, 318, G * 4 + list("ABCD"), hl=(4, 5, 6, 7))
            o += r(180, 426, 700, 60, "#fdf1f1", RED, 10, 2.5) + t(530, 464, "แถวเดียวกันอยู่ทั้งสองฝั่ง: โมเดลเคยเห็นคำตอบของชุดทดสอบแล้ว", 20, "middle", RED, 700)
    else:
        o += step(150, 2, "แบ่ง") + t(70, 196, "train/test", 17, fill=MUT, w=600, mono=True) + arrow(110, 70, 110, 140, MUT, 3)
        o += r(180, 130, 432, 84, "#fff", RP, 10, 2.5) + t(196, 156, "train", 17, fill=RP, w=700, mono=True) + _cells(196, 168, G * 12 + list("ABC"))
        o += r(636, 130, 244, 84, "#fff", GREEN, 10, 3) + t(652, 156, "test", 17, fill=GREEN, w=700, mono=True) + _cells(652, 168, G * 4 + ["D"])
        o += step(300, 3, "ปรับเฉพาะ", stage >= 3) + t(70, 346, "ฝั่ง train", 17, fill=MUT if stage >= 3 else "#8b99a8", w=600)
        if stage >= 3:
            o += arrow(110, 210, 110, 290, MUT, 3)
            o += r(180, 280, 432, 120, "#fff", RP, 10, 2.5) + t(196, 306, "train", 17, fill=RP, w=700, mono=True)
            o += _cells(196, 318, G * 12 + list("ABC"), hl=(12, 13, 14)) + t(196, 384, "class_weight=\"balanced\"", 17, fill=RP, w=600, mono=True)
            o += r(636, 280, 244, 120, "#fff", GREEN, 10, 3) + t(652, 306, "test", 17, fill=GREEN, w=700, mono=True)
            o += _cells(652, 318, G * 4 + ["D"]) + t(652, 384, "ไม่ถูกแตะ", 17, fill=GREEN, w=700)
            o += r(180, 426, 700, 60, "#eef9f1", GREEN, 10, 2.5) + t(530, 464, "ชุดทดสอบไม่ถูกแตะ: ผลวัดเชื่อได้", 20, "middle", GREEN, 700)
    o += t(30, 530, "ภาพประกอบ: หนึ่งช่องแทนหนึ่งแถว ลดขนาดจากข้อมูลจริง 2,000 แถว ตำแหน่งของช่องเป็นตัวอย่าง", 16, fill=MUT)
    return svg(900, 550, o)


RES = [("โมเดลบน main ตอนเริ่ม LAB 2", "ปรับสเกลแล้ว test_size=0.25", 0.882, 0.627, RP, ""),
       ("คัดลอกแถวก่อนแบ่งข้อมูล + RandomForest", "", 0.937, 0.991, RED, "รั่ว"),
       ("ใช้ class_weight=\"balanced\" ไม่คัดลอกแถว", "", 0.854, 0.843, GREEN, "ไม่รั่ว")]


def g_bars(n=3):
    """README 2.3 · ตารางผลของ 3 วิธี (accuracy และ recall)"""
    o = ""
    for k, (name, sub, acc, rec, col, flag) in enumerate(RES):
        y = 30 + k * 176
        if k >= n:
            o += r(20, y, 860, 150, "none", FAINT, 10, 2, "8 6")
            continue
        o += r(20, y, 860, 150, "#fff", col, 10, 2.5) + t(40, y + 36, name, 21, fill=col, w=700)
        if flag:
            w = vis(flag) * 12 + 28
            o += r(860 - w, y + 12, w, 32, col, "none", 16) + t(860 - w / 2, y + 35, flag, 18, "middle", "#fff", 700)
        elif sub:
            o += t(860, y + 36, sub, 16, "end", MUT, 500)
        for j, (lab, v) in enumerate((("accuracy", acc), ("recall", rec))):
            yy = y + 62 + j * 42
            o += t(40, yy + 22, lab, 18, fill=MUT, w=600, mono=True) + r(160, yy, 560, 30, "#eef2f5", "none", 4)
            o += r(160, yy, 560 * v, 30, col if j else "#8b9bb5", "none", 4) + t(740, yy + 24, "%.3f" % v, 24, fill=col if j else INK, w=700, mono=True)
    return svg(900, 560, o)


def g_generated():
    """README 2.4 · result.txt ถูกเขียนโดย train.py ถ้า conflict ให้แก้ train.py แล้วรันใหม่"""
    o = chip(30, 90, "train.py", "", 200, 54, False, 21) + arrow(240, 117, 318, 117, MUT, 3)
    o += r(326, 84, 250, 66, "#0e1a2b", "none", 8) + t(451, 125, "python train.py", 20, "middle", "#ffd28a", 700, True)
    o += arrow(584, 117, 662, 117, MUT, 3) + chip(670, 90, "result.txt", "", 200, 54, False, 21)
    o += t(450, 60, "result.txt ถูกเขียนโดย train.py", 21, "middle", RP, 700)
    o += ln(30, 200, 870, 200, LINE, 2)
    o += r(30, 240, 400, 250, "#fff", RED, 12, 2.5) + cross(68, 278, 20) + t(100, 286, "เลือกตัวเลขด้วยมือ", 22, fill=RED, w=700)
    for k, l in enumerate(("<<<<<<< HEAD", "recall = 0.627", "=======", "recall = 0.636", ">>>>>>> exp/test-size-30")):
        o += t(56, 334 + k * 32, l, 17, fill=MUT if k in (0, 2, 4) else INK, w=600, mono=True)
    o += r(470, 240, 400, 250, "#fff", GREEN, 12, 2.5) + tick(508, 278, 20) + t(540, 286, "แก้โค้ด แล้วรันใหม่", 22, fill=GREEN, w=700)
    o += num(504, 340, 1, ST, 16) + rich(532, 347, [("แก้ ", False), ("train.py", True), (" ให้ถูกก่อน", False)], 19)
    o += num(504, 390, 2, ST, 16) + rich(532, 397, [("python train.py", True)], 19)
    o += num(504, 440, 3, ST, 16) + rich(532, 447, [("result.txt", True), (" ถูกสร้างใหม่ตรงกับโค้ด", False)], 19)
    return svg(900, 520, o)


# ------------------------------------------------------------------ Git ช่วยงาน ML ตรงไหน (จับคู่ทีละข้อ)
QA = [("ทดลองโดยไม่ทำให้รุ่นที่ใช้อยู่เสียหาย", [("branch ต่อหนึ่งการทดลอง", False)], "LAB 1"),
      ("นำการทดลองที่ได้ผลเข้ารุ่นหลัก", [("git merge", True)], "LAB 1"),
      ("รวมงานของหลายคนที่ทำพร้อมกัน", [("merge แบบ 3-way", False)], "LAB 1"),
      ("สองคนตั้งค่าไม่ตรงกัน", [("conflict บังคับให้ทีมตัดสิน", False)], "LAB 2"),
      ("ตรวจหาความผิดพลาดก่อนโมเดลเข้ารุ่นหลัก", [("pull request และความเห็นรายบรรทัด", False)], "LAB 2")]


def pairs(rows, n, heads, lw=640):
    o = t(30, 34, heads[0], 20, fill=WD, w=700) + t(lw + 150, 34, heads[1], 20, fill=RP, w=700)
    step = 560.0 / len(rows)
    bh = step - 24
    for k, (q, ans, lab) in enumerate(rows):
        y = 54 + k * step
        cur, done = k == n - 1, k < n
        o += r(20, y, lw, bh, "#fff", ORANGE if cur else WD, 10, 4 if cur else 2) + num(60, y + bh / 2, k + 1, ORANGE if cur else WD, 20)
        o += t(96, y + bh / 2 + 9, q, 23, fill=INK, w=600)
        x2 = lw + 138
        if done:
            o += arrow(lw + 26, y + bh / 2, x2 - 8, y + bh / 2, ORANGE if cur else RP, 5 if cur else 3)
            o += r(x2, y, 1436 - x2, bh, "#fff" if not cur else "#fff8ef", ORANGE if cur else RP, 10, 4 if cur else 2)
            o += rich(x2 + 22, y + bh / 2 + 9, ans, 22, fill=INK, w=500)
            if lab:
                o += r(1316, y + bh / 2 - 17, 104, 34, RP, "none", 17) + t(1368, y + bh / 2 + 6, lab, 16, "middle", "#fff", 700)
        else:
            o += r(x2, y, 1436 - x2, bh, "none", FAINT, 10, 2, "8 6")
    return svg(1456, 620, o)


def match(n):
    return pairs(QA, n, ("สิ่งที่ต้องการในงาน ML", "Git ตอบด้วย"))


def no_help():
    """README หัวข้อ 3 · Git แสดงว่าบรรทัดใดเปลี่ยน แต่ไม่บอกว่าถูกหลัก ML หรือไม่"""
    o = r(20, 30, 860, 200, "#0e1a2b", "none", 12) + t(44, 68, "Files changed · train.py", 17, fill="#8ea3c4", w=600)
    for k, l in enumerate(('+urgent_rows = df[df["urgent"] == 1]', '+df = pd.concat([df, urgent_rows, urgent_rows, urgent_rows], ignore_index=True)')):
        o += r(30, 92 + k * 50, 840, 42, "#16482b", "none", 4) + t(44, 120 + k * 50, l, 15.5, fill="#9af0bf", w=600, mono=True, extra=' xml:space="preserve"')
    o += t(44, 214, " X_train, X_test, y_train, y_test = train_test_split(...)", 15.5, fill="#b6c4dc", mono=True, extra=' xml:space="preserve"')
    o += r(20, 270, 410, 210, "#fff", GREEN, 12, 2.5) + tick(60, 312, 20) + t(92, 320, "Git บอกได้", 24, fill=GREEN, w=700)
    o += t(44, 376, "บรรทัดใดเปลี่ยน", 22, fill=INK, w=600) + t(44, 412, "ใครเปลี่ยน และเมื่อไร", 22, fill=INK, w=600)
    o += r(470, 270, 410, 210, "#fff", RED, 12, 2.5) + cross(510, 312, 20) + t(542, 320, "Git ไม่บอก", 24, fill=RED, w=700)
    o += t(494, 376, "การเปลี่ยนนั้นถูกหลัก ML หรือไม่", 22, fill=INK, w=600) + t(494, 412, "ต้องมีคนอ่านโค้ด", 22, fill=RED, w=700)
    return svg(900, 500, o)


# ------------------------------------------------------------------ สถานการณ์
def g_report():
    """README หัวข้อ 4 · รายงานว่าได้ accuracy 0.880 แต่คำร้องเร่งด่วนหลุดไปเกินหนึ่งในสาม (ตัวเลข 51 และ 29 จากหัวข้อ 2.2)"""
    o = r(30, 40, 400, 190, "#fff", RP, 12, 2.5) + t(54, 84, "รายงานของทีม ML", 21, fill=RP, w=700)
    o += sterm(54, 110, 352, [("$ cat result.txt", "#ffd28a"), "accuracy = 0.880"], size=21)
    o += r(470, 40, 400, 190, "#fff", RED, 12, 2.5) + t(494, 84, "หัวหน้าทีมบริการลูกค้าแจ้งว่า", 21, fill=RED, w=700)
    o += t(494, 140, "คำร้องเร่งด่วนหลุดไป", 25, fill=INK, w=700) + t(494, 182, "เกินหนึ่งในสาม", 25, fill=RED, w=700)
    o += t(30, 300, "คำร้องเร่งด่วนจริง 80 เรื่องในชุดทดสอบ", 20, fill=INK, w=600)
    for i in range(80):
        o += r(30 + (i % 40) * 21, 322 + (i // 40) * 34, 17, 28, GREEN if i < 51 else RED, "none", 3)
    o += '<path d="M30 400 v12 h%d v-12" fill="none" stroke="%s" stroke-width="3"/>' % (40 * 21 - 4, MUT)
    o += t(30, 452, "จับได้ 51 เรื่อง", 22, fill=GREEN, w=700) + t(870, 452, "หลุด 29 เรื่อง", 22, "end", RED, 700)
    return svg(900, 480, o)


def g_roles():
    """README หัวข้อ 4 · งานของคุณกับงานของเพื่อน และ branch ที่จะใช้ใน LAB"""
    o = r(20, 215, 860, 90, "#eef9f1", GREEN, 12, 3)
    s, _ = tagbox(90, 247, "main", GREEN, "", 18)
    o += s + t(160, 268, "ต้องใช้งานได้ตลอดเวลา", 24, fill=GREEN, w=700)
    o += r(20, 20, 860, 170, "#fff", RP, 12, 2.5) + t(44, 62, "คุณ", 26, fill=RP, w=700)
    o += r(20, 330, 860, 200, "#fff", GH, 12, 2.5) + t(44, 372, "เพื่อน", 26, fill=GH, w=700)
    mine = [("fix/scaling", "แก้ ConvergenceWarning"), ("metric/recall", "เพิ่มการวัด recall")]
    for k, (b, what) in enumerate(mine):
        x = 150 + k * 360
        s, _ = tagbox(x + 150, 50, b, BR, "", 18)
        o += s + t(x + 150, 116, what, 21, "middle", INK, 600) + arrow(x + 150, 140, x + 150, 208, BR, 3)
    theirs = [("docs/data-columns", "เขียนเอกสารอธิบายข้อมูล"), ("exp/test-size-30", "ลอง test_size=0.3"), ("exp/oversample", "ลองวิธีเพิ่ม recall")]
    for k, (b, what) in enumerate(theirs):
        x = 30 + k * 284
        s, _ = tagbox(x + 142, 440, b, BR, "", 17)
        o += s + t(x + 142, 502, what, 19, "middle", INK, 600) + arrow(x + 142, 432, x + 142, 312, BR, 3)
    return svg(900, 550, o)


SIT = [("LAB 1 ก · แก้คำเตือนโดยไม่แตะ main จนรู้ว่าได้ผล", [("branch แล้ว merge แบบ fast-forward", False)], ""),
       ("LAB 1 ข · สองคนทำงานในเวลาเดียวกัน", [("merge แบบ 3-way", False)], ""),
       ("LAB 2 ก · สองคนตั้ง test_size ในบรรทัดเดียวกันเป็นคนละค่า", [("แก้ conflict", False)], ""),
       ("LAB 2 ข · recall ขึ้นจาก 0.627 เป็น 0.991 ต้องมีคนตรวจก่อน", [("pull request", False)], "")]


def labmap():
    return pairs(SIT, 4, ("สถานการณ์ใน LAB", "สิ่งที่ได้ฝึก"), lw=830)


# ------------------------------------------------------------------ แผนภาพประกอบขั้นของ LAB
def g_tabs():
    """LAB 1 ข้อควรระวัง · แท็บ train.py ที่เปิดค้างไว้ยังแสดงเนื้อหาเดิมหลัง git switch"""
    o = r(20, 30, 390, 200, "#fff", MUT, 12, 2.5) + r(20, 30, 390, 50, "#eef2f5", MUT, 12, 2.5) + r(20, 60, 390, 20, "#eef2f5", "none", 0)
    o += t(42, 63, "แท็บ train.py ที่เปิดค้างไว้", 19, fill=MUT, w=700) + t(42, 130, "เนื้อหาของ branch เดิม", 22, fill=INK, w=700)
    o += t(42, 176, "JupyterLab ยังไม่โหลดไฟล์ใหม่", 18, fill=MUT)
    o += t(450, 146, "≠", 54, "middle", RED, 700)
    o += r(490, 30, 390, 200, "#fff", RP, 12, 2.5) + r(490, 30, 390, 50, RPS, RP, 12, 2.5) + r(490, 60, 390, 20, RPS, "none", 0)
    o += t(512, 63, "ไฟล์ในโฟลเดอร์", 19, fill=RP, w=700) + t(512, 130, "รุ่นของ branch ใหม่", 22, fill=INK, w=700)
    o += rich(512, 176, [("เปลี่ยนแล้วหลัง ", False), ("git switch", True), (" หรือ ", False), ("git merge", True)], 18, fill=MUT)
    o += r(210, 290, 480, 210, "#fff", ORANGE, 12, 3) + t(236, 334, "File Changed", 24, fill=INK, w=700)
    o += t(236, 372, "กล่องที่ JupyterLab อาจแสดง", 18, fill=MUT)
    o += r(236, 408, 200, 60, GREEN, "none", 8) + t(336, 447, "Revert", 24, "middle", "#fff", 700) + tick(236, 408, 16)
    o += r(464, 408, 200, 60, "#fff", RED, 8, 2.5) + t(564, 447, "Overwrite", 24, "middle", RED, 700) + cross(664, 408, 16)
    return svg(900, 520, o)


def g_pushmain():
    """LAB 2 ขั้นที่ 5 · git push ส่ง main ขึ้น GitHub: 37100a4..3e369df"""
    PH, GAP = 220, 110
    RY, LY = 14, 14 + PH + GAP
    o = panel(20, RY, 860, PH, "GitHub (remote)", "origin", GH, GHS) + panel(20, LY, 860, PH, "devtools (local)", "repository ในเครื่องของเรา", RP, RPS)
    o += gbody({M1: (160, RY + 168), E3: (420, RY + 168)}, [(M1, E3, "hl")], tags={E3: [MAIN]}, kinds={E3: "new"}, fs=18, pw=150)
    o += gbody({M1: (160, LY + 168), E3: (420, LY + 168)}, [(M1, E3)], tags={E3: [MAIN, OMAIN]}, head="main", fs=18, pw=150)
    o += arrow(660, LY - 10, 660, RY + PH + 10, ORANGE, 6, size=20) + t(640, (LY + RY + PH) / 2 + 7, "git push", 24, "end", "#b35c0a", 700, True)
    return svg(900, LY + PH + 14, o)


def g_step1():
    """LAB 2 ขั้นที่ 1 · เพื่อนลอง test_size=0.3 บน exp/test-size-30"""
    nodes = {"…": (50, 200), M1: (190, 200), T7: (470, 200)}
    extra = r(560, 150, 320, 100, "#eaf1fd", BR, 12, 2.5) + t(720, 212, "test_size=0.3", 30, "middle", BR, 700, True)
    return graph(nodes, [("…", M1), (M1, T7, "hl")], tags={M1: [MAIN], T7: [("exp/test-size-30", BR)]}, head="exp/test-size-30", below=(M1,),
                 kinds={T7: "new"}, extra=extra, vb="0 60 900 250", headside="left")


def cover_art():
    """ลายประกอบหน้าปกและหน้าคั่น: กราฟที่แยกแล้วรวม (b37feed → 1cf15f8 / 3023e05 → 37100a4)"""
    pts = {B3: (90, 300), C1: (330, 170), D3: (330, 430), M1: (570, 300)}
    o = ""
    for a, b in ((B3, C1), (B3, D3), (C1, M1), (D3, M1)):
        (ax, ay), (bx, by) = pts[a], pts[b]
        mx = (ax + bx) / 2
        o += '<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f" fill="none" stroke="#7fe3dc" stroke-width="4" opacity=".7"/>' % (ax + 75, ay, mx, ay, mx, by, bx - 75, by)
    for h_, (x, y) in pts.items():
        o += r(x - 75, y - 25, 150, 50, "#e87f1c" if h_ == M1 else "#0f8f8c", "#ffffff", 25, 2, op=.95) + t(x, y + 8, h_, 19, "middle", "#fff", 700, True)
    o += r(535, 232, 70, 28, "#15803d", "none", 4) + t(570, 252, "main", 16, "middle", "#fff", 700, True)
    return '<svg class="dg art" viewBox="0 0 700 560" aria-hidden="true">%s</svg>' % o


# ------------------------------------------------------------------ widget (DOM + JavaScript เล็กน้อย ไม่ใช้ไลบรารี ไม่ใช้เครือข่าย)
def w_branch():
    return ('<div class="wg" id="w-branch"><div class="wl"><div class="wbar"><button class="wbtn" data-a="new">git switch -c fix/scaling</button>'
            '<button class="wbtn" data-a="commit">git commit</button><button class="wbtn" data-a="sw">git switch main</button>'
            '<button class="wbtn" data-a="merge">git merge fix/scaling</button><button class="wbtn" data-a="del">git branch -d fix/scaling</button>'
            '<button class="wbtn alt" data-a="reset">เริ่มใหม่</button></div>'
            '<div class="plot"><svg class="dg" viewBox="0 0 800 330" role="img"><g class="gx"></g></svg></div><div class="wmsg"></div></div>'
            '<div class="wr"><div class="lbl2">Terminal <span>ข้อความจำลองตามรูปแบบจริงของ Git</span></div><pre class="term"></pre></div></div>')


def w_conflict():
    return ('<div class="wg" id="w-conflict"><div class="wtop"><div class="lbl2">train.py <span>บรรทัดที่ 15 ถึง 21 หลัง git merge exp/test-size-30</span></div>'
            '<pre class="term file"></pre></div><div class="wrow"><div class="wl"><div class="wbar"><button class="wbtn th" data-a="a">เก็บ <span>test_size=0.25</span></button>'
            '<button class="wbtn th" data-a="b">เก็บ <span>test_size=0.3</span></button><button class="wbtn" data-a="run">python train.py</button>'
            '<button class="wbtn" data-a="add">git add train.py result.txt</button><button class="wbtn" data-a="commit">git commit --no-edit</button>'
            '<button class="wbtn alt" data-a="reset">เริ่มใหม่</button></div><div class="wmsg"></div></div>'
            '<div class="wr"><div class="lbl2">Terminal <span>ข้อความจำลองตามรูปแบบจริงของ Git</span></div><pre class="term out"></pre></div></div></div>')


def w_metric():
    return ('<div class="wg" id="w-metric"><div class="wl"><div class="wbar"><button class="wbtn th" data-a="m1">โมเดลตอนจบ Week 02</button>'
            '<button class="wbtn th" data-a="m0">โมเดลที่ตอบ "ไม่เร่งด่วน" ทุกเรื่อง</button><button class="wbtn alt" data-a="reset">เริ่มใหม่</button></div>'
            '<div class="mgrid"><div class="mcol u"><h5>เร่งด่วนจริง 80 เรื่อง</h5><div class="cells cu"></div></div>'
            '<div class="mcol n"><h5>ไม่เร่งด่วน 320 เรื่อง</h5><div class="cells cn"></div></div></div>'
            '<div class="mleg"><span><i class="k1"></i>เร่งด่วน: จับได้</span><span><i class="k2"></i>เร่งด่วน: พลาด</span>'
            '<span><i class="k3"></i>ไม่เร่งด่วน: ทำนายถูก</span><span><i class="k4"></i>ไม่เร่งด่วน: ทำนายผิด</span></div></div>'
            '<div class="wr"><div class="mbox a"><div class="mh">accuracy <span>ทำนายถูกกี่เรื่องจากทั้งหมด</span></div><div class="mv"></div><div class="mf"></div></div>'
            '<div class="mbox r"><div class="mh">recall <span>คำร้องเร่งด่วนจริง โมเดลจับได้กี่เรื่อง</span></div><div class="mv"></div><div class="mf"></div></div>'
            '<div class="wmsg"></div></div></div>')


def w_leak():
    return ('<div class="wg" id="w-leak"><div class="wl"><div class="wbar"><button class="wbtn th" data-a="main">โมเดลบน <span>main</span></button>'
            '<button class="wbtn th" data-a="leak">คัดลอกแถวก่อนแบ่งข้อมูล</button><button class="wbtn th" data-a="bal">แบ่งก่อน แล้วใช้ <span>class_weight</span></button></div>'
            '<div class="lflow"></div><div class="lsets"><div class="lset tr"><h5>train</h5><div class="cells"></div></div>'
            '<div class="lset te"><h5>test</h5><div class="cells"></div></div></div>'
            '<div class="whint">ภาพประกอบ: หนึ่งช่องแทนหนึ่งแถว ช่องสีส้มคือแถวเร่งด่วน ตัวอักษรเดียวกันคือแถวเดียวกัน</div></div>'
            '<div class="wr"><div class="mbox a"><div class="mh">accuracy</div><div class="mv"></div><div class="mbar"><i></i></div></div>'
            '<div class="mbox r"><div class="mh">recall</div><div class="mv"></div><div class="mbar"><i></i></div></div><div class="wmsg"></div></div></div>')


def w_pr():
    btns = [("push", "git push -u origin exp/oversample", ""), ("open", "Compare &amp; pull request", " th"), ("review", "เขียนความเห็นที่บรรทัด 12", " th"),
            ("fix", "แก้บน branch เดิม แล้ว git push", " th"), ("merge", "Merge pull request", " th"), ("pull", "git pull", "")]
    return ('<div class="wg" id="w-pr"><div class="wl"><div class="wbar">%s<button class="wbtn alt" data-a="reset">เริ่มใหม่</button></div>'
            '<div class="site gh"><h5>GitHub (remote) <span>origin</span></h5><div class="prow"></div></div>'
            '<div class="site lo"><h5>devtools (local)</h5><div class="prow"></div></div></div>'
            '<div class="wr"><div class="prcard"></div><div class="wmsg"></div></div></div>') % "".join(
        '<button class="wbtn%s" data-a="%s">%s</button>' % (c, a, s) for a, s, c in btns)


WCSS = r"""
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
.wbtn.next{box-shadow:0 0 0 4px #ffd28a}
.whint,.wmsg{font-size:.8em;color:#5b6b80;line-height:1.45;min-height:1.45em}
.wmsg b{color:#12305e}.wmsg code{font-size:.9em}.wmsg .okx{color:#15803d;font-weight:700}.wmsg .nox{color:#c92a2a;font-weight:700}
.lbl2{font-size:.74em;font-weight:700;color:#12305e;font-family:var(--mono)}
.lbl2 span{font-family:var(--font);font-weight:500;color:#5b6b80;margin-left:.6em}
.term{margin:0;flex:1 1 0;min-height:0;background:#0e1a2b;color:#dbe7ff;font-family:var(--mono);font-size:.62em;line-height:1.55;white-space:pre-wrap;overflow-wrap:anywhere;padding:.8em 1em;tab-size:8;overflow:hidden}
.term .g{color:#86e3ae}.term .r{color:#ff9b9b}.term .y{color:#ffd28a}.term .c{color:#8fd3ff}.term .d{color:#8ea3c4}
.plot{flex:1 1 0;min-height:0;display:flex}.plot svg{width:100%;height:100%}
.site{flex:1 1 0;min-height:0;border:2.5px solid var(--c);background:var(--s);border-radius:12px;padding:.4em .7em .6em;display:flex;flex-direction:column;gap:.3em}
.site h5{margin:0;font:700 .78em var(--mono);color:var(--c)}.site h5 span{font-weight:500;color:#5b6b80;margin-left:.6em}
.site.gh{--c:#5b3fa6;--s:#f1ecfa}.site.lo{--c:#12305e;--s:#e9eef7}
#w-branch .wl{flex:1.5 1 0}#w-branch .wbtn{font-size:.7em}#w-branch .term{font-size:.58em}
#w-branch .wmsg{min-height:2.9em}
#w-conflict{flex-direction:column;gap:.6em}#w-conflict .wtop{flex:none;display:flex;flex-direction:column;gap:.3em}
#w-conflict .wrow{flex:1 1 0;min-height:0;display:flex;gap:28px}#w-conflict .wl{flex:1 1 0}#w-conflict .wr{flex:1.1 1 0}#w-conflict .wbtn{font-size:.74em}
#w-conflict .term.file{flex:0 0 auto;font-size:.6em;white-space:pre;line-height:1.7}
#w-conflict .term.file .mk{background:#5a3a10;color:#ffd28a;display:inline-block;width:100%}
#w-conflict .term.file .ha{background:#17432b;color:#9af0bf;display:inline-block;width:100%}
#w-conflict .term.file .hb{background:#1c3566;color:#a9c8ff;display:inline-block;width:100%}
#w-conflict .term.file .ln{color:#6f84a6}
#w-conflict .term.out{font-size:.62em}#w-conflict .wmsg{min-height:4.4em;font-size:.86em}
.mgrid{flex:1 1 0;min-height:0;display:flex;gap:22px;align-items:flex-start}
.mcol h5{margin:0 0 .35em;font-size:.78em;font-weight:700}.mcol.u h5{color:#b35c0a}.mcol.n h5{color:#5b6b80}
.mcol .cells{display:grid;gap:3px}.mcol.u .cells{grid-template-columns:repeat(5,var(--cs))}.mcol.n .cells{grid-template-columns:repeat(20,var(--cs))}
#w-metric{--cs:calc(19px*var(--fs,1))}
.mcol .cells i{width:var(--cs);height:var(--cs);border-radius:3px;background:#d9e1ea;display:block}
.mcol.u .cells i{background:#f3c99a}
#w-metric .cells i.k1,.mleg i.k1{background:#15803d}#w-metric .cells i.k2,.mleg i.k2{background:#c92a2a}#w-metric .cells i.k3,.mleg i.k3{background:#7fc79a}#w-metric .cells i.k4,.mleg i.k4{background:#e59a9a}
.mleg{display:flex;flex-wrap:wrap;gap:.3em 1.2em;font-size:.7em;color:#3b4a5e}.mleg span{display:flex;align-items:center;gap:.4em}
.mleg i{width:.9em;height:.9em;border-radius:3px;display:inline-block}
.mbox{border:2.5px solid var(--c);border-radius:12px;background:#fff;padding:.5em .8em;display:flex;flex-direction:column;gap:.1em}
.mbox.a{--c:#12305e}.mbox.r{--c:#b4530a}
.mbox .mh{font:700 .86em var(--mono);color:var(--c)}.mbox .mh span{font-family:var(--font);font-weight:500;font-size:.84em;color:#5b6b80;margin-left:.5em}
.mbox .mv{font:700 2.1em var(--mono);color:var(--c);line-height:1.15}.mbox .mf{font:500 .74em var(--mono);color:#3b4a5e}
.mbar{height:.7em;background:#eef2f5;border-radius:4px;overflow:hidden}.mbar i{display:block;height:100%;background:var(--c);width:0}
#w-metric .wl{flex:1.7 1 0}#w-metric .wmsg{min-height:4.4em}#w-metric .wbtn{font-size:.74em}
#w-leak .wl{flex:1.45 1 0;gap:.9em;justify-content:center}#w-leak .wr{justify-content:center}#w-leak .wbtn{font-size:.74em}#w-leak .wmsg{min-height:5.8em}
.lflow{display:flex;align-items:center;gap:.5em;flex-wrap:wrap;font-size:.8em;font-weight:600;color:#12305e}
.lflow span{border:2px solid #12305e;border-radius:8px;padding:.25em .7em;background:#fff}.lflow span.w{border-color:#c92a2a;color:#c92a2a;background:#fdf1f1}
.lflow span.k{border-color:#15803d;color:#15803d;background:#eef9f1}.lflow b{color:#5b6b80}
.lsets{display:flex;gap:16px;align-items:stretch}
.lset{border:2.5px solid var(--c);border-radius:12px;background:#fff;padding:.4em .7em .7em}.lset.tr{--c:#12305e;flex:3 1 0}.lset.te{--c:#0b7f7c;flex:1.25 1 0}
.lset h5{margin:0 0 .3em;font:700 .78em var(--mono);color:var(--c)}
.lset .cells{display:flex;flex-wrap:wrap;gap:4px}
.lset .cells i{width:1.75em;height:2.2em;border-radius:3px;background:#b9c8dc;display:flex;align-items:center;justify-content:center;font:700 1em var(--mono);color:#fff;font-style:normal;border:3px solid transparent}
.lset .cells i.u{background:#e87f1c}.lset .cells i.dup{border-color:#c92a2a}.lset .cells i.hv{border-color:#12305e}
.prow{flex:1;display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.bchip{border:2.5px solid var(--b);border-radius:10px;background:#fff;padding:.3em .7em;display:flex;flex-direction:column;gap:.1em;min-width:9.5em}
.bchip b{font:700 .74em var(--mono);color:var(--b)}.bchip span{font:600 .7em var(--mono);color:#1c2533}
.bchip.m{--b:#15803d}.bchip.x{--b:#1d5fd0}.bchip.new{box-shadow:0 0 0 4px #ffd28a}.bchip span.bad{color:#c92a2a}.bchip span.ok{color:#15803d}
.bchip.none{--b:#b8c4d0;border-style:dashed;background:none}.bchip.none b,.bchip.none span{color:#8b99a8}
.prcard{border:3px solid var(--c,#b8c4d0);border-radius:12px;background:#fff;padding:.5em .8em;display:flex;flex-direction:column;gap:.25em;min-height:8.2em}
.prcard h5{margin:0;font-size:.9em;color:var(--c,#8b99a8)}.prcard .pst{align-self:flex-start;font-size:.7em;font-weight:700;color:#fff;background:var(--c);border-radius:999px;padding:.1em .8em}
.prcard p{margin:0;font-size:.74em;line-height:1.45;color:#3b4a5e}.prcard code{font-size:.9em}
#w-pr .wl{flex:1.6 1 0}#w-pr .wbtn{font-size:.68em}#w-pr .wmsg{min-height:5.8em}
"""

WJS = r"""
(function(){
  const $=(r,s)=>r.querySelector(s), $$=(r,s)=>[...r.querySelectorAll(s)];
  const E=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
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

  /* 1 · สนามทดลอง branch และ merge (commit ใช้ชื่อ C1, C2, ... เพราะเป็นการทดลองอิสระ ไม่ใช่ commit ของ LAB) */
  (function(){ const w=document.getElementById('w-branch'); if(!w) return; const F='fix/scaling', MAX=9; let s;
    const init=()=>({c:[{id:'C1',p:[],row:0},{id:'C2',p:[0],row:0}],main:1,fix:null,head:'main',n:2,m:0,log:[],
      msg:'เริ่มต้น: <code>main</code> มี 2 commit และ HEAD ชี้ที่ <code>main</code> ลองสร้าง branch แล้ว commit ดู'});
    const anc=(a,b)=>{ const st=[b], seen=new Set(); while(st.length){ const x=st.pop(); if(x===a) return true; if(seen.has(x)) continue; seen.add(x); s.c[x].p.forEach(p=>st.push(p)); } return false; };
    const X=i=>50+i*86, Y=r=>r?232:104;
    function tag(cx,y,txt,col,head){ const wd=txt.length*9.6+16; let o='<rect x="'+(cx-wd/2)+'" y="'+y+'" width="'+wd+'" height="26" rx="4" fill="'+col+'"/><text x="'+cx+'" y="'+(y+19)+'" font-size="16" text-anchor="middle" fill="#fff" font-weight="700" class="m">'+txt+'</text>';
      if(head) o+='<rect x="'+(cx-31)+'" y="'+(y<Y(0)?y-30:y+30)+'" width="62" height="26" rx="4" fill="#e87f1c"/><text x="'+cx+'" y="'+((y<Y(0)?y-30:y+30)+19)+'" font-size="16" text-anchor="middle" fill="#fff" font-weight="700" class="m">HEAD</text>';
      return o; }
    function draw(){
      let o='';
      s.c.forEach((c,i)=>c.p.forEach(p=>{ o+='<line x1="'+X(p)+'" y1="'+Y(s.c[p].row)+'" x2="'+X(i)+'" y2="'+Y(c.row)+'" stroke="#12305e" stroke-width="4"/>'; }));
      s.c.forEach((c,i)=>{ o+='<circle cx="'+X(i)+'" cy="'+Y(c.row)+'" r="26" fill="'+(c.mg?'#e87f1c':'#12305e')+'"/><text x="'+X(i)+'" y="'+(Y(c.row)+7)+'" font-size="18" text-anchor="middle" fill="#fff" font-weight="700" class="m">'+c.id+'</text>'; });
      o+=tag(X(s.main),Y(s.c[s.main].row)-62,'main','#15803d',s.head==='main');
      if(s.fix!==null) o+=tag(X(s.fix),Y(s.c[s.fix].row)+36,F,'#1d5fd0',s.head==='fix');
      $(w,'.gx').innerHTML=o;
      $(w,'.term').innerHTML=s.log.length?s.log.slice(-5).map(l=>'<span class="y">$ '+E(l[0])+'</span>\n'+l[1]).join('\n'):'<span class="d">กดปุ่มคำสั่งด้านซ้าย</span>';
      $(w,'.wmsg').innerHTML=s.msg;
      const sw=$(w,'[data-a=sw]'); sw.textContent='git switch '+(s.head==='main'?F:'main');
      $(w,'[data-a=new]').disabled=s.fix!==null; sw.disabled=s.fix===null; $(w,'[data-a=merge]').disabled=s.fix===null; $(w,'[data-a=del]').disabled=s.fix===null;
      $(w,'[data-a=commit]').disabled=s.c.length>=MAX;
    }
    bind(w,a=>{
      if(a==='reset'){ s=init(); draw(); return; }
      const cur=s.head==='main'?'main':F;
      if(a==='new'){ s.fix=s[s.head]; s.head='fix'; s.log.push(['git switch -c '+F,"Switched to a new branch '"+F+"'"]); s.msg='สร้างป้าย <code>'+F+'</code> ที่ commit ปัจจุบัน แล้วย้าย HEAD ไปทันที ยังไม่มี commit ใหม่เกิดขึ้น'; }
      else if(a==='commit'){ const id='C'+(++s.n); s.c.push({id:id,p:[s[s.head]],row:s.head==='main'?0:1}); s[s.head]=s.c.length-1; s.log.push(['git commit -m "..."','['+cur+' '+id+'] ...']); s.msg='commit <b>'+id+'</b> ไปต่อท้าย <code>'+cur+'</code> ซึ่งเป็น branch ที่ HEAD ชี้อยู่ ป้ายของอีก branch ไม่ขยับ'; }
      else if(a==='sw'){ s.head=s.head==='main'?'fix':'main'; const to=s.head==='main'?'main':F; s.log.push(['git switch '+to,"Switched to branch '"+to+"'"]); s.msg='HEAD ย้ายไปที่ <code>'+to+'</code> ไฟล์ในโฟลเดอร์เปลี่ยนเป็นรุ่นของ branch นี้'; }
      else if(a==='merge'){
        if(s.head!=='main'||anc(s.fix,s.main)){ s.log.push(['git merge '+F,'Already up to date.']); s.msg=s.head!=='main'?'<span class="nox">อยู่ผิด branch</span> ให้ <code>git switch main</code> ก่อน merge':'<code>main</code> มีงานของ <code>'+F+'</code> ครบแล้ว จึงไม่มีอะไรให้รวม'; }
        else if(anc(s.main,s.fix)){ const a0=s.c[s.main].id; s.main=s.fix; s.log.push(['git merge '+F,'Updating '+a0+'..'+s.c[s.fix].id+'\n<span class="g">Fast-forward</span>']); s.msg='<span class="okx">Fast-forward</span> · <code>main</code> ไม่มี commit ใหม่หลังแยก branch Git จึงแค่เลื่อนป้าย <code>main</code> ไปข้างหน้า ไม่มี commit ใหม่เกิดขึ้น'; }
        else if(s.c.length>=MAX){ s.msg='พื้นที่วาดเต็มแล้ว กด เริ่มใหม่ เพื่อทดลองอีกรอบ'; }
        else { const id='M'+(++s.m); s.c.push({id:id,p:[s.main,s.fix],row:0,mg:true}); s.main=s.c.length-1; s.log.push(['git merge --no-edit '+F,"Merge made by the 'ort' strategy."]); s.msg='<span class="okx">merge commit</span> · ทั้งสอง branch มี commit ของตัวเองหลังจุดที่แยกกัน Git จึงสร้าง merge commit <b>'+id+'</b> ที่มี commit ก่อนหน้าสองตัว (merge แบบ 3-way)'; }
      }
      else if(a==='del'){
        if(s.head==='fix'){ s.log.push(['git branch -d '+F,"<span class=\"r\">error: cannot delete branch '"+F+"' used by worktree</span>"]); s.msg='ลบ branch ที่ HEAD ชี้อยู่ไม่ได้ ให้ <code>git switch main</code> ก่อน'; }
        else if(!anc(s.fix,s.main)){ s.log.push(['git branch -d '+F,"<span class=\"r\">error: the branch '"+F+"' is not fully merged</span>"]); s.msg='ยังไม่ได้ merge branch นี้เข้า <code>main</code> Git จึงไม่ยอมลบ'; }
        else { s.log.push(['git branch -d '+F,'Deleted branch '+F+' (was '+s.c[s.fix].id+').']); s.fix=null; s.msg='สิ่งที่ถูกลบคือป้ายชื่อ commit ยังอยู่ครบใน <code>main</code>'; }
      }
      draw(); });
    s=init(); draw(); })();

  /* 2 · แก้ conflict (บรรทัดและตัวเลขจาก README LAB 2 ขั้นที่ 1 ถึง 4) */
  (function(){ const w=document.getElementById('w-conflict'); if(!w) return; let s;
    const A='X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)', B=A.replace('0.25','0.3');
    const init=()=>({pick:null,ran:false,added:false,done:false,out:'<span class="y">$ git status</span>\nYou have unmerged paths.\n  (fix conflicts and run "git commit")\n\nUnmerged paths:\n<span class="r">\tboth modified:   result.txt\n\tboth modified:   train.py</span>',
      msg:'ไฟล์มีเครื่องหมาย conflict 3 บรรทัด เลือกว่าจะเก็บค่าใด แล้วทำตามลำดับ: รันใหม่ <code>git add</code> และ <code>git commit</code>'});
    const L=(n,t,c)=>'<span class="'+(c||'')+'"><span class="ln">'+String(n).padStart(2)+'  </span>'+E(t)+'</span>';
    function file(){
      if(s.pick===null) return [L(15,''),L(16,'<<<<<<< HEAD','mk'),L(17,A,'ha'),L(18,'=======','mk'),L(19,B,'hb'),L(20,'>>>>>>> exp/test-size-30','mk'),L(21,'')].join('\n');
      return [L(15,''),L(16,s.pick==='a'?A:B,s.pick==='a'?'ha':'hb'),L(17,''),L(18,'model = make_pipeline(StandardScaler(), LogisticRegression())'),L(19,'model.fit(X_train, y_train)'),L(20,''),L(21,'pred = model.predict(X_test)')].join('\n');
    }
    function draw(){ $(w,'.file').innerHTML=file(); $(w,'.out').innerHTML=s.out; $(w,'.wmsg').innerHTML=s.msg;
      $(w,'[data-a=a]').disabled=$(w,'[data-a=b]').disabled=s.pick!==null; $(w,'[data-a=commit]').disabled=s.done; $(w,'[data-a=add]').disabled=s.done; $(w,'[data-a=run]').disabled=s.done; }
    bind(w,a=>{
      if(a==='reset') s=init();
      else if(a==='a'||a==='b'){ s.pick=a; s.msg='ลบ 4 บรรทัด เหลือบรรทัด <code>test_size='+(a==='a'?'0.25':'0.3')+'</code> บรรทัดเดียว'+(a==='b'?' (ใน LAB ทีมตกลงใช้ 0.25)':' ตามที่ทีมตกลง')+' ต่อไปรัน <code>python train.py</code> เพื่อสร้าง <code>result.txt</code> ใหม่'; }
      else if(a==='run'){
        if(s.pick===null){ s.out='<span class="y">$ python train.py</span>\n  File "train.py", line 16\n    &lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD\n    ^^\n<span class="r">SyntaxError: invalid syntax</span>'; s.msg='<span class="nox">ยังลบเครื่องหมาย conflict ไม่ครบ</span> Python จึงอ่านไฟล์ไม่ได้'; }
        else { s.ran=true; s.out='<span class="y">$ python train.py</span>\naccuracy = 0.882\nrecall = '+(s.pick==='a'?'0.627':'0.636'); s.msg='<code>result.txt</code> ถูกเขียนทับด้วยผลของโค้ดที่แก้แล้ว เราไม่ได้เลือกตัวเลขด้วยมือ ต่อไป <code>git add</code>'; }
      }
      else if(a==='add'){
        if(s.pick===null) s.msg='<span class="nox">ยังมีเครื่องหมาย conflict ในไฟล์</span> แก้ไฟล์ให้เสร็จก่อน <code>git add</code>';
        else if(!s.ran) s.msg='<code>result.txt</code> ยังมีเครื่องหมาย conflict ให้รัน <code>python train.py</code> ก่อน ไฟล์จะถูกเขียนทับ';
        else { s.added=true; s.out='<span class="y">$ git add train.py result.txt</span>\n<span class="y">$ git status</span>\nOn branch main\nAll conflicts fixed but you are still merging.\n  (use "git commit" to conclude merge)'; s.msg='<code>git add</code> หลังแก้ไฟล์ คือการบอก Git ว่า conflict ของไฟล์นั้นแก้แล้ว ต่อไป <code>git commit --no-edit</code>'; }
      }
      else if(a==='commit'){
        if(!s.added){ s.out='<span class="y">$ git commit --no-edit</span>\n<span class="r">error: Committing is not possible because you have unmerged files.</span>'; s.msg='<span class="nox">ยังไม่ได้ <code>git add</code></span> ไฟล์ที่แก้ conflict แล้ว'; }
        else { s.done=true; s.out='<span class="y">$ git commit --no-edit</span>\n[main '+(s.pick==='a'?'3e369df':'&lt;รหัสใหม่&gt;')+"] Merge branch 'exp/test-size-30'"; s.msg='<span class="okx">ปิดการ merge แล้ว</span> ประวัติเก็บไว้ทั้งสองทาง จึงย้อนดูได้ว่าเคยมีคนลอง 0.3'+(s.pick==='a'?' รหัส <code>3e369df</code> คือ merge commit จริงของ LAB 2':''); }
      }
      draw(); });
    s=init(); draw(); })();

  /* 3 · accuracy กับ recall บนชุดทดสอบ 400 เรื่อง (51, 29 จาก README · 301 และ 19 คำนวณจาก accuracy 0.880 × 400 = 352) */
  (function(){ const w=document.getElementById('w-metric'); if(!w) return;
    const M={m1:{tp:51,tn:301,name:'โมเดลตอนจบ Week 02'},m0:{tp:0,tn:320,name:'โมเดลที่ตอบ "ไม่เร่งด่วน" ทุกเรื่อง'}}; let cur=null,p=0;
    $(w,'.cu').innerHTML='<i></i>'.repeat(80); $(w,'.cn').innerHTML='<i></i>'.repeat(320);
    const cu=$$(w,'.cu i'), cn=$$(w,'.cn i');
    function draw(){
      const m=cur?M[cur]:null, nu=Math.round(80*p), nn=Math.round(320*p);
      cu.forEach((c,i)=>c.className=m&&i<nu?(i<m.tp?'k1':'k2'):''); cn.forEach((c,i)=>c.className=m&&i<nn?(i<m.tn?'k3':'k4'):'');
      const tp=m?Math.min(nu,m.tp):0, tn=m?Math.min(nn,m.tn):0, tot=nu+nn;
      const [a,r]=$$(w,'.mbox');
      $(a,'.mv').textContent=m&&p>=1?((tp+tn)/400).toFixed(3):'—'; $(a,'.mf').textContent=m?'ถูก '+(tp+tn)+' จากที่นับแล้ว '+tot+' เรื่อง (ทั้งหมด 400)':'เลือกโมเดลด้านซ้าย';
      $(r,'.mv').textContent=m&&p>=1?(tp/80).toFixed(3):'—'; $(r,'.mf').textContent=m?'จับได้ '+tp+' จากที่นับแล้ว '+nu+' เรื่อง (เร่งด่วนจริง 80)':'';
      $$(w,'.wbtn').forEach(b=>b.classList.toggle('on',b.dataset.a===cur));
      $(w,'.wmsg').innerHTML=!m?'กดเลือกโมเดล แล้วดูการนับทีละกลุ่ม: ช่องหนึ่งช่องแทนคำร้องหนึ่งเรื่องในชุดทดสอบ':p<1?'กำลังนับ ...':cur==='m1'?'accuracy 0.880 ฟังดูดี แต่คำร้องเร่งด่วนจริง 80 เรื่อง โมเดล<b>พลาด 29 เรื่อง</b> recall จึงได้เพียง 0.637':'โมเดลนี้ไม่ได้เรียนรู้อะไรเลย แต่ได้ accuracy ถึง <b>0.800</b> เพราะคำร้องส่วนใหญ่ไม่เร่งด่วน ส่วน recall เป็น 0.000';
    }
    function tick(){ p=Math.min(1,p+0.05); draw(); if(p<1) later(w,tick,70); }
    w.closest('.slide').addEventListener('wg-stop',()=>{ if(cur&&p<1){ p=1; draw(); } });
    bind(w,a=>{ if(a==='reset'){ cur=null; p=0; draw(); return; } if(cur&&p<1) return; cur=a; p=0; draw(); later(w,tick,70); });
    draw(); })();

  /* 4 · data leakage (ตัวเลขจากตารางของ README หัวข้อ 2.3) */
  (function(){ const w=document.getElementById('w-leak'); if(!w) return;
    const G=n=>Array(n).fill(''), V={
      main:{acc:0.882,rec:0.627,flow:['ข้อมูล','แบ่ง train/test','เทรน'],cls:'',tr:G(12).concat(['A','B','C']),te:G(4).concat(['D']),msg:'โมเดลบน <code>main</code> ตอนเริ่ม LAB 2 (ปรับสเกลแล้ว <code>test_size=0.25</code>): ชุดทดสอบไม่ถูกแตะ แต่ recall ได้เพียง <b>0.627</b>'},
      leak:{acc:0.937,rec:0.991,flow:['ข้อมูล','คัดลอกแถวเร่งด่วน','แบ่ง train/test','เทรน'],cls:'w',tr:G(12).concat('AAABBBCCCDDD'.split('')),te:G(4).concat(['A','B','C','D']),dup:true,msg:'<span class="nox">รั่ว</span> · แถวเดียวกันอยู่ทั้งใน train และ test โมเดลเคยเห็นคำตอบของชุดทดสอบแล้ว recall <b>0.991</b> จึงไม่ใช่ความสามารถของโมเดล สัญญาณเตือนคือผลที่ดีขึ้นมากผิดปกติจากการแก้เพียงไม่กี่บรรทัด'},
      bal:{acc:0.854,rec:0.843,flow:['ข้อมูล','แบ่ง train/test','ปรับเฉพาะฝั่ง train','เทรน'],cls:'k',tr:G(12).concat(['A','B','C']),te:G(4).concat(['D']),hv:true,msg:'<span class="okx">ไม่รั่ว</span> · <code>class_weight="balanced"</code> ให้น้ำหนักกับกลุ่มน้อยมากขึ้นโดยไม่คัดลอกแถว recall <b>0.843</b> ต่ำกว่า 0.991 แต่เป็นตัวเลขที่เชื่อได้ และยังดีกว่า 0.627 ของ <code>main</code>'}};
    let cur='main';
    function draw(){ const v=V[cur];
      $(w,'.lflow').innerHTML=v.flow.map((f,i)=>'<span class="'+((cur==='leak'&&i===1)||(cur==='bal'&&i===2)?v.cls:'')+'">'+f+'</span>').join('<b>►</b>');
      const cell=(x,side)=>'<i class="'+(x?'u':'')+(x&&v.dup&&side==='te'?' dup':'')+(x&&v.hv&&side==='tr'?' hv':'')+'">'+x+'</i>';
      const [tr,te]=$$(w,'.lset .cells'); tr.innerHTML=v.tr.map(x=>cell(x,'tr')).join(''); te.innerHTML=v.te.map(x=>cell(x,'te')).join('');
      const [a,r]=$$(w,'.mbox'); $(a,'.mv').textContent=v.acc.toFixed(3); $(a,'.mbar i').style.width=(v.acc*100)+'%'; $(r,'.mv').textContent=v.rec.toFixed(3); $(r,'.mbar i').style.width=(v.rec*100)+'%';
      r.style.setProperty('--c',cur==='leak'?'#c92a2a':cur==='bal'?'#15803d':'#b4530a');
      $(w,'.wmsg').innerHTML=v.msg; $$(w,'.wbtn').forEach(b=>b.classList.toggle('on',b.dataset.a===cur));
    }
    bind(w,a=>{ cur=a; draw(); }); draw(); })();

  /* 5 · pull request เป็นด่านตรวจ (ลำดับและตัวเลขจาก README LAB 2 ขั้นที่ 6 ถึง 11) */
  (function(){ const w=document.getElementById('w-pr'); if(!w) return; const ORDER=['push','open','review','fix','merge','pull']; let n;
    const MSG=['เริ่มต้น: branch <code>exp/oversample</code> อยู่ในเครื่องเท่านั้น GitHub ยังไม่มี branch นี้ กดปุ่มตามลำดับจากซ้ายไปขวา',
      '<code>git push -u origin exp/oversample</code> ส่ง branch ขึ้น GitHub ครั้งแรก และจำไว้ว่า branch นี้คู่กับ branch บน GitHub',
      'เปิด pull request: <code>base: main</code> ← <code>compare: exp/oversample</code> คำอธิบายที่ดีมีผลวัดก่อนและหลัง และวิธีที่ทำให้ได้ผลนั้น',
      'ผู้ตรวจอ่านแท็บ <b>Files changed</b> พบว่าบรรทัด 11–12 คัดลอกแถวก่อนบรรทัด 16 ที่แบ่ง train/test จึงเขียนความเห็นที่บรรทัด 12 · pull request ยังไม่ถูกรวม <code>main</code> จึงยังปลอดภัย',
      'เพื่อนเปลี่ยนเป็น <code>class_weight="balanced"</code> แล้ว <code>git push</code> บน branch เดิม commit ใหม่เข้าไปใน pull request เดิมเอง ไม่ต้องเปิดใหม่',
      'กด <b>Merge pull request</b> แล้ว <b>Confirm merge</b>: <code>main</code> บน GitHub ได้ recall 0.843 แต่เครื่องของเรายังไม่มี merge commit นั้น',
      '<code>git pull</code> ดึง commit ใหม่จาก GitHub ลงมา <code>main</code> ทั้งบน GitHub และในเครื่องเป็นรุ่นที่ผ่านการตรวจแล้ว'];
    const chip=(cls,name,val,vc)=>'<div class="bchip '+cls+'"><b>'+name+'</b><span class="'+(vc||'')+'">'+val+'</span></div>';
    function draw(){
      const [gh,lo]=$$(w,'.prow'); const bv=n>=4?['recall = 0.843','ok']:['recall = 0.991','bad'];
      gh.innerHTML=chip('m'+(n===5?' new':''),'main',n>=5?'recall = 0.843':'recall = 0.627',n>=5?'ok':'')+(n>=5?'':n>=1?chip('x'+(n===1||n===4?' new':''),'exp/oversample',bv[0],bv[1]):chip('none','exp/oversample','ยังไม่มีบน GitHub'));
      lo.innerHTML=chip('m'+(n===6?' new':''),'main',n>=6?'recall = 0.843':'recall = 0.627',n>=6?'ok':'')+chip('x','exp/oversample',bv[0],bv[1]);
      const c=$(w,'.prcard'); const col=n<2?'#b8c4d0':n===3?'#c92a2a':n>=5?'#5b3fa6':'#15803d'; c.style.setProperty('--c',col);
      c.innerHTML=n<2?'<h5>ยังไม่มี pull request</h5><p>pull request คือคำขอบน GitHub ให้รวม branch หนึ่งเข้ากับอีก branch หนึ่ง</p>':
        '<h5>Pull request #1</h5><span class="pst">'+(n>=5?'Merged':'Open')+'</span><p><code>base: main</code> ← <code>compare: exp/oversample</code></p>'+
        (n>=3?'<p>ความเห็นที่บรรทัด 12: คัดลอกแถวก่อนแบ่งข้อมูล (data leakage)</p>':'')+(n>=4?'<p>commit ใหม่: recall = 0.843 · No conflicts with base branch</p>':'');
      $(w,'.wmsg').innerHTML=MSG[n];
      ORDER.forEach((a,i)=>{ const b=$(w,'[data-a='+a+']'); b.disabled=i!==n; b.classList.toggle('next',i===n); });
    }
    bind(w,a=>{ if(a==='reset') n=0; else if(ORDER[n]===a) n++; draw(); });
    n=0; draw(); })();
})();
"""

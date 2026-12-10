#!/usr/bin/env python3
"""แผนภาพ SVG และ widget ของสไลด์ Week 02 (เขียนด้วยโค้ดทั้งหมด ไม่ใช้ภาพจาก image gen)

ภาษาภาพเดียวกันทุกหน้า
  Working directory = ส้ม · Staging area = เขียวน้ำทะเล · Repository = กรมท่า · GitHub (remote) = ม่วง
  ไฟล์ = กล่องขาวตัวอักษร mono (แดง = ยังไม่ได้ stage · เขียว = stage แล้ว · เทา = ไม่มีอะไรค้าง หรือถูก ignore)
  commit = แคปซูลกรมท่าที่มีรหัส 7 ตัว · ป้าย main = เขียว · ป้าย origin/main = แดง (สีเดียวกับที่ git log ใช้)
ตัวเลขและรหัส commit ทุกตัวคัดจาก README.md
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

COMMITS = [("af1c8f3", "Initial commit"),
           ("ed212b4", "Add training script with fixed random_state"),
           ("bfc8b3e", "Ignore data and model files, track result"),
           ("b0a5430", "Experiment: train without days_late"),
           ("f1f4b8a", "Put days_late back: accuracy returns to 0.880")]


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


# ------------------------------------------------------------------ (a) สายของ commit
def before_vc():
    names = ["train.py", "train_v2.py", "train_v2_fix.py", "train_final.py", "train_final_ใช้อันนี้.py"]
    o = r(120, 30, 660, 470, "#fff", LINE, 12, 2) + r(120, 30, 660, 54, "#eef2f5", LINE, 12, 2)
    o += t(146, 65, "โฟลเดอร์งานหลังเทรนโมเดลมาสองสัปดาห์", 20, fill=MUT, w=600)
    for k, n in enumerate(names):
        y = 112 + k * 74
        o += r(150, y, 600, 54, "#fff", MUT, 6, 2)
        o += '<path d="M168 %.1f h12 l7 7 v19 h-19 z" fill="none" stroke="%s" stroke-width="2"/>' % (y + 14, INK)
        o += t(204, y + 35, n, 23, w=600, mono=True)
    o += num(800, 139, 1, ORANGE) + num(800, 250, 2, ORANGE)
    o += '<path d="M770 180 q26 34 0 68" fill="none" stroke="%s" stroke-width="2.5"/>' % ORANGE
    o += r(250, 528, 400, 52, WDS, WD, 26, 2) + num(282, 554, 3, ORANGE) + t(312, 561, "ทั้งหมดอยู่ในเครื่องเดียว", 21, fill=WD, w=600)
    return svg(900, 600, o)


def after_vc():
    o = r(60, 80, 300, 200, "#fff", LINE, 12, 2) + r(60, 80, 300, 50, "#eef2f5", LINE, 12, 2)
    o += t(82, 113, "โฟลเดอร์งาน", 19, fill=MUT, w=600)
    o += r(88, 165, 244, 60, "#fff", MUT, 6, 2) + '<path d="M106 181 h12 l7 7 v19 h-19 z" fill="none" stroke="%s" stroke-width="2"/>' % INK
    o += t(142, 204, "train.py", 25, w=600, mono=True)
    o += t(210, 320, "ไฟล์ชื่อเดิมไฟล์เดียว", 21, "middle", w=600)
    o += arrow(380, 195, 470, 195, MUT, 3)
    o += panel(480, 40, 400, 520, "Git", "จดประวัติการแก้ไขให้", RP, RPS)
    for k, (h_, msg) in enumerate((("bfc8b3e", "รุ่นล่าสุด"), ("ed212b4", "รุ่นก่อนหน้า"), ("af1c8f3", "รุ่นแรก"))):
        y = 150 + k * 130
        if k < 2:
            o += ln(580, y + 50, 580, y + 130, RP, 3)
        o += cm(510, y, h_, w=140, h=50) + t(672, y + 32, msg, 20, fill=INK)
    o += t(680, 535, "ย้อนดูได้ทุกรุ่น", 21, "middle", RP, 700)
    return svg(900, 600, o)


def commit_card(show=4, new=()):
    rows = [("สภาพของทุกไฟล์ ณ ตอนนั้น", [("train.py", True), (" รุ่นที่ตั้ง ", False), ("random_state=42", True)]),
            ("ข้อความอธิบาย", [("Add training script with fixed random_state", True)]),
            ("ใครทำ และเมื่อไร", [("Somchai Student", True), ("  9 ธ.ค. 2026 08:02", False)]),
            ("commit ก่อนหน้า", [("af1c8f3", True)])]
    o = r(90, 24, 720, 556, "#fff", RP, 16, 3) + r(90, 24, 720, 76, RP, RP, 16, 3) + r(90, 70, 720, 30, RP, "none", 0)
    o += t(122, 73, "commit", 30, fill="#fff", w=700, mono=True) + r(640, 42, 140, 42, "#fff", "none", 21)
    o += t(710, 71, "ed212b4", 21, "middle", RP, 700, True)
    for k, (head, ex) in enumerate(rows):
        y = 112 + k * 116
        if k:
            o += ln(118, y - 4, 782, y - 4, LINE, 1.5)
        if k < show:
            o += num(144, y + 52, k + 1, ORANGE if k in new else ST, 22)
            o += t(186, y + 44, head, 25, w=700, fill=RP) + rich(186, y + 82, ex, 19, fill=INK)
        else:
            o += r(126, y + 14, 648, 80, "none", FAINT, 8, 2, "7 6")
    return svg(900, 600, o)


def chain(n=3, hl=None):
    """สาย commit 3 ตัวของ README หัวข้อ 1.2 · n = จำนวนที่เปิดแล้ว · hl = ตัวที่เน้น"""
    data = [("af1c8f3", ["Initial commit"]), ("ed212b4", ["Add training script"]), ("bfc8b3e", ["Ignore data and model"])]
    o = ""
    for k, (h_, msg) in enumerate(data):
        x = 20 + k * 305
        if k < n:
            on = hl == k
            o += r(x, 190, 250, 130, RP, ORANGE if on else "none", 14, 6 if on else 0)
            o += t(x + 125, 245, h_, 30, "middle", "#fff", 700, True) + t(x + 125, 288, msg[0], 18, "middle", "#cfe0ff")
        else:
            o += r(x, 190, 250, 130, "none", FAINT, 14, 2.5, "8 6")
        if k:
            o += arrow(x - 49, 255, x - 6, 255, RP if k < n else FAINT, 4)
    o += arrow(40, 410, 860, 410, MUT, 2.5) + t(40, 446, "เก่า", 21, fill=MUT, w=600) + t(860, 446, "ใหม่", 21, "end", MUT, 600)
    return '<svg class="dg" viewBox="0 130 900 360" role="img">%s</svg>' % o


# ------------------------------------------------------------------ (b) พื้นที่ 3 ส่วน
ANAMES = [("Working directory", "ไฟล์ที่เรากำลังแก้", WD, WDS), ("Staging area", "ไฟล์ที่เลือกแล้วว่าจะเก็บ", ST, STS),
          ("Repository", "ประวัติ commit", RP, RPS)]


def areas(wd=(), st=(), repo=(), act="", ring=None, small=False):
    """wd, st = [ชื่อไฟล์ หรือ (ชื่อไฟล์, ชนิด)] · repo = [(รหัส, หมายเหตุ, ชนิด)] ใหม่สุดอยู่บน · act = "add" | "commit" | "edit"
    ring = (ช่อง, ลำดับ) ของไฟล์ที่วงเน้น · small=True = ฉบับแคบสำหรับวางข้างผลจากเทอร์มินัลในหน้า LAB (ตัวอักษรเท่าเดิม กล่องแคบลง)"""
    if small:
        W, gap, PY, top, pad, fs, ch, stepy, tfs = 640, 12, 78, 52, 9, 16, 38, 46, 16
        rows = max(len(wd), len(st), 3)
        PH = top + rows * stepy + 14
    else:
        W, gap, PY, top, pad, fs, ch, stepy, tfs = 900, 25, 100, 92, 18, 19, 44, 56, 21
        PH = 440
    PW = (W - 40 - 2 * gap) / 3
    X = [20 + i * (PW + gap) for i in range(3)]
    o = "".join(panel(X[i], PY, PW, PH, n, "" if small else s, c, soft, fs=tfs) for i, (n, s, c, soft) in enumerate(ANAMES))
    for i, (key, label) in enumerate((("add", "git add"), ("commit", "git commit"))):
        on = act == key
        x1, x2 = X[i] + PW / 2 + 24, X[i + 1] + PW / 2 - 24
        o += curve(x1, PY - 8, x2, PY - 8, (x1 + x2) / 2, PY - (58 if small else 74), ORANGE if on else FAINT, 5 if on else 2.5, 16 if on else 13)
        o += t((x1 + x2) / 2, PY - (46 if small else 62), label, (19 if small else 23) if on else (16 if small else 19), "middle",
               "#b35c0a" if on else "#8b99a8", 700, True)
    if act == "edit":
        o += t(X[0] + PW / 2, PY - 20, "สร้างหรือแก้ไฟล์", 17 if small else 20, "middle", "#b35c0a", 700)
    for i, items in enumerate((wd, st)):
        for k, it in enumerate(items):
            name, kind = it if isinstance(it, tuple) else (it, "")
            y = PY + top + k * stepy
            if ring == (i, k):
                o += r(X[i] + pad - 8, y - 8, PW - 2 * pad + 16, ch + 16, "none", ORANGE, 10, 4)
            o += chip(X[i] + pad, y, name, kind, PW - 2 * pad, ch, fs=fs)
    pw = 112 if small else 130
    for k, it in enumerate(repo):
        h_, note, kind = (list(it) + ["", ""])[:3]
        y = PY + top + k * (stepy + (12 if small else 22))
        if k < len(repo) - 1:
            o += ln(X[2] + pad + pw / 2, y + ch, X[2] + pad + pw / 2, y + stepy + (12 if small else 22), RP, 3)
        o += cm(X[2] + pad, y, h_, kind, pw, ch + (2 if small else 4), 16 if small else 19)
        if note and not small:
            o += t(X[2] + pad + pw + 10, y + 30, note, 15, fill=MUT, mono=True)
    return svg(W, PY + PH + 14, o)


def areas_views():
    """คำสั่งที่ใช้ดูแต่ละพื้นที่ (ตารางของ README หัวข้อ 1.3)"""
    X, PW = [20, 315, 610], 270
    o = "".join(panel(X[i], 40, PW, 300, n, s, c, soft) for i, (n, s, c, soft) in enumerate(ANAMES))
    o += chip(X[0] + 18, 132, "train.py", "modified", 234) + chip(X[1] + 18, 132, "make_data.py", "new", 234)
    o += cm(X[2] + 18, 132, "ed212b4") + ln(X[2] + 83, 180, X[2] + 83, 210, RP, 3) + cm(X[2] + 18, 210, "af1c8f3")
    o += '<path d="M30 364 v18 h545 v-18" fill="none" stroke="%s" stroke-width="3"/>' % ORANGE
    o += ln(302, 382, 302, 420, ORANGE, 3) + r(182, 420, 240, 58, "#0e1a2b", "none", 8) + t(302, 458, "git status", 25, "middle", "#ffd28a", 700, True)
    o += ln(450, 350, 450, 512, ST, 3, "5 5") + r(302, 512, 296, 58, "#0e1a2b", "none", 8)
    o += t(450, 550, "git diff --staged", 25, "middle", "#9af0e0", 700, True)
    o += ln(745, 350, 745, 420, RP, 3) + r(655, 420, 180, 58, "#0e1a2b", "none", 8) + t(745, 458, "git log", 25, "middle", "#cfe0ff", 700, True)
    return svg(900, 590, o)


# ------------------------------------------------------------------ (c) local กับ remote
def lr(remote=(), local=(), ltags=None, rtags=None, act="", local_state="ok", lfiles=None, rfiles=None, private=True,
       rsub="repository บน internet ชื่อที่ Git ตั้งให้คือ origin", lsub="repository ในเครื่องของเรา", small=False):
    """remote, local = [(รหัส commit, ชนิด)] เก่าไปใหม่ · ltags, rtags = {ลำดับ: [(ป้าย, สี)]} · act = "clone" | "push"
    local_state = "ok" | "none" (ยังไม่ได้ clone) | "deleted" · lfiles, rfiles = แสดงไฟล์แทน commit
    small=True = ฉบับแคบสำหรับวางข้างผลจากเทอร์มินัลในหน้า LAB (ตัวอักษรเท่าเดิม กล่องแคบลง)"""
    W = 640 if small else 900
    PH, GAP = 212, 110 if small else 148
    RY, LY = 14, 14 + PH + GAP
    pw, stepx, x0, cfs = (104, 120, 30, 16) if small else (136, 166, 46, 19)
    o = panel(20, RY, W - 40, PH, "GitHub (remote)", rsub, GH, GHS)
    if private:
        o += r(W - 150, RY + 14, 112, 30, "#fff", GH, 15, 2) + t(W - 94, RY + 35, "Private", 16, "middle", GH, 700)
    dead = local_state == "deleted"
    o += panel(20, LY, W - 40, PH, "devtools (local)", lsub, RED if dead else RP, "#fdf1f1" if dead else RPS, "9 6" if dead else "")
    if dead:
        o += r(W - 232, LY + 14, 194, 30, RED, "none", 15) + t(W - 135, LY + 35, "container ถูกลบ", 16, "middle", "#fff", 700)
    for key, x, label in (("clone", W * .27, "git clone"), ("push", W * .7, "git push")):
        on = act == key
        col = ORANGE if on else FAINT
        y1, y2 = (RY + PH + 10, LY - 10) if key == "clone" else (LY - 10, RY + PH + 10)
        o += arrow(x, y1, x, y2, col, 6 if on else 3, size=20 if on else 14)
        o += t(x + 22, (y1 + y2) / 2 + 8, label, 25 if on else 20, fill="#b35c0a" if on else "#8b99a8", w=700, mono=True)
        if key == "clone" and on and not small:
            o += t(x - 22, (y1 + y2) / 2 + 7, "ครั้งแรก ครั้งเดียว", 19, "end", "#b35c0a", 600)

    def row(py, items, tags, files):
        s = ""
        if files is not None:
            per, cw = (3, 184) if small else (4, 198)
            for k, it in enumerate(files):
                name, kind = it if isinstance(it, tuple) else (it, "")
                s += chip(36 + (k % per) * (cw + 8), py + (74 if len(files) > per else 96) + (k // per) * 46, name, kind, cw, 38, state=False, fs=17 if small else 18)
            return s
        for k, (h_, kind) in enumerate(items):
            x = x0 + k * stepx
            if k:
                s += arrow(x - (stepx - pw) + 3, py + 164, x - 3, py + 164, RED if kind == "lost" else RP, 3, size=10)
            s += cm(x, py + 140, h_, kind, pw, 48, cfs)
            for j, (txt, col) in enumerate((tags or {}).get(k, [])):
                s += tag(x + pw / 2, py + 105 - j * 29, txt, col, pointer=j == 0, fs=15 if small else 16)
        return s

    o += row(RY, remote, rtags, rfiles)
    if local_state == "none":
        o += t(W / 2, LY + 140, "ยังไม่มี repository ในเครื่อง", 23, "middle", "#8b99a8", 600)
    else:
        o += row(LY, local, ltags, lfiles)
    return svg(W, LY + PH + 14, o)


M, OM = ("main", GREEN), ("origin/main", RED)


# ------------------------------------------------------------------ token
def tok_why():
    o = panel(20, 150, 250, 300, "devtools", "Git ผ่าน HTTPS", RP, RPS) + panel(630, 150, 250, 300, "GitHub", "repository ของเรา", GH, GHS)
    o += sterm(40, 250, 210, ["git clone", "git push"], size=18)
    o += arrow(280, 215, 590, 215, RED, 4, "10 7") + cross(612, 215, 22)
    o += t(435, 196, "รหัสผ่านบัญชี GitHub", 21, "middle", RED, 700)
    o += arrow(280, 385, 622, 385, GREEN, 5) + r(300, 400, 280, 46, "#fff", GREEN, 23, 2.5)
    o += t(440, 430, "github_pat_…", 21, "middle", GREEN, 700, True) + t(440, 366, "personal access token", 21, "middle", GREEN, 700)
    return svg(900, 600, o)


def tok_limits():
    o = r(250, 30, 400, 76, "#fff", GREEN, 38, 3) + t(450, 62, "fine-grained token", 19, "middle", GREEN, 700)
    o += t(450, 90, "github_pat_…", 20, "middle", INK, 600, True)
    items = [("repository", "ที่เข้าถึงได้", [("เฉพาะ", False)], [("complaint-urgency", True)]),
             ("สิทธิ์", "", [("Contents:", True)], [("Read and write", True)]),
             ("อายุ", "", [("90 วัน", False)], [("หมดอายุเอง", False)])]
    for k, (a, b, l1, l2) in enumerate(items):
        x = 20 + k * 297
        o += ln(450, 106, x + 133, 200, GREEN, 2.5) + r(x, 200, 266, 300, "#fff", RP, 12, 2.5)
        o += num(x + 38, 240, k + 1, ORANGE, 20) + t(x + 70, 248, a, 23, fill=RP, w=700) + (t(x + 70, 274, b, 17, fill=MUT) if b else "")
        o += ln(x + 20, 296, x + 246, 296, LINE, 1.5)
        o += rich(x + 133, 364, l1, 22, "middle", INK, 600) + rich(x + 133, 404, l2, 22, "middle", INK, 600)
    return svg(900, 520, o)


def tok_dont():
    rows = [([("https://<token>@github.com/...", True)], "ใส่ token ใน URL"),
            ([("ไฟล์ของโปรเจกต์ เช่น ", False), ("train.py", True), (" หรือ ", False), (".env", True)], "เขียน token ลงในไฟล์ของโปรเจกต์"),
            ([("ข้อความแชต หรือภาพหน้าจอ", False)], "ส่งให้ผู้อื่น หรือถ่ายภาพหน้าจอที่เห็น token")]
    o = r(250, 22, 400, 60, "#fff", GREEN, 30, 3) + t(450, 61, "github_pat_…", 23, "middle", INK, 700, True)
    for k, (ex, head) in enumerate(rows):
        y = 120 + k * 158
        o += r(40, y, 820, 130, "#fff", RED, 12, 2.5) + cross(96, y + 65, 28)
        o += t(150, y + 52, head, 25, fill=RED, w=700) + rich(150, y + 96, ex, 20)
    return svg(900, 600, o)


# ------------------------------------------------------------------ diff
OLD = ['from sklearn.metrics import accuracy_score', 'from sklearn.model_selection import train_test_split', '',
       'FEATURES = ["order_value", "days_late", "prev_complaints",', '            "contact_count", "message_length", "is_vip"]']
NEW_LINE = 'FEATURES = ["order_value", "prev_complaints",'


def diff_two():
    o = ""
    for j, (title, col, soft, changed, mark) in enumerate((("commit ล่าสุด", RP, "#fde9e9", OLD[3], "#c92a2a"),
                                                         ("working directory", WD, "#e3f6e8", NEW_LINE, "#15803d"))):
        y = 20 + j * 290
        o += r(20, y, 860, 262, "#fff", col, 12, 2.5) + r(20, y, 860, 50, col, col, 12, 2.5) + r(20, y + 30, 860, 20, col, "none", 0)
        o += t(44, y + 34, "train.py ใน " + title, 21, fill="#fff", w=700)
        for k, l in enumerate(OLD):
            yy = y + 84 + k * 36
            if k == 3:
                o += r(30, yy - 25, 840, 36, soft, "none", 4)
                l = changed
            o += t(44, yy, l, 19, fill=mark if k == 3 else INK, w=600 if k == 3 else 400, mono=True, extra=' xml:space="preserve"')
    o += '<path d="M450 282 v28" stroke="%s" stroke-width="3" stroke-dasharray="5 5"/>' % MUT
    return svg(900, 600, o)


def diff_out():
    lines = [("@@ -4,7 +4,7 @@ from sklearn.linear_model import LogisticRegression", "h"), (" from sklearn.metrics import accuracy_score", ""),
             (" from sklearn.model_selection import train_test_split", ""), (" ", ""),
             ('-FEATURES = ["order_value", "days_late", "prev_complaints",', "-"), ('+FEATURES = ["order_value", "prev_complaints",', "+"),
             ('             "contact_count", "message_length", "is_vip"]', ""), (" ", ""), (' df = pd.read_csv("complaints.csv")', "")]
    o = r(20, 60, 860, 470, "#0e1a2b", "none", 12) + t(44, 100, "$ git diff", 20, fill="#ffd28a", w=700, mono=True)
    for k, (l, kind) in enumerate(lines):
        y = 150 + k * 42
        if kind in "-+" and kind:
            o += r(30, y - 28, 800, 40, "#5a1d24" if kind == "-" else "#16482b", "none", 4)
        col = {"h": "#8fd3ff", "-": "#ffb3b3", "+": "#9af0bf", "": "#b6c4dc"}[kind]
        o += t(44, y, l, 16.5, fill=col, w=600 if kind else 400, mono=True, extra=' xml:space="preserve"')
    o += num(852, 143, 3, ORANGE, 19) + num(852, 310, 1, ORANGE, 19) + num(852, 352, 2, ORANGE, 19)
    return svg(900, 600, o)


# ------------------------------------------------------------------ ทฤษฎี MLOps
def software():
    o = r(40, 220, 250, 160, "#fff", RP, 12, 3) + t(165, 290, "โค้ดรุ่นเดียวกัน", 24, "middle", RP, 700) + t(165, 330, "app.py", 21, "middle", MUT, 600, True)
    for k in range(3):
        y = 100 + k * 160
        o += arrow(300, 300, 560, y + 40, MUT, 3) + r(570, y, 290, 80, "#fff", GREEN, 12, 2.5) + tick(612, y + 40, 20)
        o += t(646, y + 36, "รันครั้งที่ %d" % (k + 1), 18, fill=MUT) + t(646, y + 63, "ผลเหมือนเดิม", 22, fill=GREEN, w=700)
    o += t(450, 50, "ซอฟต์แวร์ทั่วไป", 25, "middle", RP, 700)
    return svg(900, 600, o)


def factors(owner=False):
    rows = [("โค้ด", [("train.py", True)], "Git", RP),
            ("ค่าที่ตั้ง", [("test_size=0.2", True), (", รายชื่อ feature", False)], "Git (อยู่ในโค้ด)", RP),
            ("ข้อมูล", [("complaints.csv", True)], "DVC (หลังจบหัวข้อ Git)", GH),
            ("การสุ่ม", [("การแบ่ง train/test", False)], "ตั้ง random_state ให้คงที่", WD)]
    o = ""
    for k, (head, ex, own, col) in enumerate(rows):
        y = 26 + k * 140
        o += r(20, y, 430, 122, "#fff", col if owner else RP, 12, 2.5) + num(58, y + 44, k + 1, ORANGE, 20)
        o += t(92, y + 52, head, 26, fill=RP, w=700) + rich(92, y + 86, ex, 19)
        if owner:
            w = vis(own) * 10.5 + 26
            o += r(438 - w, y + 16, w, 34, col, "none", 17) + t(438 - w / 2, y + 39, own, 17, "middle", "#fff", 700)
        o += arrow(456, y + 61, 590, 300 + (k - 1.5) * 22, MUT, 2.5)
    o += r(596, 240, 130, 120, RP, "none", 14) + t(661, 310, "เทรน", 27, "middle", "#fff", 700)
    o += arrow(732, 300, 778, 300, MUT, 3) + r(784, 258, 104, 84, "#fff", GREEN, 12, 3)
    o += t(836, 294, "ผล", 19, "middle", MUT, 600) + t(836, 324, "accuracy", 17, "middle", GREEN, 700, True)
    return svg(900, 600, o)


def repro():
    o = ""
    for k, (who, when) in enumerate((("เรา", "รันวันนี้"), ("คนอื่น หรือตัวเราในอนาคต", "รันซ้ำ"))):
        x = 30 + k * 470
        o += r(x, 110, 370, 330, "#fff", RP, 12, 2.5) + t(x + 185, 160, who, 24, "middle", RP, 700) + t(x + 185, 192, when, 19, "middle", MUT)
        o += sterm(x + 30, 230, 310, [("$ python train.py", "#ffd28a"), "accuracy = 0.880"], size=21)
        o += tick(x + 185, 392, 24)
    o += t(450, 300, "=", 80, "middle", GREEN, 700)
    o += t(450, 520, "โค้ดเดิม ข้อมูลเดิม ค่าที่ตั้งเดิม ได้ผลเท่าเดิม", 23, "middle", RP, 700)
    return svg(900, 600, o)


def fx(v):
    return 110 + (v - 0.84) / 0.08 * 700


def runs_plot():
    vals = [0.865, 0.905, 0.885]
    o = ""
    for g in range(9):
        v = 0.84 + g * 0.01
        o += ln(fx(v), 90, fx(v), 380, "#e3e9ef", 1.5) + ln(fx(v), 380, fx(v), 390, MUT, 2)
        if g % 2 == 0:
            o += t(fx(v), 418, "%.2f" % v, 19, "middle", MUT, 500, True)
    o += ln(fx(0.84), 380, fx(0.92), 380, MUT, 2.5) + t(450, 452, "accuracy", 18, "middle", MUT, 600, True)
    for k, v in enumerate(vals):
        y = 140 + k * 86
        o += t(100, y + 7, "ครั้งที่ %d" % (k + 1), 20, "end", INK, 600) + ln(fx(0.84), y, fx(v), y, "#f1c79b", 3)
        o += '<circle cx="%.1f" cy="%.1f" r="15" fill="%s"/>' % (fx(v), y, ORANGE) + t(fx(v) + 26, y + 9, "%.3f" % v, 26, fill=INK, w=700, mono=True)
    a, b = fx(min(vals)), fx(max(vals))
    o += '<path d="M%.1f 486 v16 h%.1f v-16" fill="none" stroke="%s" stroke-width="3"/>' % (a, b - a, RED)
    o += t((a + b) / 2, 542, "สูงสุดต่างจากต่ำสุด 0.04", 23, "middle", RED, 700)
    return '<svg class="dg" viewBox="0 70 900 500" role="img">%s</svg>' % o


def split(seeded=False):
    """แถบ 40 ช่อง แทนข้อมูล 2,000 แถว (ช่องละ 50 แถว) · 8 ช่อง = test 20% · ตำแหน่งช่องเป็นภาพประกอบ ไม่ใช่การแบ่งจริง"""
    accs = ["0.880"] * 3 if seeded else ["0.865", "0.905", "0.885"]
    o = t(450, 42, "train_test_split(X, y, test_size=0.2" + (", random_state=42)" if seeded else ")"), 21, "middle", RP, 700, True)
    for k in range(3):
        y = 96 + k * 128
        test = set(random.Random(42 if seeded else 7 + k * 13).sample(range(40), 8))
        o += t(20, y + 34, "ครั้งที่ %d" % (k + 1), 20, fill=INK, w=600)
        for c in range(40):
            o += r(118 + c * 15.6, y, 13, 52, ORANGE if c in test else "#b9c8dc", "none", 2)
        o += t(880, y + 37, accs[k], 28, "end", GREEN if seeded else INK, 700, True)
        o += t(118, y + 80, "ชุดทดสอบชุดเดิม" if seeded else "ชุดทดสอบชุดที่ %d" % (k + 1), 16, fill=MUT)
    o += r(118, 492, 26, 26, "#b9c8dc", "none", 3) + t(154, 512, "train 80% (1,600 แถว)", 19, fill=INK)
    o += r(420, 492, 26, 26, ORANGE, "none", 3) + t(456, 512, "test 20% (400 แถว)", 19, fill=INK)
    o += t(118, 560, "ภาพประกอบ: หนึ่งช่องแทน 50 แถว ตำแหน่งของช่องสีส้มเป็นตัวอย่าง", 16, fill=MUT)
    return svg(900, 600, o)


def not_in_git():
    o = chip(30, 110, "complaints.csv", "", 240, 50, False) + arrow(285, 135, 520, 135, RED, 4, "10 7") + cross(548, 135, 24)
    o += panel(590, 70, 290, 130, "GitHub", "ปฏิเสธไฟล์เกิน 100 MB", GH, GHS)
    o += t(30, 200, "ข้อมูลจริงมีขนาดใหญ่", 20, fill=INK, w=600)
    o += ln(30, 250, 870, 250, LINE, 2)
    o += chip(30, 300, "train.py", "", 200, 50, False) + chip(30, 370, "complaints.csv", "", 200, 50, False)
    o += arrow(240, 325, 330, 350, MUT, 3) + arrow(240, 395, 330, 370, MUT, 3)
    o += r(336, 326, 210, 68, "#0e1a2b", "none", 8) + t(441, 368, "python train.py", 19, "middle", "#ffd28a", 700, True)
    o += arrow(552, 360, 640, 360, MUT, 3) + chip(648, 335, "model.pkl", "", 200, 50, False)
    o += t(441, 318, "สร้างใหม่ได้ทุกครั้ง", 19, "middle", MUT, 600)
    return '<svg class="dg" viewBox="0 50 900 420" role="img">%s</svg>' % o


def secret():
    o = panel(20, 70, 860, 250, "Repository", "ทุกคนที่เข้าถึง repository ได้ เห็นทุกไฟล์ในทุก commit", RP, RPS)
    data = [("commit 1", ""), ("commit 2", "เผลอเก็บ .env"), ("commit 3", "ลบ .env ออก")]
    for k, (h_, msg) in enumerate(data):
        x = 70 + k * 280
        if k:
            o += arrow(x - 96, 212, x - 8, 212, RP, 3)
        o += r(x, 186, 180, 52, RED if k == 1 else RP, "none", 26) + t(x + 90, 219, h_, 19, "middle", "#fff", 700, True)
        if msg:
            o += t(x + 90, 276, msg, 19, "middle", RED if k == 1 else INK, 600)
    o += arrow(440, 330, 440, 398, RED, 3) + r(190, 404, 520, 66, "#fff", RED, 12, 2.5)
    o += rich(450, 446, [("token ยังอยู่ในประวัติของ ", False), ("commit 2", True)], 22, "middle", RED, 700)
    o += t(450, 530, "ลบไฟล์ใน commit ใหม่ ไม่ได้ลบออกจากประวัติ", 21, "middle", MUT, 600)
    return '<svg class="dg" viewBox="0 50 900 510" role="img">%s</svg>' % o


# ------------------------------------------------------------------ Git ช่วยงาน ML ตรงไหน (จับคู่ทีละข้อ)
QA = [("โค้ดเทรนอยู่ที่ไหน นอกจากในเครื่องเรา", [("private repository บน GitHub และ ", False), ("git push", True)], "LAB 1, 2"),
      ("ผลที่รายงานมาจากโค้ดรุ่นใด", [("commit ที่มีทั้ง ", False), ("train.py", True), (" และ ", False), ("result.txt", True)], "LAB 2, 3"),
      ("ผลตกจากเมื่อวาน เราแก้อะไรไป", [("git status", True), (" และ ", False), ("git diff", True)], "LAB 3"),
      ("รุ่นก่อนหน้าได้ผลเท่าไร", [("git log", True), (" และ ", False), ("git diff HEAD~1 HEAD", True)], "LAB 3"),
      ("กันโมเดลกับข้อมูลไม่ให้ขึ้น repository", [(".gitignore", True)], "LAB 3")]


def match(n):
    o = t(30, 34, "คำถามในงาน ML", 20, fill=WD, w=700) + t(790, 34, "Git ตอบด้วย", 20, fill=RP, w=700)
    for k, (q, ans, lab) in enumerate(QA):
        y = 54 + k * 112
        cur, done = k == n - 1, k < n
        o += r(20, y, 590, 88, "#fff", ORANGE if cur else WD, 10, 4 if cur else 2) + num(60, y + 44, k + 1, ORANGE if cur else WD, 20)
        o += t(96, y + 53, q, 23, fill=INK, w=600)
        if done:
            o += arrow(616, y + 44, 770, y + 44, ORANGE if cur else RP, 5 if cur else 3)
            o += r(778, y, 658, 88, "#fff" if not cur else "#fff8ef", ORANGE if cur else RP, 10, 4 if cur else 2)
            o += rich(800, y + 53, ans, 22, fill=INK, w=500) + r(1316, y + 27, 104, 34, RP, "none", 17) + t(1368, y + 50, lab, 16, "middle", "#fff", 700)
        else:
            o += r(778, y, 658, 88, "none", FAINT, 10, 2, "8 6")
    return svg(1456, 620, o)


def no_help():
    o = panel(20, 30, 860, 220, "Git", "เก็บประวัติของโค้ด", RP, RPS)
    for k, (h_, _) in enumerate(COMMITS[1:4]):
        x = 70 + k * 270
        if k:
            o += arrow(x - 140, 172, x - 8, 172, RP, 3)
        o += cm(x, 150, h_, w=124) + t(x + 62, 224, "train.py", 16, "middle", MUT, 600, True)
    o += r(20, 300, 860, 200, "#fff", MUT, 12, 2.5, "9 6") + t(40, 338, "นอกประวัติของ Git", 20, fill=MUT, w=700)
    o += chip(70, 380, "complaints.csv", "", 220, 50, False) + arrow(300, 405, 560, 405, RED, 4)
    o += chip(570, 380, "complaints.csv", "", 220, 50, False) + t(430, 388, "ข้อมูลเปลี่ยน", 20, "middle", RED, 700)
    o += t(180, 464, "รุ่นเดิม", 18, "middle", MUT) + t(680, 464, "รุ่นใหม่", 18, "middle", MUT)
    return svg(900, 520, o)


# ------------------------------------------------------------------ สถานการณ์
def business():
    o = ""
    for k in range(5):
        y = 110 + k * 78
        o += r(30, y, 170, 54, "#fff", MUT, 6, 2) + '<path d="M30 %.1f l85 30 l85 -30" fill="none" stroke="%s" stroke-width="2"/>' % (y + 2, MUT)
        o += arrow(210, y + 27, 356, 300 + (k - 2) * 16, MUT, 2)
    o += t(115, 530, "คำร้องวันละหลายพันเรื่อง", 20, "middle", INK, 600)
    o += r(364, 220, 190, 160, RP, "none", 14) + t(459, 290, "โมเดล", 26, "middle", "#fff", 700) + rich(459, 326, [("ทำนาย ", False), ("urgent", True)], 19, "middle", "#cfe0ff", 600)
    o += arrow(560, 270, 640, 190, RED, 4) + arrow(560, 330, 640, 420, MUT, 3)
    o += r(648, 130, 232, 110, "#fff", RED, 12, 3) + t(764, 176, "เร่งด่วน", 25, "middle", RED, 700) + t(764, 212, "ส่งให้เจ้าหน้าที่ดูแลก่อน", 17, "middle", INK)
    o += r(648, 370, 232, 110, "#fff", MUT, 12, 2) + t(764, 434, "ไม่เร่งด่วน", 25, "middle", MUT, 700)
    return '<svg class="dg" viewBox="0 80 900 480" role="img">%s</svg>' % o


def labmap():
    qs = ["ตัวเลขไหนคือของจริง", "โค้ดอยู่ที่ไหน นอกจากในเครื่องของคุณ", "ถ้า container นี้ถูกลบ งานที่ทำมาจะเหลืออะไร", "แล้วทำไมผลถึงเปลี่ยน"]
    labs = [("LAB 1", "เตรียมที่เก็บกลางบน GitHub", 96), ("LAB 2", "ทำให้ผลทำซ้ำได้ และนำโค้ดขึ้น GitHub", 270), ("LAB 3", "หาว่าอะไรเปลี่ยน", 444)]
    o = t(30, 34, "คำถามของพี่เลี้ยง", 20, fill=WD, w=700) + t(880, 34, "LAB ที่ตอบ", 20, fill=RP, w=700)
    ys = [70 + k * 132 for k in range(4)]
    for k, q in enumerate(qs):
        o += r(20, ys[k], 700, 96, "#fff", WD, 10, 2, "8 6" if k == 3 else "") + num(62, ys[k] + 48, k + 1 if k < 3 else "+", WD, 21)
        o += t(100, ys[k] + 57, q, 23, fill=INK, w=600)
    for name, what, y in labs:
        o += r(880, y, 556, 120, RP, "none", 12) + t(906, y + 52, name, 30, fill="#fff", w=700) + t(906, y + 90, what, 20, fill="#cfe0ff")
    for a, b in ((0, 1), (1, 1), (2, 1), (3, 2)):
        o += arrow(726, ys[a] + 48, 872, labs[b][2] + 60, ORANGE, 3.5)
    return svg(1456, 620, o)


def headpair():
    """HEAD~1 กับ HEAD และเนื้อหาของ result.txt ในแต่ละ commit (LAB 3 ขั้นที่ 8)"""
    o = ""
    for k, (h_, lab_, acc, col) in enumerate(((COMMITS[2][0], "HEAD~1", "accuracy = 0.880", RED), (COMMITS[3][0], "HEAD", "accuracy = 0.858", GREEN))):
        x = 70 + k * 430
        o += tag(x + 165, 60, lab_, "#0b7f7c") + cm(x + 85, 100, h_, w=160, h=54)
        o += ln(x + 165, 154, x + 165, 230, MUT, 2.5, "5 5")
        o += r(x, 230, 330, 150, "#fff", MUT, 10, 2) + t(x + 20, 268, "result.txt", 19, fill=MUT, w=700, mono=True)
        o += ln(x + 14, 284, x + 316, 284, LINE, 1.5) + t(x + 20, 336, acc, 24, fill=col, w=700, mono=True)
    o += arrow(322, 127, 578, 127, RP, 4)
    o += t(450, 470, "git diff HEAD~1 HEAD -- result.txt", 22, "middle", RP, 700, True)
    o += t(450, 512, "เทียบไฟล์เดียวกันในสอง commit", 20, "middle", MUT, 600)
    return svg(900, 560, o)


def pat_flow():
    """วงจรการใช้ token ใน LAB 1 ทั้ง 4 จังหวะ จากเบราว์เซอร์สู่ Terminal (README 2.4)"""
    # แถบกลุ่มด้านบน: กล่อง 1-2 ทำในเบราว์เซอร์ · กล่อง 3-4 ทำใน Terminal
    o = r(20, 12, 686, 48, GHS, GH, 10, 2) + t(363, 43, "ทำในเบราว์เซอร์ (github.com)", 22, "middle", GH, 700)
    o += r(748, 12, 686, 48, RPS, RP, 10, 2) + t(1091, 43, "ทำใน Terminal ของ JupyterLab (devtools)", 22, "middle", RP, 700)

    cards = [
        ("1", "สร้าง", GH, GHS,
         ("pill", "Fine-grained tokens", GH),
         ["Settings → Developer settings", "→ Fine-grained tokens"],
         "LAB 1 · ขั้นที่ 3–7"),
        ("2", "คัดลอกทันที", ORANGE, WDS,
         ("warn", "เห็นครั้งเดียว!", "github_pat_XXXX…"),
         ["GitHub แสดงให้เห็นครั้งเดียว", "เก็บไว้ในที่ปลอดภัยทันที"],
         "LAB 1 · ขั้นที่ 7"),
        ("3", "ให้ Git จำชั่วคราว", ST, STS,
         ("term", "credential.helper cache"),
         ["จำไว้ในหน่วยความจำ 4 ชม.", "ไม่เขียน token ลงไฟล์"],
         "LAB 1 · ขั้นที่ 9"),
        ("4", "วางแทนรหัสผ่าน", RP, RPS,
         ("term", "Password: [วาง token]"),
         ["วางที่ช่อง Password", "ตอนรันคำสั่ง git clone"],
         "LAB 1 · ขั้นที่ 10"),
    ]

    xs = [20, 384, 748, 1112]
    cw, cy, ch = 322, 80, 382
    for k, (n, head, col, soft, mid, lines, foot) in enumerate(cards):
        x = xs[k]
        cx = x + cw / 2
        if k:
            ax1 = xs[k - 1] + cw + 4
            ax2 = x - 4
            o += arrow(ax1, cy + ch / 2, ax2, cy + ch / 2, ORANGE if k == 2 else MUT, 4.5 if k == 2 else 3.5, size=14)
        # กรอบการ์ด + หัวการ์ด
        o += r(x, cy, cw, ch, "#fff", col, 14, 2.5)
        o += r(x, cy, cw, 68, col, col, 14, 2.5) + r(x, cy + 44, cw, 24, col, "none", 0)
        o += '<circle cx="%.1f" cy="%.1f" r="20" fill="#fff"/>' % (x + 36, cy + 34)
        o += t(x + 36, cy + 42, n, 23, "middle", col, 700)
        o += t(x + 68, cy + 42, head, 25, fill="#fff", w=700)

        # ส่วนกลาง (ป้าย/โค้ดเด่น)
        if mid[0] == "pill":
            o += r(x + 14, cy + 94, cw - 28, 70, soft, col, 10, 2)
            o += t(cx, cy + 137, mid[1], 20.5, "middle", col, 700, True)
        elif mid[0] == "warn":
            o += r(x + 14, cy + 88, cw - 28, 82, "#fdecec", RED, 10, 2)
            o += t(cx, cy + 120, mid[1], 22, "middle", RED, 700)
            o += t(cx, cy + 153, mid[2], 19.5, "middle", INK, 600, True)
        else:
            o += r(x + 14, cy + 94, cw - 28, 70, "#0e1a2b", "none", 10)
            o += t(cx, cy + 137, mid[1], 18.5 if k == 2 else 19.5, "middle", "#86e3ae" if k == 2 else "#ffd28a", 700, True)

        # คำอธิบาย 2 บรรทัด
        o += t(cx, cy + 216, lines[0], 20.5, "middle", INK, 600)
        o += t(cx, cy + 250, lines[1], 20, "middle", MUT, 500)

        # แถบขั้นของ LAB ด้านล่าง
        o += ln(x + 20, cy + 288, x + cw - 20, cy + 288, LINE, 1.5)
        o += r(x + 32, cy + 308, cw - 64, 46, soft, col, 23, 1.8)
        o += t(cx, cy + 338, foot, 20, "middle", col, 700)

    # หมายเหตุลำดับขั้น 9 -> 10 ด้านล่าง
    o += r(20, 480, 1414, 52, "#f2f5f4", LINE, 10, 1.5)
    o += rich(727, 513, [
        ("ตั้ง ", False),
        ("credential.helper cache", True),
        (" (ขั้นที่ 9) ก่อนวาง token ตอน ", False),
        ("git clone", True),
        (" (ขั้นที่ 10) เพื่อให้ Git จำไว้ใช้ต่อถึง LAB 2–3", False),
    ], 20, "middle", INK, 500)
    return svg(1456, 544, o)


def pat_sub_art():
    """ลายเส้น SVG มินิมอลรูปโล่และกุญแจ สำหรับหน้าคั่นย่อยช่วงสร้าง Token ของ LAB 1"""
    o = '<circle cx="300" cy="270" r="220" fill="none" stroke="#7fe3dc" stroke-width="2" opacity=".22" stroke-dasharray="10 10"/>'
    o += '<circle cx="300" cy="270" r="168" fill="none" stroke="#ffffff" stroke-width="1.5" opacity=".18"/>'
    # โล่
    o += ('<path d="M300 92 L420 138 V264 C420 344 366 402 300 434 C234 402 180 344 180 264 V138 Z" '
          'fill="rgba(15,143,140,.18)" stroke="#7fe3dc" stroke-width="4" stroke-linejoin="round"/>')
    o += ('<path d="M300 120 L394 156 V260 C394 324 352 372 300 400 C248 372 206 324 206 260 V156 Z" '
          'fill="none" stroke="#ffffff" stroke-width="2" opacity=".45" stroke-linejoin="round"/>')
    # กุญแจด้านในโล่
    o += '<circle cx="268" cy="252" r="34" fill="none" stroke="#ffd58a" stroke-width="6"/>'
    o += '<circle cx="268" cy="252" r="12" fill="#e87f1c"/>'
    o += '<path d="M302 252 H374 M346 252 V276 M366 252 V270" fill="none" stroke="#ffd58a" stroke-width="6" stroke-linecap="round"/>'
    # ป้ายเล็กด้านล่าง
    o += r(214, 466, 172, 34, "rgba(255,255,255,.12)", "#7fe3dc", 17, 1.5)
    o += t(300, 489, "github_pat_", 17, "middle", "#ffffff", 700, True)
    return '<svg class="dg art subart" viewBox="0 0 560 540" aria-hidden="true">%s</svg>' % o


def cover_art():
    """ลายประกอบหน้าปกและหน้าคั่น: สาย commit 5 ตัวของสัปดาห์นี้"""
    o = ""
    for k, (h_, _) in enumerate(COMMITS):
        x, y = 60 + k * 118, 470 - k * 92
        if k:
            o += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#7fe3dc" stroke-width="4" opacity=".7"/>' % (x - 118 + 70, y + 92 + 6, x + 40, y + 50)
        o += r(x, y, 150, 50, "#0f8f8c" if k < 4 else "#e87f1c", "#ffffff", 25, 2, op=.95) + t(x + 75, y + 33, h_, 19, "middle", "#fff", 700, True)
    o += r(486, 52, 70, 28, "#15803d", "none", 4) + t(521, 72, "main", 16, "middle", "#fff", 700, True)
    return '<svg class="dg art" viewBox="0 0 700 560" aria-hidden="true">%s</svg>' % o


def distributed_ml():
    """Git แบบ distributed กับการเทรนโมเดลข้ามหลายสภาพแวดล้อม (README 1.2)"""
    o = r(20, 14, 860, 154, GHS, GH, 12, 2.5)
    o += t(42, 50, "Remote repository", 24, fill=GH, w=700, mono=True)
    o += t(858, 49, "สำเนาประวัติการทดลองนอกเครื่อง", 20, "end", MUT, 600)
    xs = [106, 368, 630]
    for k, h_ in enumerate(("af1c8f3", "ed212b4", "bfc8b3e")):
        if k:
            o += arrow(xs[k - 1] + 168, 113, xs[k] - 4, 113, GH, 3.5, size=12)
        o += cm(xs[k], 86, h_, "", 164, 54, 22)
    envs = [("เครื่องส่วนตัว", RP, RPS), ("container devtools", ST, STS), ("เครื่องเซิร์ฟเวอร์ GPU", WD, WDS)]
    cxs = [159, 450, 741]
    o += ln(cxs[0], 286, cxs[0], 256, ORANGE, 3.5) + ln(cxs[2], 286, cxs[2], 256, ORANGE, 3.5)
    o += ln(cxs[0], 256, cxs[2], 256, ORANGE, 3.5)
    o += arrow(450, 286, 450, 174, ORANGE, 4.5, size=16)
    o += r(356, 198, 188, 42, "#fff", ORANGE, 21, 2.5) + t(450, 227, "git push", 22, "middle", "#b35c0a", 700, True)
    for k, (name, col, soft) in enumerate(envs):
        x = 20 + k * 291
        cx = cxs[k]
        o += r(x, 286, 278, 360, soft, col, 12, 2.5)
        o += t(cx, 324, name, 22, "middle", col, 700)
        o += t(cx, 352, "Local repository", 19, "middle", MUT, 600, True)
        for j, h_ in enumerate(("af1c8f3", "ed212b4", "bfc8b3e")):
            cy = 370 + j * 58
            if j:
                o += arrow(cx, cy - 18, cx, cy - 2, col, 2.5, size=9)
            o += cm(cx - 72, cy, h_, "", 144, 38, 19)
        o += r(x + 14, 542, 250, 88, "#fff", col, 8, 1.8)
        o += t(cx, 577, "commit ในเครื่องได้ทันที", 20, "middle", INK, 600)
        o += t(cx, 609, "แม้ไม่มีอินเทอร์เน็ต", 20, "middle", MUT, 600)
    return svg(900, 660, o)


def commit_mlops():
    """การระบุรหัส commit กำกับค่า accuracy ในงาน MLOps (README 1.4)"""
    o = r(70, 24, 760, 116, "#fff", ORANGE, 12, 2.5) + num(116, 82, 1, ORANGE, 22)
    o += t(156, 70, "รายงานค่า accuracy พร้อมรหัส commit", 24, fill=RP, w=700)
    o += rich(156, 108, [("ใส่รหัส ", False), ("bfc8b3e", True), (" กำกับไว้กับผลการทดลองที่รายงาน", False)], 19, fill=INK)
    o += arrow(450, 146, 450, 200, RP, 4)
    o += panel(70, 204, 760, 156, "commit bfc8b3e", "โค้ดและผลวัดของรุ่นเดียวกันในประวัติ", RP, RPS)
    o += chip(110, 292, "train.py", "", 310, 48, False, 20) + chip(480, 292, "result.txt", "", 310, 48, False, 20)
    o += arrow(450, 366, 450, 420, GREEN, 4)
    o += r(70, 424, 760, 112, "#eef9f1", GREEN, 12, 2.5) + tick(116, 480, 22)
    o += t(156, 468, "เพื่อนร่วมทีมเปิดดูและลองรันซ้ำเพื่อเทียบผลได้", 23, fill=GREEN, w=700)
    o += rich(156, 506, [("สนับสนุนแนวคิด ", False), ("reproducibility", True), (" (ในหัวข้อ 3.2)", False)], 19, fill=INK)
    return svg(900, 560, o)


def status_local_only():
    """git status เทียบเฉพาะข้อมูลในเครื่อง ต้อง git fetch ก่อนจึงทราบว่า GitHub เปลี่ยน (README 1.6)"""
    o = panel(20, 16, 860, 166, "GitHub (remote: origin)", "repository บนอินเทอร์เน็ต", GH, GHS)
    o += cm(60, 114, "af1c8f3", "", 136, 46, 19) + arrow(204, 137, 266, 137, GH, 3, size=12)
    o += tag(365, 80, "main", GREEN, True, 15)
    o += r(272, 114, 186, 46, ORANGE, "none", 23) + t(365, 144, "commit ใหม่", 19, "middle", "#fff", 700)
    o += t(494, 132, "มีความเปลี่ยนแปลงใหม่บน GitHub", 19, fill=GH, w=600)
    o += t(494, 158, "เครื่องเรายังไม่ทราบจนกว่าจะสั่ง git fetch", 16, fill=MUT)
    o += arrow(220, 188, 220, 298, ORANGE, 5, size=18)
    o += r(242, 210, 148, 40, "#fff", ORANGE, 8, 2.5) + t(316, 237, "git fetch", 21, "middle", "#b35c0a", 700, True)
    o += t(408, 237, "อัปเดต origin/main ให้รู้ว่า GitHub เปลี่ยน", 19, fill="#b35c0a", w=600)
    o += panel(20, 304, 860, 256, "devtools (local)", "ข้อมูลที่อยู่ในเครื่องของเราเท่านั้น", RP, RPS)
    o += tag(128, 394, "origin/main", RED, False, 15) + tag(128, 424, "main", GREEN, True, 15)
    o += cm(60, 460, "af1c8f3", "", 136, 46, 19)
    o += arrow(206, 483, 380, 483, RP, 3, "6 5", 12) + t(293, 470, "เทียบในเครื่อง", 16, "middle", RP, 600)
    o += sterm(390, 394, 460, [("$ git status", "#ffd28a"), "On branch main", "Your branch is up to date with 'origin/main'."],
               title="เทียบ main กับ origin/main ในเครื่องเท่านั้น", size=15)
    o += t(390, 540, "git status ไม่ติดต่อ GitHub จึงยังไม่เห็น commit ใหม่", 17, fill=RED, w=600)
    return svg(900, 580, o)


# ------------------------------------------------------------------ widget (DOM + JavaScript เล็กน้อย ไม่ใช้ไลบรารี ไม่ใช้เครือข่าย)
def w_chain():
    return ('<div class="wg" id="w-chain"><div class="wl"><div class="wbar"><button class="wbtn" data-a="commit">git commit</button>'
            '<button class="wbtn alt" data-a="reset">เริ่มใหม่</button><span class="whint"></span></div>'
            '<div class="chainbox"><div class="chainx"></div><div class="axis"><span>เก่า</span><i></i><span>ใหม่</span></div></div></div>'
            '<div class="wr"><div class="lbl2">git log --oneline <span>แสดง commit ล่าสุดไว้บนสุด</span></div><pre class="term"></pre></div></div>')


def w_areas():
    cols = "".join('<div class="area %s"><h5>%s</h5><div class="slot"></div></div>' % (c, n)
                   for c, n in (("wd", "Working directory"), ("st", "Staging area"), ("rp", "Repository")))
    return ('<div class="wg" id="w-areas"><div class="wl"><div class="wbar"><button class="wbtn th" data-a="edit">แก้ไฟล์ <span>train.py</span></button>'
            '<button class="wbtn" data-a="add">git add train.py</button><button class="wbtn" data-a="commit">git commit</button>'
            '<button class="wbtn alt" data-a="reset">เริ่มใหม่</button></div><div class="areas">%s</div><div class="wmsg"></div></div>'
            '<div class="wr"><div class="lbl2">git status <span>ข้อความจำลองตามรูปแบบจริงของ Git</span></div><pre class="term"></pre></div></div>') % cols


def w_remote():
    return ('<div class="wg" id="w-remote"><div class="wl"><div class="wbar"><button class="wbtn" data-a="commit">git commit</button>'
            '<button class="wbtn" data-a="push">git push</button><button class="wbtn bad" data-a="rm">ลบ container</button>'
            '<button class="wbtn" data-a="clone">git clone</button><button class="wbtn alt" data-a="reset">เริ่มใหม่</button></div>'
            '<div class="site gh"><h5>GitHub (remote) <span>origin</span></h5><div class="rowx"></div></div>'
            '<div class="site lo"><h5>devtools (local)</h5><div class="rowx"></div></div></div>'
            '<div class="wr"><div class="lbl2">git status <span>ข้อความจำลองตามรูปแบบจริงของ Git</span></div><pre class="term"></pre>'
            '<div class="wmsg"></div></div></div>')


def fxw(v):
    return 60 + (v - 0.84) / 0.08 * 520


def w_run():
    plot = ""
    for g in range(9):
        v = 0.84 + g * 0.01
        plot += ln(fxw(v), 20, fxw(v), 330, "#e3e9ef", 1.5)
        if g % 2 == 0:
            plot += t(fxw(v), 360, "%.2f" % v, 19, "middle", MUT, 500, True)
    plot += ln(fxw(0.84), 330, fxw(0.92), 330, MUT, 2.5) + t(320, 396, "accuracy ของแต่ละครั้งที่รัน", 19, "middle", MUT, 600) + '<g class="pts"></g>'
    return ('<div class="wg" id="w-run"><div class="wl"><pre class="code codeline">X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2'
            '<span class="seed">, random_state=42</span>)</pre><div class="wbar"><button class="wbtn" data-a="run">python train.py</button>'
            '<button class="wbtn alt" data-a="seed">เพิ่ม random_state=42</button><button class="wbtn alt" data-a="reset">เริ่มใหม่</button></div>'
            '<pre class="term"></pre></div><div class="wr"><div class="plot">%s</div><div class="wmsg"></div></div></div>') % svg(640, 410, plot)


def w_sort():
    bins = "".join('<div class="area %s"><h5>%s</h5><div class="slot"></div></div>' % (c, n)
                   for c, n in (("keep", "ควรอยู่ใน Git"), ("skip", "ไม่ควรอยู่ใน Git"), ("ban", "ห้ามอยู่ใน Git")))
    return ('<div class="wg" id="w-sort"><div class="wl"><div class="ask"><span class="q">ไฟล์นี้ควรอยู่ใน Git หรือไม่</span><span class="cur"></span></div>'
            '<div class="wbar"><button class="wbtn" data-a="keep">ควร</button><button class="wbtn" data-a="skip">ไม่ควร</button>'
            '<button class="wbtn bad" data-a="ban">ห้าม</button><button class="wbtn alt" data-a="reset">เริ่มใหม่</button></div>'
            '<div class="wmsg"></div></div><div class="wr"><div class="areas">%s</div></div></div>') % bins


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

WJS = r"""
(function(){
  const $=(r,s)=>r.querySelector(s), $$=(r,s)=>[...r.querySelectorAll(s)];
  const C=%s;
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

  /* 1 · สายของ commit */
  (function(){ const w=document.getElementById('w-chain'); if(!w) return; let n=1;
    function draw(){
      $(w,'.chainx').innerHTML=C.map((c,i)=>'<div class="cnode'+(i<n?'':' empty')+(i===n-1?' head':'')+'"><span class="ptag">HEAD -> main</span><span class="cpill'+(i===n-1&&n>1?' new':'')+'">'+c[0]+'</span><span class="msg">'+(i<n?E(c[1]):'&nbsp;')+'</span></div>').join('');
      $(w,'.term').innerHTML='<span class="y">$ git log --oneline</span>\n'+C.slice(0,n).map((c,i)=>'<span class="y">'+c[0]+'</span>'+(i===n-1?' <span class="c">(HEAD -> </span><span class="g">main</span><span class="c">)</span>':'')+' '+E(c[1])).reverse().join('\n');
      $(w,'[data-a=commit]').disabled=n>=C.length;
      $(w,'.whint').textContent=n>=C.length?'ครบ 5 commit ของสัปดาห์นี้แล้ว':'มี '+n+' commit · กด git commit เพื่อเพิ่ม commit ถัดไป';
    }
    bind(w,a=>{ if(a==='commit'&&n<C.length) n++; if(a==='reset') n=1; draw(); }); draw(); })();

  /* 2 · พื้นที่ 3 ส่วน */
  (function(){ const w=document.getElementById('w-areas'); if(!w) return; let s;
    const init=()=>({exists:false,dirty:false,staged:null,tracked:false,n:1,msg:'เริ่มต้น: repository มี 1 commit และยังไม่มีไฟล์ <code>train.py</code>'});
    function status(){
      let o='<span class="y">$ git status</span>\nOn branch main\n';
      const untracked=s.exists&&!s.tracked&&!s.staged, mod=s.dirty&&(s.tracked||s.staged);
      if(s.staged) o+='Changes to be committed:\n  (use "git restore --staged &lt;file&gt;..." to unstage)\n<span class="g">\t'+(s.staged==='new'?'new file:   ':'modified:   ')+'train.py</span>\n\n';
      if(mod) o+='Changes not staged for commit:\n  (use "git add &lt;file&gt;..." to update what will be committed)\n  (use "git restore &lt;file&gt;..." to discard changes in working directory)\n<span class="r">\tmodified:   train.py</span>\n\n';
      if(untracked) o+='Untracked files:\n  (use "git add &lt;file&gt;..." to include in what will be committed)\n<span class="r">\ttrain.py</span>\n\n';
      if(!s.staged) o+=untracked?'nothing added to commit but untracked files present (use "git add" to track)':mod?'no changes added to commit (use "git add" and/or "git commit -a")':'nothing to commit, working tree clean';
      return o;
    }
    function draw(){
      const [wd,st,rp]=$$(w,'.slot');
      const untracked=s.exists&&!s.tracked&&!s.staged, mod=s.dirty&&(s.tracked||s.staged);
      wd.innerHTML=s.exists?'<div class="fchip '+(untracked||mod?'red':'idle')+'"><span>train.py</span><small>'+(untracked?'untracked':mod?'modified':'ไม่มีอะไรค้าง')+'</small></div>':'';
      st.innerHTML=s.staged?'<div class="fchip green"><span>train.py</span><small>'+(s.staged==='new'?'new file':'modified')+'</small></div>':'';
      rp.innerHTML=C.slice(0,s.n).map((c,i)=>'<span class="cpill'+(i===s.n-1&&s.n>1?' new':'')+'">'+c[0]+'</span>').reverse().join('');
      $(w,'.term').innerHTML=status(); $(w,'.wmsg').innerHTML=s.msg;
    }
    bind(w,a=>{
      if(a==='reset') s=init();
      else if(a==='edit'){ if(!s.exists){ s.exists=true; s.dirty=true; s.msg='สร้าง <code>train.py</code> ใน working directory Git ยังไม่ได้ติดตามไฟล์นี้'; } else { s.dirty=true; s.msg='แก้ <code>train.py</code> ใน working directory ไฟล์ต่างจากรุ่นที่ Git เก็บไว้'; } }
      else if(a==='add'){ if(!s.exists) s.msg='ยังไม่มีไฟล์ <code>train.py</code> ให้ <code>git add</code>'; else if(!s.dirty) s.msg='ไม่มีการแก้ไขใหม่ให้ <code>git add</code>'; else { s.staged=s.tracked?'mod':'new'; s.dirty=false; s.msg='<code>git add</code> ย้ายสภาพปัจจุบันของ <code>train.py</code> เข้า staging area'; } }
      else if(a==='commit'){ if(!s.staged) s.msg='ไม่มีไฟล์ใน staging area จึงไม่เกิด commit ใหม่ (ดูบรรทัดสุดท้ายของ <code>git status</code>)'; else if(s.n>=C.length) s.msg='ครบ 5 commit แล้ว กด เริ่มใหม่ เพื่อทดลองอีกรอบ'; else { s.n++; s.tracked=true; s.staged=null; s.msg='<code>git commit</code> สร้าง commit <b>'+C[s.n-1][0]+'</b> จากไฟล์ใน staging area'; } }
      draw(); });
    s=init(); draw(); })();

  /* 3 · local กับ remote */
  (function(){ const w=document.getElementById('w-remote'); if(!w) return; let s;
    const init=()=>({l:1,r:1,alive:true,lost:0,msg:'เริ่มต้น: เพิ่ง <code>git clone</code> เสร็จ ทั้งสองฝั่งอยู่ที่ commit เดียวกัน'});
    const stack=(i,labs,cls)=>'<div class="cstack">'+labs.map(x=>'<span class="ptag '+x[1]+'">'+x[0]+'</span>').join('')+'<span class="cpill '+cls+'">'+C[i][0]+'</span></div>';
    function draw(){
      const [gh,lo]=$$(w,'.rowx');
      gh.innerHTML=C.slice(0,s.r).map((c,i)=>stack(i,i===s.r-1?[['main','m']]:[],'')).join('');
      w.querySelector('.site.lo').classList.toggle('dead',!s.alive);
      lo.innerHTML=s.alive?C.slice(0,s.l).map((c,i)=>stack(i,[].concat(i===s.l-1?[['main','m']]:[],i===s.r-1?[['origin/main','o']]:[]),i>=s.r?'ahead':'')).join(''):'<span class="gone">container ถูกลบ'+(s.lost?' · commit ที่ยังไม่ได้ push หายไป '+s.lost+' ตัว':' · ไม่มี commit ใดหาย')+'</span>';
      const d=s.l-s.r;
      $(w,'.term').innerHTML=s.alive?'<span class="y">$ git status</span>\nOn branch main\n'+(d?'Your branch is ahead of \'origin/main\' by '+d+' commit'+(d>1?'s':'')+'.\n  (use "git push" to publish your local commits)\n':'Your branch is up to date with \'origin/main\'.\n')+'\nnothing to commit, working tree clean':'<span class="d">ไม่มี container ให้พิมพ์คำสั่ง\nกด git clone เพื่อคัดลอก repository จาก GitHub ลงมาใหม่</span>';
      $(w,'.wmsg').innerHTML=s.msg;
      $(w,'[data-a=commit]').disabled=!s.alive||s.l>=C.length; $(w,'[data-a=push]').disabled=!s.alive;
      $(w,'[data-a=rm]').disabled=!s.alive; $(w,'[data-a=clone]').disabled=s.alive;
    }
    bind(w,a=>{
      if(a==='reset') s=init();
      else if(a==='commit'){ s.l++; s.msg='commit <b>'+C[s.l-1][0]+'</b> อยู่ในเครื่องเราเท่านั้น (สีส้ม) ป้าย <code>origin/main</code> ยังอยู่ที่เดิม'; }
      else if(a==='push'){ if(s.l===s.r) s.msg='ไม่มี commit ใหม่ให้ส่ง Git ตอบว่า <code>Everything up-to-date</code>'; else { s.msg='<code>git push</code> ส่งขึ้น GitHub: <code>'+C[s.r-1][0]+'..'+C[s.l-1][0]+'  main -> main</code>'; s.r=s.l; } }
      else if(a==='rm'){ s.lost=s.l-s.r; s.alive=false; s.msg=s.lost?'commit ที่ยังไม่ได้ <code>push</code> หายไปพร้อม container':'ทุก commit อยู่บน GitHub แล้ว จึงไม่มีอะไรหาย'; }
      else if(a==='clone'){ s.alive=true; s.l=s.r; s.msg='<code>git clone</code> ได้กลับมาเฉพาะ commit ที่เคย <code>push</code> ขึ้น GitHub'; }
      draw(); });
    s=init(); draw(); })();

  /* 4 · รัน train.py */
  (function(){ const w=document.getElementById('w-run'); if(!w) return; const U=[0.865,0.905,0.885]; let seed,runs,k,busy;
    const X=v=>60+(v-0.84)/0.08*520;
    function draw(){
      $(w,'.codeline').classList.toggle('on',seed);
      const b=$(w,'[data-a=seed]'); b.classList.toggle('on',seed); b.textContent=seed?'random_state=42 เปิดอยู่':'เพิ่ม random_state=42';
      const show=runs.slice(-6);
      $(w,'.term').innerHTML=show.length?show.map(r=>'<span class="y">$ python train.py</span>\n'+(r.v===null?'<span class="d">กำลังเทรน ...</span>':'accuracy = '+r.v.toFixed(3))).join('\n'):'<span class="d">กด python train.py เพื่อรัน</span>';
      $(w,'.pts').innerHTML=show.filter(r=>r.v!==null).map((r,i)=>'<circle cx="'+X(r.v)+'" cy="'+(48+i*50)+'" r="13" fill="'+(r.s?'#15803d':'#e87f1c')+'"/><text x="'+(X(r.v)+22)+'" y="'+(56+i*50)+'" font-size="22" font-weight="700" class="m" fill="#1c2533">'+r.v.toFixed(3)+'</text>').join('');
      const vs=show.filter(r=>r.v!==null).map(r=>r.v);
      $(w,'.wmsg').innerHTML=vs.length<2?(seed?'เลขตั้งต้นของการสุ่มคงที่ การแบ่งข้อมูลจึงเหมือนเดิมทุกครั้ง':'ไม่ตั้ง <code>random_state</code>: ค่าที่แสดงคือผลจริง 3 ครั้งของ README (0.865, 0.905, 0.885) วนตามลำดับ'):'รันแล้ว '+vs.length+' ครั้ง · สูงสุดต่างจากต่ำสุด <b>'+(Math.max(...vs)-Math.min(...vs)).toFixed(3)+'</b>'+(seed&&Math.max(...vs)===Math.min(...vs)?' ผลเท่ากันทุกครั้ง':'');
      $(w,'[data-a=run]').disabled=busy;
    }
    function reset(){ seed=false; runs=[]; k=0; busy=false; }
    w.closest('.slide').addEventListener('wg-stop',()=>{ runs=runs.filter(r=>r.v!==null); busy=false; draw(); });
    bind(w,a=>{
      if(a==='reset') reset();
      else if(a==='seed'){ seed=!seed; runs=[]; k=0; }
      else if(a==='run'&&!busy){ const r={v:null,s:seed}; runs.push(r); busy=true; later(w,()=>{ r.v=seed?0.880:U[k++%%3]; busy=false; draw(); },450); }
      draw(); });
    reset(); draw(); })();

  /* 5 · อะไรควรอยู่ใน Git */
  (function(){ const w=document.getElementById('w-sort'); if(!w) return;
    const F=[['train.py','keep','ไฟล์ข้อความขนาดเล็ก ดูความต่างรายบรรทัดได้'],['complaints.csv','skip','ข้อมูลจริงมีขนาดใหญ่ และ GitHub ปฏิเสธไฟล์เกิน 100 MB'],['result.txt','keep','ทำให้เห็นว่า commit ใดได้ผลเท่าไร'],['.env','ban','ใครเข้าถึง repository ได้ก็เห็น และลบออกจากประวัติยาก'],['model.pkl','skip','เป็นไฟล์ที่สร้างใหม่ได้จากโค้ดกับข้อมูล และ Git แสดงความต่างของไฟล์ชนิดนี้ไม่ได้'],['make_data.py','keep','ไฟล์ข้อความขนาดเล็ก ดูความต่างรายบรรทัดได้']];
    const N={keep:'ควรอยู่ใน Git',skip:'ไม่ควรอยู่ใน Git',ban:'ห้ามอยู่ใน Git'}; let i,ok,placed;
    function draw(msg){
      $(w,'.cur').textContent=i<F.length?F[i][0]:'ครบทุกไฟล์';
      ['keep','skip','ban'].forEach(k=>{ $(w,'.area.'+k+' .slot').innerHTML=placed.filter(f=>f[1]===k).map(f=>'<div class="fchip"><span>'+f[0]+'</span></div>').join(''); $(w,'[data-a='+k+']').disabled=i>=F.length; });
      $(w,'.wmsg').innerHTML=msg||'เลือกคำตอบ แล้วไฟล์จะย้ายไปอยู่ในกลุ่มที่ถูกต้องพร้อมเหตุผล';
    }
    bind(w,a=>{
      if(a==='reset'){ i=0; ok=0; placed=[]; draw(); return; }
      if(i>=F.length) return;
      const f=F[i], right=a===f[1]; if(right) ok++; placed.push(f); i++;
      draw((right?'<span class="okx">ถูกต้อง</span>':'<span class="nox">ยังไม่ถูก</span>')+' · <code>'+f[0]+'</code> '+N[f[1]]+' เพราะ'+f[2]+(i>=F.length?'<br>ตอบถูก <b>'+ok+' จาก '+F.length+'</b> ไฟล์':''));
    });
    i=0; ok=0; placed=[]; draw(); })();
})();
"""

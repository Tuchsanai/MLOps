"""Offline Week 02 slide builder. See API.md. Only Python's standard library is needed."""
from __future__ import annotations

import base64
import html
import json
import re
from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT = ROOT.parent.parent / 'Week02_Git_Slides_53.html'
LABS = ('เปิดเรื่อง', 'บันทึกงานในเครื่อง', 'รับงานจาก GitHub', 'ส่งงานขึ้น GitHub', 'ทำงานกับเพื่อน', 'สรุป')
AREAS = (('Working Directory', 'โฟลเดอร์งาน'), ('Staging Area', 'ไฟล์ที่เลือก'), ('Repository', 'ประวัติในเครื่อง'))
NOTES = json.loads((ROOT / 'notes.json').read_text(encoding='utf-8'))
NOTES.setdefault('1', dict(q='ปกติถ้าอยากเก็บโค้ดเดิมไว้ลองอีกวิธี จะทำอย่างไร',
                            a='ชวนเล่าว่าเคยเก็บไฟล์ไว้กี่ชุด แล้วเปิดตัวอย่างของมินกับพลอย'))
SLIDES = {}
LAB_PAGES = defaultdict(list)
esc = html.escape


def reset():
    SLIDES.clear()
    LAB_PAGES.clear()


def _group(page):
    if page not in range(1, 54):
        raise ValueError(f'ไม่มีหน้า {page} ใน BUILD.md')
    return sum(page >= first for first in (6, 18, 28, 39, 53))


def _steps(value):
    """Return canonical guide tag and individual steps."""
    if value in (None, ''):
        return '', ()
    text = re.sub(r'\s*[-–]\s*', '–', str(value))
    text = re.sub(r'\s*,\s*', ', ', text)
    nums = []
    for piece in text.split(', '):
        if not re.fullmatch(r'[1-9]\d*(?:–[1-9]\d*)?', piece):
            raise ValueError(f'ขั้นไม่ถูกต้อง {piece!r}')
        pair = [int(v) for v in piece.split('–')]
        if pair[-1] < pair[0]:
            raise ValueError(text)
        nums.extend(range(pair[0], pair[-1]+1))
    return text, tuple(nums)


def rich(text):
    """A deliberately small inline vocabulary, safe also for shell punctuation."""
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', esc(text))
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s).replace('\n', '<br>')


def icon(name):
    return f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-{name}"/></svg>'


def _show(n, body, cls=''):
    return f'<div class="{cls}" data-show="{n}">{body}</div>'


def _many(value):
    return (value,) if isinstance(value, (str, int)) else tuple(value)


# Source catalogue. The only accepted shell instructions are whole, verbatim
# guide commands. A reference never falls back to the same text in another lab.
@dataclass(frozen=True)
class Record:
    lab: int
    step: int
    cmd: str
    out: str
    cwd: str
    src: str


def _load():
    records, guides = {}, {}
    for lab in range(1, 5):
        book = (ROOT.parent.parent / ('00_LAB1', '01_LAB2', '02_LAB3', '03_LAB4')[int(lab) - 1] / 'README.md').read_text(encoding='utf-8')
        parts = re.split(r'^## (\d+)\. ', book, flags=re.M)
        for num, body in zip(parts[1::2], parts[2::2]):
            guides[lab, int(num)] = body
        steps = json.loads((ROOT / f'rec/lab{lab}.json').read_text(encoding='utf-8'))
        for step in steps:
            n = step['n']
            guide = guides[lab, n]
            blocks = re.findall(r'^```(?:bash|powershell)\n(.*?)^```', guide, re.M | re.S)
            for block in blocks:
                for line in block.splitlines():
                    if line.startswith('ssh -p '):
                        src = f'L{lab}.{n}.ssh'
                        records[src] = Record(lab, n, line, '', '', src)
            for i, row in enumerate(step['cmds']):
                key = src = f'L{lab}.{n}.{i}'
                cmd, result = row['cmd'], row['out']
                if not cmd or not any('\n'+cmd+'\n' in '\n'+block for block in blocks):
                    raise ValueError(f'{key} คำสั่งไม่ตรงคู่มือ LAB {lab} ขั้น {n}: {cmd!r}')
                if lab == 2 and n == 10:
                    cmd = cmd.replace('Tuchsanai', 'OWNER')
                if key == 'L3.11.0':
                    # First push into an empty remote (guide), not the repeated push in rec.
                    matches = re.findall(r'^```text\n(.*?)\n^```', guide, re.S | re.M)
                    result, = (s for s in matches if '[new branch]' in s)
                    src = 'LAB3.md.11'
                if key in records:
                    raise ValueError(f'รหัสซ้ำ {key}')
                records[key] = Record(lab, n, cmd, result, row['cwd'], src)
    extra = json.loads((ROOT / 'rec/extra.json').read_text(encoding='utf-8'))
    for j, group in enumerate(extra):
        if group['name'] != 'ก่อน fetch':
            raise ValueError(group['name'])
        for i, row in enumerate(group['cmds']):
            key = f'extra.{j}.{i}'
            if not any(r.lab == 4 and r.cmd == row['cmd'] for r in records.values()):
                raise ValueError(f'{key} ไม่มีคำสั่งนี้ใน LAB 4')
            records[key] = Record(4, 8, row['cmd'], row['out'], row['cwd'], key)
    return records, guides


REC, GUIDES = _load()


def record(ref):
    if ref not in REC:
        raise ValueError(f'ไม่มีคำสั่ง {ref!r}')
    return REC[ref]


def cmd(ref):
    return record(ref).cmd


def _check(page, steps, ref):
    rec = record(ref)
    # Step 9 of LAB 2 explicitly points back to the command from step 5.
    if rec.lab != _group(page) or (rec.step not in steps and not (page == 26 and ref == 'L2.5.0')):
        raise ValueError(f'หน้า {page} ใช้ {ref} จากต่าง LAB หรือผิดขั้น {steps}')
    return rec


def _mark(text, **groups):
    """Highlight literal substrings without ever altering the source text."""
    regions = []
    for css, needles in groups.items():
        for needle in _many(needles):
            if not needle or needle not in text:
                raise ValueError(f'ไม่พบ {needle!r} ใน {text!r}')
            for m in re.finditer(re.escape(needle), text):
                regions.append((m.start(), m.end(), css))
    result, pos = '', 0
    for a, b, css in sorted(regions):
        if a < pos:
            raise ValueError(f'ช่วงเน้นข้อความซ้อนกันใน {text!r}')
        result += esc(text[pos:a]) + f'<b class="{css}">{esc(text[a:b])}</b>'
        pos = b
    return result + esc(text[pos:])


@dataclass(frozen=True)
class Output:
    ref: str
    selection: tuple
    marked: str
    big: bool


def out(ref, lines=None, *, lit=(), mint=(), dim=(), big=False):
    """Pick zero-based line numbers or unique literal matches, in source order."""
    rows = record(ref).out.splitlines()
    if not rows:
        raise ValueError(f'{ref} ไม่มีข้อความตอบกลับ')
    picked = []
    for item in range(len(rows)) if lines is None else _many(lines):
        if isinstance(item, str):
            matches = [i for i, row in enumerate(rows) if item and item in row]
            if len(matches) != 1:
                raise ValueError(f'{ref} พบ {item!r} จำนวน {len(matches)} บรรทัด')
            item = matches[0]
        if item not in range(len(rows)) or (picked and item <= picked[-1]):
            raise ValueError(f'{ref} เลขบรรทัดผิดหรือลำดับผิด {item}')
        picked.append(item)
    text = '\n'.join(rows[i] for i in picked)
    if not text.strip():
        raise ValueError(f'{ref} เลือกผลว่าง')
    return Output(ref, tuple(picked), _mark(text, lit=lit, mint=mint, dim=dim), big)


def _command(ref):
    text = cmd(ref)
    change = [s for s in ('OWNER', 'Somchai Student', 'ML Student', 'student@example.com') if s in text]
    marked = _mark(text, replace=change, danger=('XXXXXXXX',) if 'XXXXXXXX' in text else ())
    return f'<code data-ref="{ref}" data-cmd="{esc(text)}">{marked}</code>'


def _result(result):
    rec = record(result.ref)
    label = rec.cmd.split(' -m ')[0]
    if len(label) > 34:
        label = ' '.join(label.split()[:2])
    ids = ','.join(map(str, result.selection))
    return (f'<div class="result"><div class="result-label">{icon("out")}<span>ผลจาก <code>{esc(label)}</code></span></div>'
            f'<pre class="term{" big" if result.big else ""}" data-src="{rec.src}" data-pick="{ids}">{result.marked}</pre></div>')


@dataclass(frozen=True)
class Frame:
    name: str
    refs: tuple
    art: str
    say: str
    results: tuple
    bar: str


def frame(name, refs, art, say, result=(), *, bar=''):
    refs = tuple(refs.split()) if isinstance(refs, str) else tuple(refs)
    results = (result,) if isinstance(result, Output) else tuple(result)
    for ref in refs:
        record(ref)
    for r in results:
        if not isinstance(r, Output) or r.ref not in refs:
            raise ValueError(f'{name} ผลรันต้องมาจากคำสั่งในจังหวะนี้')
    return Frame(name, refs, art, say, results, bar)


@dataclass
class Slide:
    page: int
    title: str
    group: int
    steps: tuple
    tag: str
    count: int
    kind: str
    body: object   # HTML or a renderer called after LAB_PAGES has been resolved
    beats: tuple = ()


def _add(page, title, steps, count, kind, body, beats=()):
    if page in SLIDES:
        raise ValueError(f'หน้า {page} ซ้ำ')
    group = _group(page)
    tag, nums = _steps(steps)
    if any((group, step) not in GUIDES for step in nums):
        raise ValueError(f'หน้า {page} ไม่มีขั้นนี้ในคู่มือ {tag}')
    if count not in range(1, 6):
        raise ValueError(f'หน้า {page} ต้องมี 1–5 จังหวะ')
    SLIDES[page] = Slide(page, title, group, nums, tag, count, kind, body, beats)


def _link(page, *, term=None, step=None):
    for beat, refs in enumerate(SLIDES[page].beats, 1):
        for ref in refs:
            r = record(ref)
            if r.step == step or (term and (r.cmd.startswith(term) or term == '.gitignore' and term in r.cmd)):
                return f'data-go="{page}" data-beat="{beat}"'
    return f'data-go="{page}"'


def _header(p):
    context = LABS[p.group]
    right = ''
    if p.tag:
        right = f'<div class="lab">{icon("book")}คู่มือ LAB {p.group} <i></i> ขั้นที่ {p.tag}</div>'
    elif 1 <= p.group <= 4:
        right = f'<div class="lab">{icon("book")}LAB {p.group}</div>'
    return (f'<header><div class="meta"><div class="topic">{icon("branch")}<b>MLOps</b><span>Week 02</span>'
            f'<i></i>{context}</div>{right}</div><h1>{esc(p.title)}</h1></header>')


def _tabs(names):
    return ('<nav class="steps" aria-label="จังหวะการสอน">' +
            ''.join(f'<button class="step" data-index="{i}"><span class="num">{i}</span>{esc(n)}</button>'
                    for i, n in enumerate(names, 1)) + '</nav>')


def _say(*texts):
    return ('<p class="takeaway" aria-live="polite">' +
            ''.join(f'<span data-show="{i}">{rich(t)}</span>' for i, t in enumerate(texts, 1)) + '</p>')


def _bar(text, mode, lower):
    title = f'<code>{esc(text)}</code>' if text.startswith('/') else f'<strong>{esc(text)}</strong>'
    button = ''
    if mode:
        caption = {'all':'คัดลอกทั้งชุด', 'step':'คัดลอกขั้นนี้', 'window':'คัดลอกส่วนนี้'}[mode]
        button = f'<button class="copy" data-mode="{mode}">{icon("copy")}<span>{caption}</span></button>'
    return f'<div class="tbar{" lower" if lower else ""}">{icon("term")}{title}{button}</div>'


def _terminal(number, beats, bar, copy):
    groups = []
    last_step = {}
    for i, f in beats:
        if not f.refs:
            if not last_step:
                raise ValueError(f'หน้า {number} จังหวะแรกต้องมีคำสั่ง')
            last_step[max(last_step)] = i
            continue
        last_step[i] = i
        for ref in f.refs:
            r = record(ref)
            window = f.bar or bar
            if r.cmd.startswith('ssh '):
                window = 'PowerShell'
            elif r.lab == 4:
                person = 'พลอย' if r.step in (6, 7, 11) else 'มิน'
                window = 'หน้าต่างของ' + person
            if not groups or groups[-1][0] != window:
                groups.append((window, {}))
            groups[-1][1].setdefault(i, []).append(ref)
    if not groups:
        raise ValueError(f'หน้า {number} ไม่มีคำสั่ง')
    mode = 'window' if copy and copy != 'step' and len(groups) > 1 else copy
    parts = []
    for idx, (text, rows) in enumerate(groups):
        parts.append('<div class="window">' + _bar(text, mode, idx > 0))
        for i, refs in rows.items():
            codes = '\n'.join(_command(ref) for ref in refs)
            parts.append(f'<div class="row" data-row="{i}" data-through="{last_step[i]}"><span class="num" aria-hidden="true">{i}</span>'
                         f'<div class="lines">{codes}</div></div>')
        parts.append('</div>')
    if any(f.results for i, f in beats):
        parts.append('<div class="results" aria-live="polite">')
        for i, f in beats:
            if not f.refs:
                # A second look at the same command (e.g. the two labels on page 43).
                parts.append(_show(i, body, 'response'))
                continue
            if f.results:
                body = ''.join(_result(r) for r in f.results)
            elif f.refs and all(not record(ref).out for ref in f.refs):
                body = f'<div class="quiet">{icon("tick")}เมื่อสำเร็จจะไม่มีข้อความตอบกลับ</div>'
            else:
                body = ''
            parts.append(_show(i, body, 'response'))
        parts.append('</div>')
    return '<div class="terminal" aria-label="ชุดคำสั่ง">' + ''.join(parts) + '</div>'


def demo(page, title, steps, frames, *, bar='devtools', copy='all', rounds=False, width=748):
    """All commands stay in view. Use rounds=True for independent command sets."""
    beats = list(enumerate(frames, 1))
    nums = _steps(steps)[1]
    for _, f in beats:
        for ref in f.refs:
            _check(page, nums, ref)
    if page == 26:
        copy = False
    if not 680 <= width <= 828:
        raise ValueError('ความกว้างเทอร์มินัลต้องอยู่ระหว่าง 680 และ 828')
    if rounds:
        left = ''.join(_show(i, _terminal(page, [(i, f)], bar, copy), 'round') for i, f in beats)
    else:
        left = _terminal(page, beats, bar, copy)
    art = ''.join(_show(i, f.art, 'art') for i, f in beats)
    body = (_tabs(f.name for _, f in beats) + f'<div class="spread" style="--left:{width}px"><div class="console">{left}</div>'
            f'<div class="diagram">{art}</div></div>' + _say(*(f.say for _, f in beats)))
    _add(page, title, steps, len(beats), 'demo', body, tuple(f.refs for i, f in beats))

# Reusable illustration primitives. View boxes keep the same coordinates on each beat.
def pic(name, alt=''):
    if not re.fullmatch(r'[a-z0-9-]+', name) or not (ROOT / 'img' / f'{name}.jpg').is_file():
        raise ValueError(f'ไม่มีภาพ {name!r}')
    return f'<img class="photo" data-zoom src="@img:{name}@" alt="{esc(alt or name)}">'


def _svg(label, body, w=700, h=502):
    return (f'<svg class="picture" viewBox="0 0 {w} {h}" role="img" data-zoom '
            f'aria-label="{esc(label)}">{body}</svg>')


def _text(x, y, txt, size=28, cls='', anchor='middle'):
    return (f'<text class="{cls}" x="{x}" y="{y}" style="text-anchor:{anchor};'
            f'font-size:{size}px">{esc(str(txt))}</text>')


def _use(name, x, y, scale=1):
    return f'<use href="#{name}" transform="translate({x} {y}) scale({scale})"/>'


def _arrow(x1, x2, y, color='#d56a18', weight=6):
    dx = -16 if x2 > x1 else 16
    return (f'<path d="M{x1} {y}H{x2}m{dx} -14L{x2} {y}l{dx} 14" stroke="{color}" '
            f'stroke-width="{weight}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def setup(k):
    body = SETUP.split(f'<g data-show="{k}">')[1].split('<g data-show=')[0].split('</svg>')[0]
    return _svg(('จาก PowerShell เข้า devtools', 'เข้าโฟลเดอร์งาน', 'ตั้งชื่อ อีเมล และสาขา')[k-1],
                '<g>' + body, 620)


def folder(name, init=False, inspect=False):
    inside = ''
    if init:
        inside = ('<g transform="translate(350 161)">'
                  '<path d="M-75 58V-50Q-75-61-64-61H-9L8-45H65Q76-45 76-34V58Z" fill="#167e78" stroke="#153A54" stroke-width="4"/>'
                  '<rect x="-79" y="-32" width="158" height="94" rx="11" fill="#93e4cf" stroke="#153A54" stroke-width="4"/>'
                  + _text(0, 23, '.git', 38, 'mono') + '</g>')
    if inspect:
        inside += ('<circle cx="350" cy="166" r="108" stroke="#d96e1d" stroke-width="7" fill="none"/>'
                   '<path d="M430 92l50-46" stroke="#d96e1d" stroke-width="18" stroke-linecap="round"/>')
    return _svg(name, '<ellipse cx="345" cy="375" rx="193" ry="15" fill="#e2e9f1"/>'
                '<path d="M170 354V171q0-14 16-14h96l34 31h181q17 0 17 16v150Z" fill="#e5a442" stroke="#304965" stroke-width="5" stroke-linejoin="round"/>'
                + inside +
                '<path d="M169 351q-2 18 15 18h305q17 0 21-17l30-112q4-14-12-14H215q-13 0-16 14Z" fill="url(#folder)" stroke="#304965" stroke-width="5"/>'
                '<path d="M207 248q2-11 12-11h303" stroke="#fff3c0" stroke-width="7" stroke-linecap="round" fill="none"/>'
                + _text(346, 315, name, 34, 'mono')
                + _text(350, 451, 'เห็นโฟลเดอร์ที่ซ่อนอยู่' if inspect else 'พร้อมเก็บประวัติ ยังไม่มีรุ่น' if init else 'โฟลเดอร์ว่าง', 28, 'green' if init else 'sub'))


def _area_icons(stage, version):
    stack = '<use href="#tray-file"/>'
    if len(stage) == 2:
        stack = ('<use href="#tray-file" x="-22" style="--edge:#246994;--sheet:#e2f2ff;--fold:#b0d7f1"/>'
                 '<use href="#tray-file" x="22" y="8" style="--edge:#167561;--sheet:#e4fff4;--fold:#a1dbc7"/>')
    tray = (f'<g color="#1a485b" style="--back:#5dafa9;--front:#89daca"><use href="#tray"/>{stack}<use href="#tray-face"/></g>'
            if stage else '<g color="#93a6b9" style="--back:#e2e9ef;--front:#f0f4f7"><use href="#tray"/><use href="#tray-face"/></g>')
    book = ('<g color="#17395b" style="--back:#5a85b3;--front:#79addc"><use href="#album"/>'
            + _text(11, 11, f'v{version}', 28, 'mono') + '</g>' if version else
            '<g color="#9eafc2" style="--back:#e2e9ef;--front:#f0f4f7"><use href="#album"/><path d="M-5 0h31" stroke="currentColor" stroke-width="4"/></g>')
    return '<use href="#work"/>', tray, book


FILES = ('train.py', 'config.py', 'README.md')


def areas(stage=(), version=0, *, files=FILES, saved=None, commit='', check=False):
    stage = _many(stage)
    if saved is None:
        saved = files if version >= 2 else files[:1] if version else ()
    columns = [files, stage, _many(saved)]
    colors = ['#68439a', '#246994', '#167561']
    svg = ('<rect x="251" y="12" width="198" height="447" rx="20" fill="#ebf9f4" stroke="#2b9989" stroke-width="3"/>'
           + _text(350, 430, 'เข้ารุ่นนี้', 25, 'green') if check else '')
    for j, (x, names, art) in enumerate(zip((118, 350, 582), columns, _area_icons(stage, version))):
        en, th = AREAS[j]
        svg += _text(x, 43, en, 23 if j == 0 else 25) + _text(x, 78, th, 23, 'sub')
        svg += f'<g transform="translate({x} 183)">{art}</g>'
        if not names:
            empty = 'ไม่มีไฟล์รอเก็บ' if version else 'ยังไม่ได้เลือก'
            svg += _text(x, 311, 'ยังไม่มีรุ่น' if j == 2 else empty, 24, 'sub')
        for k, name in enumerate(names):
            ink = colors[files.index(name) % len(colors)]
            y = 311 + 55*k
            svg += (f'<use href="#file-icon" x="{x-87}" y="{y-25}" color="{ink}" fill="{ink}18"/>'
                    f'<text class="mono" x="{x-52}" y="{y}" style="text-anchor:start;font-size:24px;fill:{ink}">{esc(name)}</text>')
    if not check:
        svg += _use('carry' if stage else 'pending', 234, 185)
        svg += _use('carry' if commit else 'pending', 466, 185)
    if commit:
        svg += _text(582, 311 + len(columns[2])*55, commit, 24, 'mono green')
    return _svg('Working Directory, Staging Area, Repository', svg)


def paper(name, lines, *, new=(), old=(), red=(), start=1, size=27):
    """A file, not simulated terminal output. Highlighted line numbers start at 1."""
    rows = lines.split('\n') if isinstance(lines, str) else list(lines)
    new, old = _many(new), _many(old)
    if not rows or any(i not in range(1, len(rows)+1) for i in new + old) or size < 20:
        raise ValueError(f'ตรวจบรรทัดและขนาดตัวอักษรของ {name}')
    text = '\n'.join(rows)
    for token in _many(red):
        if not token or token not in text:
            raise ValueError(f'{name} ไม่มี {token!r}')
    content = ''
    for i, line in enumerate(rows, 1):
        css = 'added' if i in new else 'removed' if i in old else ''
        marked = _mark(line, red=[s for s in _many(red) if s in line])
        content += (f'<div class="source-line {css}"><span>{start+i-1}</span>'
                    f'<code>{marked}</code></div>')
    return (f'<div class="paper" style="--file-size:{size}px"><div class="filename">'
            f'<svg viewBox="-2 -2 28 36"><use href="#file-icon" fill="#e5f1f9"/></svg>{esc(name)}</div>{content}</div>')


def written(*refs, highlight=True, size=27):
    """Construct the file from the quoted echo arguments, never by running them."""
    lines, file = [], ''
    for ref in refs:
        m = re.fullmatch(r"""echo (['"])(.*?)\1 (>>?) (\S+)""", cmd(ref), re.S)
        if not m or (file and m[4] != file) or record(ref).lab != record(refs[0]).lab:
            raise ValueError(f'ไม่ใช่คำสั่งเขียนไฟล์เดียวกัน {ref}')
        file = m[4]
        if m[3] == '>':
            lines = []
        start = len(lines)+1
        lines.extend(m[2].splitlines())
    sheet = paper(file, lines, new=range(start, len(lines)+1) if highlight else (), size=size)
    return f'<div class="written" data-written="{esc(" ".join(refs))}">{sheet}</div>'


def papers(*sheets):
    return '<div class="papers">' + ''.join(sheets) + '</div>'


def config(token=True):
    """Show the remote URL fragment using the same mock address as the command."""
    ref = 'L2.10.0' if token else 'L2.10.2'
    url = cmd(ref).split()[-1]
    sheet = paper('.git/config', ['[remote "origin"]', '  url = ' + url],
                  red='XXXXXXXX' if token else (), size=22)
    sheet = sheet.replace('github.com/', 'github.com/<wbr>')
    return f'<div class="written" data-written="{ref}">{sheet}</div>'


def iris_change():
    old, new = re.findall(r'`(X = [^`]+)`', GUIDES[4, 7])
    sheet = paper('iris.py', [old, new], old=1, new=2, size=20)
    return f'<div class="written" data-written="L4.7.0">{sheet}</div>'


def versions(names, current=None):
    """Horizontal version list, with a short caption under each node."""
    n = len(names)
    if not 1 <= n <= 5:
        raise ValueError(names)
    coords = [350] if n == 1 else [80 + i*540/(n-1) for i in range(n)]
    svg = f'<path d="M{coords[0]} 220H{coords[-1]}" stroke="#8eb9bc" stroke-width="8"/>'
    for i, (x, name) in enumerate(zip(coords, names), 1):
        last = i == (current or n)
        if last:
            svg += f'<circle cx="{x}" cy="220" r="55" fill="#ffead2" stroke="#ec8d34" stroke-width="3"/>'
            svg += _text(x, 113, 'main', 28, 'mono orange') + f'<path d="M{x} 128v32" stroke="#c6621c" stroke-width="4"/>'
        color = '#12305e' if last else '#087975'
        svg += f'<circle cx="{x}" cy="220" r="43" fill="{color}"/>' + _text(x, 232, f'v{i}', 32, 'white')
        for j, line in enumerate(name.split('\n')):
            svg += _text(x, 319+37*j, line, 24)
    return _svg('ลำดับรุ่นจากเก่าไปใหม่', svg)


def revision(names, sheet):
    items = ''.join(f'<div><b>v{i}</b><span>{esc(name)}</span></div>' for i, name in enumerate(names, 1))
    return f'<div class="revision"><div class="rev-list">{items}</div>{sheet}</div>'


def ignore(keep=(), skip=(), *, saved=False):
    """Distinguish untracked files from files already committed."""
    def column(heading, files, mark=''):
        lines = ''.join(f'<p>{mark}<code>{esc(s)}</code></p>' for s in _many(files))
        return f'<div><b>{heading}</b>{lines}</div>'
    columns = column('Git เก็บแล้ว' if saved else 'ไฟล์ใหม่ที่ Git เห็น',
                     keep, icon('tick') if saved else '')
    if skip:
        columns += column('Git ข้าม', skip)
    return f'<div class="ignore">{columns}</div>'


def _face(person, x, y, size):
    return (f'<image href="@img:face-{person}@" x="{x-size/2}" y="{y-size/2}" '
            f'width="{size}" height="{size}" preserveAspectRatio="xMidYMid slice" '
            'style="clip-path:circle(50% at 50% 50%);transform-box:fill-box"/>'
            f'<circle cx="{x}" cy="{y}" r="{size/2}" fill="none" stroke="#87b4bc" stroke-width="2"/>')


def _cloud(x, y, scale=1):
    return (f'<g transform="translate({x} {y}) scale({scale})">'
            '<path d="M-51 35a28 28 0 0 1-3-56a36 36 0 0 1 68-13a29 29 0 0 1 39 19a25 25 0 0 1-1 50Z" '
            'fill="#def4f9" stroke="#326185" stroke-width="4"/>'
            '<g stroke="#186e76" stroke-width="5" fill="#fff"><path d="M-12-12v27m0-9Q13 6 13-12" fill="none"/>'
            '<circle cx="-12" cy="-12" r="6"/><circle cx="-12" cy="15" r="6"/><circle cx="13" cy="-12" r="6" fill="#ffba52"/></g></g>')


def _computer(x, y):
    return (f'<g transform="translate({x} {y})" stroke="#183857" stroke-width="4" stroke-linejoin="round">'
            '<rect x="-84" y="-64" width="168" height="113" rx="11" fill="#c8dceb"/>'
            '<rect x="-75" y="-55" width="150" height="93" rx="4" fill="url(#screen)"/>'
            '<path d="M-84 49H84l19 17H-103Z" fill="url(#metal)"/>'
            '<path d="M-18-28L0-9l-18 18M8 10H26" stroke="#8af6de" fill="none" stroke-width="7" stroke-linecap="round"/></g>')


def _tokens(x, y, n):
    if n == 0:
        return _text(x, y+9, 'ยังไม่มีรุ่น', 24, 'sub')
    return ''.join(f'<circle cx="{cx}" cy="{y}" r="30" fill="#153b61"/>' + _text(cx, y+8, f'v{j+1}', 23, 'white')
                   for j in range(n) for cx in [x+(j-(n-1)/2)*67])


def sync(local, github, arrow='', *, label='', project=''):
    """Two endpoints. arrow = left / right / link / empty."""
    left, right = _tokens(151, 387, local), _tokens(550, 387, github)
    if arrow == 'right':
        right = f'<g class="transfer" style="--from:-399px">{right}</g>'
    elif arrow == 'left' and local:
        left = f'<g class="transfer" style="--from:399px">{left}</g>'
    svg = (_computer(151, 182) + _cloud(550, 193, 1.25)
           + _text(151, 303, 'เครื่องเรา', 30) + _text(550, 303, 'GitHub', 30)
           + _text(151, 336, 'devtools', 23, 'mono sub')
           + left + right)
    if arrow in ('left', 'right'):
        svg += _arrow(433, 266, 185) if arrow == 'left' else _arrow(266, 433, 185)
    elif arrow == 'link':
        svg += '<path d="M259 185H435" stroke="#087975" stroke-dasharray="10 9" stroke-width="6"/>'
    elif arrow:
        raise ValueError(arrow)
    svg += _text(350, 134, label, 25, 'mono orange') + _text(350, 467, project, 25, 'mono green')
    return _svg('เครื่องเราและ GitHub', svg)


def team(min_v, github_v, ploy_v, *, scores=('', '', ''), arrow='', label=''):
    """Keep all three columns fixed even before a working copy exists."""
    if len(scores) != 3:
        raise ValueError('ใส่คะแนนตามลำดับ มิน GitHub พลอย')
    centers = {'min':113, 'github':350, 'ploy':587}
    svg = (_face('min', 113, 65, 88) + _cloud(350, 73, .88) + _face('ploy', 587, 65, 88)
           + '<path d="M231 118v357M469 118v357" stroke="#dce7ea" stroke-width="2"/>')
    for x, name, n, score in zip(centers.values(), ('มิน', 'GitHub', 'พลอย'), (min_v, github_v, ploy_v), scores):
        if n not in range(5):
            raise ValueError(n)
        svg += _text(x, 152, name, 30)
        for i in range(1, n+1):
            y = 202+(i-1)*55
            if i > 1:
                svg += f'<path d="M{x} {y-35}v19" stroke="#8caeb9" stroke-width="4"/>'
            color = '#12305e' if i == n else '#e5eef3'
            svg += f'<rect x="{x-44}" y="{y-23}" width="88" height="45" rx="22" fill="{color}"/>'
            svg += _text(x, y+9, f'v{i}', 26, 'white' if i == n else 'ghost')
        if not n:
            svg += _text(x, 214, 'ยังไม่โคลน', 23, 'sub')
        if score:
            svg += _text(x, 457, score, 34, 'mono green')
    if arrow:
        src, dst = arrow.split('>')
        x, x2 = centers[src], centers[dst]
        if abs(x-x2) > 240 or x == x2:
            raise ValueError('ลูกศรต้องเชื่อมกับ GitHub')
        sign = 1 if x < x2 else -1
        start = x + sign*(83 if src == 'github' else 56)
        end = x2 - sign*(83 if dst == 'github' else 56)
        svg += _arrow(start, end, 74)
        svg += _text((start+end)/2, 46, label, 23, 'orange')
    return _svg('มิน GitHub พลอย', svg)


def history(n, main, origin=None, head=None, *, hub=None, focus=None, caption='', score='', person='min'):
    """Local history in a single window. A branch and its remote can coincide."""
    if n not in range(1, 5) or any(i is not None and i not in range(1, n+1) for i in (main, origin, head)):
        raise ValueError('ตรวจรุ่นและตำแหน่งป้าย')
    if focus not in (None,'labels','gap') and focus not in range(1, n+1):
        raise ValueError(focus)
    xs = {1:[350], 2:[188, 494], 3:[110, 338, 566], 4:[81, 246, 411, 576]}[n]
    svg = _face(person, 52, 44, 60) + _text(99, 54, 'เครื่องของ' + ('มิน' if person=='min' else 'พลอย'), 27, '', 'start')
    if hub:
        svg += _cloud(475, 48, .48) + _text(668, 54, f'GitHub  v{hub}', 27, 'green', 'end')
    else:
        svg += _text(666, 54, 'หน้าต่างที่ 1' if person=='min' else 'หน้าต่างที่ 2', 24, 'sub', 'end')
    svg += f'<path d="M{xs[0]} 263H{xs[-1]}" stroke="#adc2cc" stroke-width="8"/>'
    for i, x in enumerate(xs, 1):
        foreground = i == (head or main)
        fill = '#12305e' if foreground else '#dbf3ee' if i == origin else '#f0f4f8'
        edge = '#12305e' if foreground else '#087975' if i == origin else '#a2b4c7'
        if i == focus:
            svg += f'<circle cx="{x}" cy="263" r="56" fill="#fff2d9" stroke="#d87120" stroke-dasharray="7 6" stroke-width="4"/>'
        svg += f'<circle cx="{x}" cy="263" r="44" stroke="{edge}" stroke-width="4" fill="{fill}"/>'
        svg += _text(x, 275, f'v{i}', 36, 'white' if foreground else 'green' if i == origin else 'ghost')
    for idx, key, color, width, top in [(main, 'main', '#b9560d', 116, 147),
                                        (origin, 'origin/main', '#087975', 196, 91 if origin == main or n==4 else 147),
                                        (head, 'HEAD', '#604394', 120, 333)]:
        if idx is None:
            continue
        x = xs[idx-1]
        center = min(690-width/2, max(10+width/2, x))
        if focus == 'labels':
            svg += f'<rect x="{center-width/2-5}" y="{top-4}" rx="12" width="{width+10}" height="54" fill="#ffca76"/>'
        svg += f'<rect x="{center-width/2}" y="{top}" rx="9" width="{width}" height="46" fill="{color}"/>'
        svg += _text(center, top+32, key, 25, 'white mono')
        if key == 'origin/main' and origin == main:
            continue
        start, end, dy = (top, 317, 9) if key == 'HEAD' else (top+46, 208, -9)
        svg += f'<path d="M{x} {start}V{end}m-7 {dy}L{x} {end}l7 {dy}" stroke="{color}" fill="none" stroke-width="4" stroke-linejoin="round"/>'
    if focus == 'gap':
        if not origin or main == origin:
            raise ValueError('ต้องระบุตำแหน่ง main และ origin/main ที่ต่างกัน')
        x, end = xs[main-1], xs[origin-1]
        svg += f'<path d="M{x} 340v23H{end}v-23" fill="none" stroke="#6b869b" stroke-width="5" stroke-linecap="round"/>'
    if score:
        svg += _text(350, 457, score, 38, 'green mono')
    if caption:
        center = (x+end)/2 if focus == 'gap' else 350
        svg += _text(center, 411 if score else 448, caption, 27, 'orange')
    return _svg('เส้นรุ่นในเครื่อง', svg)


def branch(before='master', after='main'):
    return _svg('เปลี่ยนชื่อสาขา', _text(350, 91, 'ชื่อสาขา', 34)
                + _text(172, 208, before, 34, 'mono ghost') + _arrow(274, 423, 196)
                + _text(527, 208, after, 36, 'mono orange')
                + '<path d="M172 242Q172 323 350 323Q527 323 527 242" stroke="#9bb6c3" fill="none" stroke-width="5"/>'
                + _tokens(350, 323, 1) + _text(350, 431, 'ยังเป็นรุ่นเดิม', 29, 'green'))


# Whole-slide layouts
def cover(kicker, title, subtitle, who, where, image='cover3d'):
    body = (pic(image, title) + f'<div class="hero"><div class="kicker">{esc(kicker)}</div>'
            f'<h1>{rich(title)}</h1><p>{rich(subtitle)}</p><div class="by"><b>{esc(who)}</b>'
            f'<div>{rich(where)}</div></div></div>')
    _add(1, title.replace('\n', ' '), '', 1, 'cover', body)


def opener(page, subtitle, title=None, *, prepare=''):
    lab = _group(page)
    title = title or LABS[lab]
    steps = sum(l == lab for l, n in GUIDES)
    prep = f'<div class="prereq"><b>เตรียม:</b> {rich(prepare)}</div>' if prepare else ''
    body = (pic(f'wow{lab}', title) + f'<div class="hero"><div class="kicker">LAB {lab}<i></i>{steps} ขั้น</div>'
            f'<h1>{esc(title)}</h1><p>{rich(subtitle)}</p>{prep}</div>')
    _add(page, f'LAB {lab} {title}', '', 1, 'opener', body)


def concept(page, title, image, say, *, steps='', points=(), lead='', alt=''):
    art = image if image.startswith('<') else pic(image, alt or title)
    if points:
        side = f'<div class="lead">{rich(lead)}</div>' if lead else ''
        for item in points:
            if isinstance(item, tuple):
                heading, text = item
                side += f'<div class="fact"><b>{rich(heading)}</b><p>{rich(text)}</p></div>'
            else:
                side += f'<div class="point"><span>{rich(item)}</span></div>'
        body = f'<div class="concept split"><div class="artwork">{art}</div><div class="points">{side}</div></div>'
    else:
        body = f'<div class="concept"><div class="artwork">{art}</div></div>'
    _add(page, title, steps, 1, 'concept', body + _say(say))


def studio():
    labels = ''.join(f'<div><b>{en}</b><span>{th}</span></div>' for en, th in AREAS)
    return (f'<div class="studio">{pic("studio-t","โต๊ะทำงาน เวที และอัลบั้ม")}'
            f'<div class="captions">{labels}</div></div>')


def _badge(n, left, top):
    return f'<b class="pin" style="left:{left}%;top:{top}%">{n}</b>'


def _github(name, label):
    # Keep each mark attached to the reference image, even when the deck is scaled.
    if name == ('pat-1c', 'pat-2'):
        return (f'<div class="pat-route"><div>{pic(name[0],"Settings")}{_badge(1, 89,55)}</div>'
                f'<div>{pic(name[1],"Developer settings และ Personal access tokens")}'
                f'{_badge(2,91,10)}{_badge(3,75,64)}</div></div>')
    pins = {
        's2-pat':[(1,74,16),(2,39,48),(3,79,90)],
        'r3-set':[(2,76.8,25),(3,82.8,75.6)],
        's3-url':[(1,30.5,86),(2,93,86)],
        'r4-quick':[(1,32,86)], 'r4-v1':[(1,78,26)]
    }
    dots = ''.join(_badge(*args) for args in pins.get(name, []))
    extra = ''
    if name == 'r3-set':
        extra = '<div class="repo-name"><b class="pin">1</b> Repository name <code>iris-remote-lab</code></div>'
    return f'{extra}<div class="annotated {name}">{pic(name, label)}{dots}</div>'


def screens(page, title, steps, frames):
    """Each frame is (label, asset, numbered instructions, takeaway)."""
    content = _tabs(f[0] for f in frames)
    for i, (name, image, items, _) in enumerate(frames, 1):
        if not 1 <= len(items) <= 3:
            raise ValueError('ภาพจอใช้ 1–3 ข้อ')
        side = ''.join(f'<li><b class="pin">{n}</b><span>{rich(text)}</span></li>' for n, text in enumerate(items, 1))
        content += _show(i, f'<div class="shot">{_github(image, name)}</div><ol>{side}</ol>', 'screen')
    _add(page, title, steps, len(frames), 'screens', content + _say(*(f[3] for f in frames)))


def web(page, title, steps, frames):
    """Show a full browser capture beside each (instruction, checkpoint) pair."""
    tag = _steps(steps)[0]
    heading = (f'<div class="web-heading"><div class="lab">{icon("book")}LAB {_group(page)}'
               f'<i></i>ขั้นที่ {tag}</div><h1>{esc(title)}</h1></div>')
    content = []
    for i, (action, check) in enumerate(frames, 1):
        name = f'p{page}-{i}'
        text = esc(action.replace('**', '').replace('`', ''))
        content.append(_show(i, (
            f'<img class="web-movie" data-gif="@web:{name}.gif@" alt="{text}">'
            f'<div class="web-action"><p>{rich(action)}</p></div>'
            f'<img class="web-lens" data-zoom role="button" src="@web:{name}-lens.png@" '
            f'alt="ขยายภาพจุดที่คลิก จังหวะ {i}" title="คลิกเพื่อขยายภาพ">'
            f'<div class="web-check">{icon("tick")}<p>{rich(check)}</p></div>'
        ), 'web-frame'))
    body = heading + _tabs('' for _ in content) + '<div aria-live="polite">' + ''.join(content) + '</div>'
    _add(page, title, steps, len(content), 'web', body)


def command_list(page, title, columns, say):
    def render():
        cards = ''
        for lab, (name, items) in enumerate(columns, 1):
            rows = ''
            for dest, term, desc in items:
                if dest in SLIDES:
                    if _group(dest) != lab:
                        raise ValueError(f'{term} ไม่ใช่ LAB {lab}')
                    attrs = _link(dest, term=term)
                    marker = f'<span>หน้า {dest}</span>'
                else:
                    attrs = 'disabled'
                    marker = ''
                rows += f'<button {attrs}><b>{esc(term)}</b>{marker}<em>{esc(desc)}</em></button>'
            cards += f'<div class="column"><h2><span>LAB {lab}</span>{esc(name)}</h2>{rows}</div>'
        return f'<div class="catalog">{cards}</div>' + _say(say)
    _add(page, title, '', 1, 'index', render)


def _page_range(numbers):
    parts = []
    for page in numbers:
        if not parts or parts[-1][-1]+1 != page:
            parts.append([page])
        else:
            parts[-1].append(page)
    return ', '.join(str(a[0]) if len(a)==1 else f'{a[0]}–{a[-1]}' for a in parts)


def ready(page, goal, prepare, labels, say, *, image=None, split=None, starts=()):
    lab = _group(page)
    count = sum(l == lab for l, n in GUIDES)
    if len(labels) != count:
        raise ValueError(f'LAB {lab} ต้องมี {count} ขั้น')
    split = split or (count+1)//2
    if max(split, count-split) > 7:
        raise ValueError('แต่ละแถวได้ไม่เกิน 7 ขั้น')

    def render():
        intro = (f'<div class="ready-top"><div><div><b>เป้าหมาย</b>{rich(goal)}</div>'
                 f'<div><b>เตรียม</b>{rich(prepare)}</div></div>{pic(image or f"wow{lab}", LABS[lab])}</div>')
        rows, group = '', 0
        for begin, end in [(1, split), (split+1, count)]:
            items = ''
            for n in range(begin, end+1):
                if n in starts:
                    group += 1
                pages = LAB_PAGES[lab, n]
                if not pages:
                    raise ValueError(f'ไม่มีหน้าสำหรับ LAB {lab} ขั้น {n}')
                items += (f'<button {_link(pages[0], step=n)} data-lm="{n}" class="map-step c{group%4}">'
                          f'<b>{n}</b><strong>{rich(labels[n-1])}</strong><span>หน้า {_page_range(pages)}</span></button>')
            rows += f'<div class="track">{items}</div>'
        return intro + f'<div class="map">{rows}</div>' + _say(say)

    _add(page, f'พร้อมทำ LAB {lab} · {LABS[lab]}', '', 1, 'ready', render)


def pull_equation():
    return ('''<div class="equation"><div class="formula"><code>git pull</code><span>=</span>
            <code>git fetch</code><span>+</span><code>git merge</code></div>
            <div class="choice"><b>อยากดูก่อน</b><span>ใช้ <code>git fetch</code> แล้วค่อย <code>git merge</code></span></div>
            <div class="choice"><b>มั่นใจแล้ว</b><span>ใช้ <code>git pull</code></span></div></div>''')


def overview(mode):
    """Outgoing, incoming, or direct route through the same four boxes."""
    centers = (148, 540, 932, 1324)
    shapes = (*_area_icons(('train.py',), 3), _cloud(0, 7, 1.08))
    labels = (*AREAS, ('GitHub', 'ที่กลางของทีม'))
    svg = ''
    for x, art, (en, th) in zip(centers, shapes, labels):
        svg += (f'<rect x="{x-144}" y="130" width="288" height="266" rx="19" stroke="#c7d8de" stroke-width="3" fill="#fff"/>'
                f'<g transform="translate({x} 222)">{art}</g>'
                + _text(x, 337, en, 28) + _text(x, 374, th, 25, 'sub'))
    routes = {
        'send':[(0, 1, 'git add'), (1, 2, 'git commit'), (2, 3, 'git push')],
        'receive':[(3, 2, 'git fetch'), (2, 0, 'git merge')],
        'pull':[(3, 0, 'git pull')]
    }
    for a, b, label in routes[mode]:
        x, end = centers[a], centers[b]
        if mode == 'send':
            x, end = x+38, end-38
        low = label == 'git merge'
        y = 473 if low else 48
        anchor = 396 if low else 130
        ink = '#bf5509' if a < b else '#087975'
        stop = anchor + (14 if low else -14)
        svg += f'<path d="M{x} {anchor}V{y}H{end}V{stop}" fill="none" stroke="{ink}" stroke-width="5" stroke-linejoin="round"/>'
        tip, tail = (400, 415) if low else (126, 111)
        svg += f'<path d="M{end-11} {tail}h22L{end} {tip}Z" fill="{ink}"/>'
        svg += f'<rect x="{(x+end)/2-113}" y="{y-31}" width="226" height="60" rx="12" fill="{ink}"/>'
        svg += _text((x+end)/2, y+10, label, 30, 'mono white')
    return _svg('สี่พื้นที่กับเส้นทางของคำสั่ง', svg, 1472)


def summary(page=53):
    beats = [('ขาส่ง','send','เลือก เก็บ แล้วส่ง'), ('ขารับ','receive','รับมาดูก่อน แล้วค่อยเอาเข้ามาใช้'),
             ('ทางลัด','pull','`git pull` ทำสองขั้นนั้นในคำสั่งเดียว')]
    body = _tabs(v[0] for v in beats)
    body += ''.join(_show(i, overview(v[1]), 'wide') for i, v in enumerate(beats, 1))
    _add(page, 'สรุปทั้งบท ขาส่ง ขารับ และทางลัด', '', 3, 'summary', body + _say(*(v[2] for v in beats)))
DEFS = r'''<svg width="0" height="0" style="position:absolute" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
<defs>
  <linearGradient id="folder" x1=".1" y1="0" x2=".5" y2="1"><stop stop-color="#ffe8a0"/><stop offset="1" stop-color="#ffba52"/></linearGradient>
  <g id="file-icon" stroke-linejoin="round" stroke="currentColor" stroke-width="2.6">
    <path d="M2 0h13l9 9v20a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V2a2 2 0 0 1 2-2Z"/>
    <path d="M15 0v9h9M6 16h12M6 23h8" fill="none" stroke-linecap="round"/>
  </g>
  <symbol id="i-branch" viewBox="0 0 24 24"><g stroke-width="2.5"><path d="M6 6v12m0-4c0-5 12 0 12-8"/><circle cx="6" cy="4" r="2.6" fill="white"/><circle cx="6" cy="20" r="2.6" fill="white"/><circle cx="18" cy="4" r="2.6" stroke="#df731a" fill="#ffbc65"/></g></symbol>
  <symbol id="i-book" viewBox="0 0 24 24"><path d="M12 6Q7 2 2 4v15q5-2 10 1 5-3 10-1V4q-5-2-10 2v14"/></symbol>
  <symbol id="i-copy" viewBox="0 0 24 24"><rect x="8" y="8" width="13" height="13" rx="2.8"/><path d="M15 5Q15 3 13 3H5Q3 3 3 5v8q0 2 2 2"/></symbol>
  <symbol id="i-term" viewBox="0 0 24 24"><rect x="1.7" y="3.8" width="20.6" height="16.4" rx="3"/><path d="m6.2 9 3.4 3-3.4 3m6.5 0h4.8"/></symbol>
  <symbol id="i-out" viewBox="0 0 24 24"><path d="M4 4v8q0 3 3 3h13m-5-5 5 5-5 5"/></symbol>
  <symbol id="i-list" viewBox="0 0 24 24"><path d="M3 5h1m-1 7h1m-1 7h1M9 5h12M9 12h12M9 19h12"/></symbol>
  <symbol id="i-note" viewBox="0 0 24 24"><path d="M3 5q0-2 2-2h14q2 0 2 2v10l-6 6H5q-2 0-2-2ZM15 21v-6h6M7.5 8H16m-8.5 4H12"/></symbol>
  <symbol id="i-left" viewBox="0 0 24 24"><path d="M20 12H4m7-7-7 7 7 7"/></symbol>
  <symbol id="i-right" viewBox="0 0 24 24"><path d="M4 12h16m-7-7 7 7-7 7"/></symbol>
  <symbol id="i-max" viewBox="0 0 24 24"><path d="M9 4H4v5m11-5h5v5M4 15v5h5m11-5v5h-5"/></symbol>
  <symbol id="i-close" viewBox="0 0 24 24"><path d="m5 5 14 14M5 19 19 5"/></symbol>
  <symbol id="i-tick" viewBox="0 0 24 24"><path d="m4 13 5 5 11-12"/></symbol>
  <symbol id="i-replay" viewBox="0 0 24 24"><path d="M3 4v6h6M3.6 10a8.5 8.5 0 1 1 .9 6"/></symbol>
<g id="tray" stroke="currentColor" stroke-width="3.6" stroke-linejoin="round">
    <path d="M-79 17-54-36H54l25 53v38H-79Z" fill="var(--back)"/>
    <path d="M-79 18h158M-57-30v48M57-30v48" stroke-opacity=".6" fill="none"/>
  </g>
  <path id="tray-face" d="M-79 15h49l8 16h44l8-16h49v41q0 6-7 6H-72q-7 0-7-6Z" fill="var(--front)" stroke="currentColor" stroke-width="3.6" stroke-linejoin="round"/>
  <g id="album" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round">
    <path d="M-59-52q0-15 18-15h88v130h-88q-18 0-18-16Z" fill="var(--back)"/>
    <path d="M-43-65H44v22h-89q-12-1-12-11t14-11Z" fill="white"/>
    <path d="M-38-55h78" stroke-width="2.8" opacity=".5"/>
    <path d="M-59-54q1 12 18 12h93q5 0 5 7v96q0 7-6 7h-93q-17 0-17-16Z" fill="var(--front)"/>
    <path d="M-34-40V66" fill="none"/>
    <rect x="-19" y="-20" width="60" height="42" rx="4" fill="white" stroke-width="3"/>
  </g>
  <g id="carry" fill="none" stroke="#dd711b" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
    <path d="M-22 0h44M8-14 22 0 8 14"/>
  </g>
  <g id="pending" fill="#cdd7e0"><circle cx="-15" r="4"/><circle r="4"/><circle cx="15" r="4"/></g>

  <linearGradient id="screen" x2=".9" y2="1"><stop stop-color="#275785"/><stop offset="1" stop-color="#102b4e"/></linearGradient>
  <linearGradient id="shell" x2="1" y2="1"><stop stop-color="#4b9be8"/><stop offset="1" stop-color="#2763aa"/></linearGradient>
  <linearGradient id="metal" x2=".3" y2="1"><stop stop-color="#f7fbfe"/><stop offset="1" stop-color="#b7cde2"/></linearGradient>
  <linearGradient id="rack" x2="1" y2=".2"><stop stop-color="#299c9a"/><stop offset="1" stop-color="#117776"/></linearGradient>
  <g id="server" stroke="#15385b" stroke-width="3.5" stroke-linejoin="round">
    <path d="M0 16 21 0h146l-20 16" fill="#85e0ca"/>
    <path d="m147 16 20-16v47l-20 16" fill="#155b66"/>
    <rect y="16" width="147" height="47" rx="7" fill="url(#rack)"/>
    <path d="M6 20h134" stroke="#7ee0c9" stroke-width="2.8" stroke-linecap="round"/>
    <circle cx="20" cy="40" r="5" fill="#bbffd2" stroke="#0c494d" stroke-width="2"/>
    <circle cx="39" cy="40" r="5" fill="#ffe292" stroke="#0c494d" stroke-width="2"/>
    <path d="M87 40h42" stroke="#12435c" stroke-linecap="round" stroke-width="7"/>
    <path d="M87 42h42" stroke="#74d3bf" stroke-linecap="round" stroke-width="2"/>
  </g>
<g id="work">
  <ellipse cx="0" cy="67" rx="82" ry="9" fill="#e5e7ea"/>
  <g stroke="#364561" stroke-width="3.5" stroke-linejoin="round">
    <path d="M-75-48q0-10 10-10h43l16 16h61q9 0 9 9v92H-72Z" fill="#e5a442"/>
    <path d="M-60 27v-59h104v65" fill="#e0e7f4" transform="rotate(-6)"/>
    <path d="M-50 32v-79h77l24 23v72" fill="white" transform="rotate(4)"/>
    <path d="M27-47v23h24" fill="#d0d8e9" transform="rotate(4)"/>
    <path d="M-72 55q-2 7 7 7H52q10 0 12-9l16-64q2-8-6-8H-47q-8 0-10 8Z" fill="url(#folder)"/>
    <path d="M-51-5q1-8 9-8H71" stroke-linecap="round" stroke="#ffedaf" fill="none"/>
  </g>
</g>
<g id="tray-file"><g transform="translate(-36 -72) scale(3)" stroke-width=".5">
      <path d="M1 0h15l8 8v28H0V1Z" stroke="var(--edge,#60458f)" stroke-width="1.2" fill="var(--sheet,#f2ecff)" stroke-linejoin="round"/>
      <path d="M16 0v8h8" stroke="var(--edge,#60458f)" fill="var(--fold,#c9b4ef)" stroke-width="1.1"/>
      <path d="M5 13h14M5 18h14M5 23h8" fill="none" stroke="var(--edge,#8065b3)" stroke-width="1.3" stroke-linecap="round"/>
    </g>
    </g></defs>
</svg>

'''

SETUP = r'''<svg class="picture setup" viewBox="0 0 620 502" role="img" aria-label="จาก PowerShell เข้า devtools เลือกโฟลเดอร์งาน แล้วตั้งชื่อผู้เขียนและสาขาเริ่มต้น">

<g data-show="1">
  <circle cx="149" cy="245" r="124" fill="#edf4fa"/>
  <circle cx="472" cy="244" r="125" fill="#e6f6f1"/>
  <ellipse cx="146" cy="338" rx="125" ry="12" fill="#d6e1ed"/>
  <ellipse cx="475" cy="338" rx="105" ry="12" fill="#c8e5e0"/>
  <g stroke="#15385b" stroke-width="3.5" stroke-linejoin="round">
    <rect x="43" y="163" width="206" height="143" rx="13" fill="url(#metal)"/>
    <rect x="53" y="174" width="186" height="122" rx="5" fill="url(#screen)" stroke-width="2.5"/>
    <path d="M54 178v97l112-100H59q-5 0-5 3" fill="#c7e6fa" stroke="none" opacity=".09"/>
    <circle cx="146" cy="169" r="2" fill="#244463" stroke="none"/>
    <g transform="translate(111 205) skewX(-10)">
      <rect width="84" height="62" fill="url(#shell)" rx="8" stroke="#83c2fb" stroke-width="2.8"/>
      <path d="m24 15 19 15-19 16" stroke="#fff" fill="none" stroke-linecap="round" stroke-width="7"/>
      <path d="M48 46h17" stroke="#fff" stroke-linecap="round" stroke-width="5"/>
    </g>
    <path d="M44 306h204l21 19v4q0 9-11 9H34q-10 0-10-9v-4Z" fill="#9bb7d2"/>
    <path d="M44 306h204l21 19H24Z" fill="url(#metal)"/>
    <path d="M70 312h151m-158 6h166" stroke="#7896b4" stroke-linecap="round" stroke-dasharray="9 6" stroke-width="3"/>
    <path d="M123 325h47l-4 6h-39Z" fill="#6f8da9" stroke-width="2.5"/>
  </g>
  <use href="#server" x="389" y="269"/><use href="#server" x="389" y="215"/><use href="#server" x="389" y="161"/>
  <g stroke="#dd6d18" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none">
    <path d="M244 140Q313 79 387 141"/><path d="m364 141 23 0-4-23"/>
  </g>
  <text x="315" y="87" class="mono orange">SSH</text>
  <g transform="translate(290,156)" stroke="#ae5414" stroke-width="3.4">
    <path d="M8 22V14a14 14 0 0 1 28 0v8" fill="none" stroke-width="5"/>
    <rect x="1" y="19" width="42" height="34" rx="7" fill="#ffcc6c"/>
    <path d="M22 33v8" stroke-linecap="round" stroke-width="5"/>
  </g>
  <text x="146" y="400" style="font-size:31px">PowerShell</text>
  <text x="473" y="400" style="font-size:31px" class="green">devtools</text>
</g>
<g data-show="2">
  <ellipse cx="310" cy="357" rx="171" ry="15" fill="#e5ebee"/>
  <circle cx="306" cy="215" r="153" fill="#eff7f6"/>
  <g stroke="#273e57" stroke-width="4" stroke-linejoin="round">
    <path d="M158 169q0-12 13-12h80l30 24h156q13 0 13 14v149H163Z" fill="#e89b31"/>
    <path d="M184 305V149q0-9 10-9h169l45 44v119Z" fill="white"/>
    <path d="M363 140v44h45" fill="#e1eaf2"/>
    <path d="M163 344q-5 12 12 12h250q12 0 16-12l25-111q2-14-13-14H202q-11 0-14 14Z" fill="url(#folder)"/>
    <path d="M192 241q2-15 15-15h244" stroke="#fff0b6" fill="none" stroke-linecap="round" stroke-width="5"/>
  </g>
  <g transform="translate(311 153)">
    <ellipse cy="122" rx="36" ry="7" fill="#df9338" opacity=".65"/>
    <path d="M0 116C-22 87-66 44-66 0a66 66 0 1 1 132 0C66 44 22 87 0 116Z" fill="url(#rack)" stroke="#0c4a56" stroke-width="4"/>
    <path d="M-55 -6a55 55 0 0 1 52-48" fill="none" stroke="#8ee3d0" stroke-width="5" stroke-linecap="round"/>
    <circle r="26" fill="#fff" stroke="#075962" stroke-width="4"/>
  </g>
  <text x="310" y="430" class="mono" style="font-size:38px">/workspace</text>
</g>
<g data-show="3">
  <text x="310" y="64" style="font-size:30px">ชื่อและอีเมลจะติดไปกับทุกรุ่น</text>
  <image href="@img:author@" x="22" y="82" width="576" height="324"/>
  <text x="310" y="463" class="sub">โปรเจกต์ใหม่เริ่มที่สาขา <tspan font-weight="700" font-family="NotoMonoEmbed" fill="#ad500e">main</tspan></text>
</g>
</svg>'''

FOOTER = r'''<footer>
    <div class="counter">หน้า <b id="number">1</b> จาก <b id="total"></b><span id="beatCount"><i></i> จังหวะ <b id="position"></b> จาก <b id="beats"></b></span></div>
    <div class="controls">
      <button id="teacher" title="คำอธิบายผู้สอน (N)" aria-keyshortcuts="N" aria-expanded="false"><svg class="icon"><use href="#i-note"/></svg>คำอธิบาย <kbd>N</kbd></button>
      <button id="contents" title="สารบัญ (O)" aria-keyshortcuts="O"><svg class="icon"><use href="#i-list"/></svg>สารบัญ <kbd>O</kbd></button>
      <i></i>
      <button id="prev" title="ก่อนหน้า" aria-label="ก่อนหน้า" aria-keyshortcuts="ArrowLeft"><svg class="icon"><use href="#i-left"/></svg></button>
      <button id="replay" title="เล่นซ้ำ (R)" aria-keyshortcuts="R"><svg class="icon"><use href="#i-replay"/></svg>เล่นซ้ำ <kbd>R</kbd></button>
      <button id="next" title="ถัดไป" aria-label="ถัดไป" aria-keyshortcuts="ArrowRight"><svg class="icon"><use href="#i-right"/></svg></button>
      <button id="fullscreen" title="เต็มจอ (F)" aria-keyshortcuts="F" aria-label="เต็มจอ"><svg class="icon"><use href="#i-max"/></svg></button>
    </div>
  </footer>
</main>
<aside id="notes" hidden aria-label="คำอธิบายผู้สอน">
  <button id="closeNotes" title="ปิด (Esc)" aria-label="ปิด"><svg class="icon"><use href="#i-close"/></svg></button>
  <strong id="notePage"></strong><h2>ชวนคิด</h2><p id="question"></p><h2>แนวอธิบาย</h2><p id="answer"></p>
</aside>
<dialog id="menu" aria-labelledby="menuHeading">
  <button id="closeMenu" title="ปิด (Esc)" aria-label="ปิด"><svg class="icon"><use href="#i-close"/></svg></button>
  <h2 id="menuHeading">สารบัญ</h2>
'''

BASE_CSS = r''':root{
  --paper:#fbfaf6;--navy:#12305e;--ink:#162e4d;--muted:#51677e;
  --aqua:#087975;--rule:#d6deda;--sun:#ffb55c;
  --terminal:#102642;--mint:#85f2df;--lit:#ffdb77;
  --sans:"NotoSansThaiEmbed","NotoSansEmbed",sans-serif;
  --mono:"NotoMonoEmbed","NotoSansThaiEmbed",monospace;
}
*{box-sizing:border-box}
html,body{margin:0;width:100%;height:100%;background:#0c1c31;overflow:hidden}
body{color:var(--ink);font:26px/1.5 var(--sans);font-synthesis:none}
button{font:inherit;color:inherit;cursor:pointer;background:none;border:0;padding:0;display:inline-flex;align-items:center;justify-content:center;gap:10px;border-radius:9px}
button:disabled{cursor:default}
button:focus-visible{outline:4px solid #eb862c;outline-offset:3px}
[hidden]{display:none!important}
svg{display:block}
svg.icon{width:1.1em;height:1.1em;flex:none;fill:none;stroke:currentColor;stroke-linejoin:round;stroke-linecap:round;stroke-width:1.9}
code,pre{font-family:var(--mono)}
h1,h2,p,pre{margin:0}
#deck{width:1600px;height:900px;position:absolute;left:0;top:0;transform-origin:0 0;background:var(--paper)}
.slide{position:absolute;inset:0 64px auto;height:824px}
header{padding-top:24px}
.meta,.meta>div,footer,.controls,.counter,.tbar,.copy,.result-label{display:flex;align-items:center}
.meta,footer{justify-content:space-between}
.topic,.lab{gap:15px;line-height:36px;font-weight:700}
.topic{color:var(--aqua)}.topic .icon{width:32px;height:32px}
.topic span{font-weight:400}
.lab{color:#925019}.lab .icon{width:30px;height:30px}
i{display:block;width:2px;height:24px;margin:0 4px;background:currentColor;opacity:.28}
h1{margin-top:3px;font-size:50px;line-height:76px;color:var(--navy);white-space:nowrap}
.steps{position:absolute;top:148px;height:62px;display:grid;grid-template-columns:repeat(var(--beats),1fr);width:100%;background:#e8edf1;border-radius:12px}
.step{position:relative;gap:16px;font-weight:700;font-size:28px;color:#485f78;border-radius:12px}
.step:not(.current):hover{background:#d7e3e9}
.step+.step:not(.current):not(.current+.step):after{content:"";position:absolute;inset:14px auto 14px -1px;border-left:2px solid #b6c8cd}
.num{display:grid;place-content:center;flex:none;border-radius:50%;width:38px;height:38px;background:#fff;font:700 26px/38px var(--sans);color:inherit}
.step.done{color:#06685f;background:#dff1ec}
.step.done .num{background:#087975;color:white}
.step.current{background:var(--navy);color:white}
.step.current .num,.row.active .num{background:var(--sun);color:var(--terminal)}
.spread{position:absolute;top:230px;height:502px;width:100%;display:grid;grid-template-columns:var(--left,748px) 1fr;gap:24px}
[data-page="7"] .spread{grid-template-columns:828px 620px}
.terminal,.diagram{position:relative;border-radius:16px;min-width:0}
.terminal{background:var(--terminal);color:#f1f6fc}
.diagram{background:white;box-shadow:inset 0 0 0 2px var(--rule)}
.tbar{padding:0 26px;height:68px;gap:15px;background:#1b3758;border-radius:16px 16px 0 0;color:white;font-size:26px}
.tbar .icon{color:#9ec2db;width:32px;height:32px}
.tbar code{font-size:24px}
.copy{margin-left:auto;font-weight:400;color:#e8eff9;padding:1px 12px;height:46px;border:1.5px solid #61809f;white-space:nowrap}
.copy .icon{height:26px;width:26px;color:inherit}
.copy:hover,.copy.ok{background:#315677;color:white}

.row{display:flex;gap:18px;align-items:center;padding:0 18px 0 25px;height:62px;position:relative;color:#c0cfe1}
.row .num{font-size:26px;line-height:36px;height:36px;width:36px;background:#294563;color:#c6d5e6;user-select:none}
.lines{font-size:28px;line-height:1.5}
.lines code{display:block;white-space:pre;font-weight:400}
.row.active{background:#1c435a;color:var(--mint)}
.row.active:before{content:"";position:absolute;left:0;top:0;bottom:0;width:6px;background:var(--sun)}
.row.active .lines code{font-weight:700}
.row.past .num{background:#14625f;color:white}
.row.past{color:#d2dfea}
[data-page="7"] .row{height:80px}
[data-page="7"] .lines{font-size:22px;line-height:44px}
[data-page="7"] .row[data-row="3"] code{white-space:pre}
[data-page="7"] .row:not([data-row="3"]) .lines{font-size:28px}
[data-page="7"] .tbar.lower{height:62px;border-radius:0}
[data-page="7"] .row[data-row="3"]{height:212px;align-items:flex-start;padding-top:34px;border-radius:0 0 16px 16px}
[data-page="7"] .row[data-row="3"] .num{margin-top:4px}
.replace{color:var(--lit)}
.step.done{border-radius:0}.step.done:first-child{border-radius:12px 0 0 12px}
.results{margin:2px 26px 0;border-top:2px solid #405873}
.result-label{font-weight:700;gap:10px;color:#adc8e1;font-size:26px;height:57px}
.result-label code{font-size:24px;color:#d1e3f4}
.term{font-size:24px;line-height:37px;color:#f1f6fc;white-space:pre-wrap;tab-size:3;overflow-wrap:normal}
.lit{color:var(--lit)}.mint{color:var(--mint)}
.term.big{font-size:48px;line-height:1.5;margin-top:12px}
.picture{width:100%;height:100%}

.picture text{font:700 28px var(--sans);fill:var(--navy);text-anchor:middle}
.picture .mono{font-family:var(--mono)}
.picture .sub{font-size:26px;font-weight:400;fill:var(--muted)}
.picture .ghost{fill:#627688}
.picture .white{fill:white}
.picture .green{fill:var(--aqua)}
.picture .orange{fill:#ac500e}
@keyframes transfer{from{transform:translateX(var(--from))}}
@media(prefers-reduced-motion:no-preference){.on .transfer{animation:transfer .8s ease-in-out}}
.takeaway{position:absolute;top:752px;left:0;width:100%;height:72px;background:#e8f4f1;border-left:8px solid var(--aqua);border-radius:8px;display:flex;align-items:center;padding:0 28px;white-space:nowrap;font-size:32px}
.takeaway code,.takeaway b{font-weight:700;color:#065e5d}
.takeaway code{font-size:30px}
footer{position:absolute;bottom:10px;height:54px;left:64px;right:64px;color:var(--muted)}
.counter{gap:10px;font-variant-numeric:tabular-nums}
.counter b{color:var(--navy)}
.controls{gap:12px}.controls button{height:46px;min-width:50px;padding:0 10px}
.controls button:not(:disabled):hover{color:var(--navy);background:#e4ecef}
.controls button:disabled{opacity:.38}
#prev,#next{border:1.5px solid #b8c6d1;background:white;color:var(--navy);width:60px}
#next:not(:disabled){background:var(--navy);color:white;border-color:var(--navy)}
#next:not(:disabled):hover{background:#214c7f}
#notes,dialog{color:var(--ink);background:#fff;font-size:clamp(18px,1.65vw,26px);padding:32px}
#notes{position:absolute;top:0;right:0;height:100%;width:min(420px,36vw);overflow:auto;overflow-wrap:anywhere}
#notes strong{font-size:.92em;color:var(--muted)}
#notes h2,dialog h2{font-size:1.25em;line-height:1.4;color:var(--aqua);margin:24px 0 12px}
#notes code{font-size:.9em;color:#076465}
#closeNotes,#closeMenu{float:right;width:1.6em;height:1.6em;background:#e8eff4}
dialog{width:min(800px,95vw);border:0;border-radius:16px}
dialog::backdrop{background:#0c1c3199}
dialog h2{margin-top:0}
dialog [data-go]{justify-content:flex-start;width:100%;padding:14px 10px;text-align:left;gap:22px}
dialog [data-go] b{font-family:var(--mono);color:var(--aqua)}
dialog [data-go]:hover,dialog [data-go][aria-current]{background:#eff6f5}

'''

CSS = BASE_CSS + r'''
/* Layouts common to the four labs */
#beatCount{display:flex;align-items:center;gap:10px}
kbd{font:700 20px/30px var(--mono);text-align:center;width:31px;height:32px;border:1.5px solid #b7c5d0;border-radius:6px}
[data-zoom]{cursor:zoom-in}
.photo{display:block;width:100%;height:100%;object-fit:contain}
#lightbox{padding:0;background:transparent;width:100vw;height:100vh;max-width:100%;max-height:100%;cursor:zoom-out}
#lightbox::backdrop{background:#071426ee}
#lightbox>*{display:block;margin:auto;width:100%;height:100%;object-fit:contain;cursor:zoom-out}
#lightbox>.picture{background:white}
#lightbox>.magnified{position:absolute;left:50%;top:50%;display:flex;background:white;border-radius:16px;transform-origin:50% 50%}
#menu h3{color:#925019;font-size:1em;margin:20px 0 6px}
#menu button[data-go]{padding-block:8px}
.takeaway span{min-width:0}
.takeaway code{font-size:max(27px,.94em)}
#deck:has(.on:is([data-kind=cover],[data-kind=opener])){background:#07172c}
.slide:is([data-kind=cover],[data-kind=opener]){inset:0;height:900px;color:white}
.slide>.photo{object-fit:cover}
.hero{position:absolute;left:86px;top:93px;pointer-events:none;text-shadow:0 2px 15px #06152988}
.hero h1{font-size:88px;line-height:1.26;color:white;margin:38px 0 6px;padding-bottom:12px;letter-spacing:-1px}
.kicker{display:flex;align-items:center;gap:20px;font-weight:700;font-size:29px;color:#83efde}
.kicker:before{content:"";width:55px;height:6px;background:var(--sun);border-radius:5px}
.hero p{font-size:39px;line-height:1.46;color:#edf4ff}
.by{margin-top:58px;font-size:26px;line-height:1.6}
.by b{font-size:34px;color:#ffcf8c}
[data-kind=opener] .hero{top:256px}
[data-kind=opener] .kicker{font-size:40px}
[data-kind=opener] .hero h1{font-size:66px}
[data-kind=opener] .hero p{font-size:34px;max-width:630px;text-wrap:balance}
[data-page="18"] .hero p{max-width:520px;text-wrap:wrap}
.prereq{margin-top:30px;font-size:26px;line-height:1.5;max-width:740px;text-wrap:balance;color:#edf4ff}
.prereq b{color:#83efde}
[data-page="39"] .prereq{font-size:22px}
#deck:has(.on:is([data-kind=cover],[data-kind=opener])) footer{color:#d7e5f5}
#deck:has(.on:is([data-kind=cover],[data-kind=opener])) .counter b{color:white}
#deck:has(.on:is([data-kind=cover],[data-kind=opener])) #prev{background:#1b3452;color:white}
#deck:has(.on:is([data-kind=cover],[data-kind=opener])) #next{background:#8ceada;color:#0b2543;border-color:#8ceada}
.concept{position:absolute;inset:157px 0 auto;height:575px;display:grid;grid-template-rows:100%;grid-template-columns:1fr}
.concept.split{grid-template-columns:880px 1fr;gap:42px}
.artwork,.diagram,.shot{background:white;border-radius:16px;box-shadow:0 0 0 2px var(--rule)}
.artwork{display:flex;align-items:center;justify-content:center}
.artwork>.photo{max-height:100%;border-radius:16px}
.points{font-size:34px;align-self:center;color:var(--navy)}
.lead{font-weight:700;font-size:39px;margin-bottom:30px}
.point{display:flex;gap:20px;align-items:baseline;margin:22px 0}
.point:before{content:"";width:15px;height:15px;flex:none;border-radius:50%;background:var(--aqua)}
.points code,.screen code,.ready-top code{color:#006766;font-size:.94em;font-weight:700}
.points b,.screen b:not(.pin){color:var(--aqua)}
.fact>b{font-size:44px}
.fact+.fact{padding-top:32px;margin-top:32px;border-top:2px solid #d2deda}
.fact p{margin-top:4px;font-size:32px}
.studio{width:1240px;height:100%}
.studio img{height:478px}
.captions{display:grid;grid-template-columns:36% 40% 24%;text-align:center}
.captions>div:nth-child(2){transform:translateX(20px)}
.captions>div:last-child{transform:translateX(-54px)}
.captions b{font-size:31px;display:block;color:var(--navy)}
.captions span{font-size:24px;color:var(--muted)}
/* Command finder and guide maps */
.catalog{position:absolute;inset:154px 0 auto;display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.column{--accent:var(--navy);min-width:0}
.column:nth-child(2),.c1{--accent:#087975}
.column:nth-child(3),.c2{--accent:#984711}
.column:nth-child(4),.c3{--accent:#634489}
.column h2{display:flex;align-items:center;gap:16px;font-size:26px;color:white;background:var(--accent);padding:11px 13px;border-radius:12px 12px 0 0}
.column h2 span{font:700 23px var(--sans);border-right:2px solid #ffffff77;padding-right:14px}
.column button{display:grid;grid-template-columns:1fr auto;gap:1px 5px;justify-items:start;text-align:left;width:100%;height:85px;padding:6px 13px;background:white;border-bottom:2px solid var(--rule);border-radius:0}
.column button:last-child{border-radius:0 0 12px 12px}
.column button b{font:700 24px/34px var(--mono);color:var(--accent);white-space:nowrap;grid-column:1/-1}
.column button em{font:24px/34px var(--sans);grid-column:1;grid-row:2;color:var(--ink)}
.column button span{grid-column:2;grid-row:2;color:var(--aqua);font-size:21px}
.column button:not(:disabled):hover,.map-step:hover{background:#e0f2ed}
.ready-top{position:absolute;inset:148px 0 auto;display:flex;justify-content:space-between;height:160px;align-items:center;font-size:30px}
.ready-top b{display:inline-block;color:var(--aqua);width:178px}
.ready-top>div>div+div{margin-top:15px}
.ready-top img{width:auto;border-radius:14px}
.map{position:absolute;inset:340px 0 auto;display:flex;flex-direction:column;gap:35px}
.track{display:flex;--accent:var(--navy)}
.map-step{position:relative;display:flex;flex-direction:column;gap:3px;flex:1;height:166px;justify-content:flex-start;font-size:26px;padding-top:6px}
.map-step:before{content:"";position:absolute;top:34px;left:0;width:100%;border-top:6px solid var(--accent);opacity:.5}
.map-step:first-child:before{left:50%;width:50%}
.map-step:last-child:before{width:50%}
.map-step b{position:relative;display:grid;place-items:center;background:var(--accent);color:white;font:700 30px/60px var(--sans);width:60px;border-radius:50%;outline:5px solid var(--paper);margin-bottom:6px}
.map-step strong{color:var(--accent)}
.map-step span{color:var(--muted)}
/* Terminal. Fit the longest result once so rows stay put during the demo. */
.console,.terminal,.diagram,.art,.round{width:100%;height:502px;min-width:0;min-height:0}
.window{display:flow-root}
.tbar.lower{border-radius:0}
.terminal{--cmd:28px;--out:24px;--lead:1.5;--bar:68px;--ypad:10px;--rlabel:57px}
.slide:not([data-page="7"]) .tbar{height:var(--bar);font-size:min(26px,var(--cmd));padding:0 22px}
.copy{font-size:min(24px,var(--cmd));height:min(46px,calc(var(--bar) - 8px))}
.slide:not([data-page="7"]) .row{height:auto;padding-block:var(--ypad);padding-left:22px;padding-right:14px;gap:14px}
.slide:not([data-page="7"]) .lines{font-size:var(--cmd);line-height:var(--lead)}
.lines{min-width:0;flex:1}
.lines code,.term{white-space:pre-wrap;overflow-wrap:anywhere;font-variant-ligatures:none}
/* Page 23 already indents its unbroken URLs by one character. */
.slide:not([data-page="26"]) .lines code{padding-left:2ch;text-indent:-2ch}
.slide:not([data-page="7"]) .row .num{font-size:min(26px,var(--cmd));height:min(36px,1.36em);width:min(36px,1.36em)}
.row:has(.lines code+code){align-items:flex-start}
.row:has(.lines code+code) .num{margin-top:2px}
[data-page="7"] .row[data-row="3"]:before{border-radius:0 0 0 16px}
.danger{color:#ff9c96}
.dim{color:#a0b6cc}
.tbar+.row{margin-top:var(--gap,0)}
.results{margin-top:var(--gap,4px);margin-inline:22px}
.result-label{height:var(--rlabel);font-size:min(26px,var(--cmd))}
.result-label code,.tbar code{font-size:min(24px,var(--cmd))}
.term:not(.big){font-size:var(--out);line-height:var(--lead)}
.term.big{font-size:min(48px,calc(2 * var(--cmd)));margin-top:0}
.quiet{display:flex;gap:14px;align-items:center;margin-top:26px;font-size:25px;color:#c3d8eb}
.quiet .icon{color:var(--mint)}
.measuring .results{display:grid}
.measuring .response[hidden],.measuring .response{display:block!important;grid-area:1/1;min-width:0}
.art,.written,.papers,.revision,.ignore{display:flex;align-items:center;justify-content:center}
.art>.photo{width:98%;height:98%;border-radius:14px}
.art>div:not(.paper){width:100%;height:100%}
/* File diagrams */
.paper{border:2px solid #b8cdd8;border-radius:12px;box-shadow:0 6px 0 #e4eef1;background:#fff;width:91%;padding-bottom:18px}
.filename{display:flex;gap:15px;align-items:center;background:#edf5f8;border-radius:12px 12px 0 0;padding:12px 20px;color:var(--navy);font:700 28px/40px var(--mono);margin-bottom:14px}
.filename svg{width:27px;height:34px;color:#375b85}
.source-line{display:flex;gap:18px;padding:6px 12px;font:var(--file-size)/1.45 var(--mono);color:var(--ink)}
.source-line span{width:36px;flex:none;text-align:right;color:#67788a;user-select:none}
.source-line code{white-space:pre-wrap;overflow-wrap:anywhere}
.source-line.added{background:#ddf5eb;color:#075b59;box-shadow:inset 5px 0 #179481}
.source-line.removed{background:#ffefe8;color:#8a4a37}
.source-line.removed code{text-decoration:line-through}
.red{color:#bc3324}
.papers,.revision{flex-direction:column;gap:16px}
.papers>.written,.revision>.written{width:100%}
.papers .paper,.revision .paper{width:92%;padding-bottom:6px;box-shadow:0 4px 0 #e5edf1}
.papers .filename,.revision .filename{padding:3px 18px;font-size:24px;line-height:37px;margin-bottom:4px}
.papers .filename svg,.revision .filename svg{height:27px}
.papers .source-line,.revision .source-line{padding:1px 10px;line-height:1.36}
.rev-list{width:92%;display:grid;gap:3px}
.rev-list>div{display:flex;align-items:center;gap:20px;padding:3px 14px;font-size:24px;line-height:32px;color:#365470}
.rev-list b{font:700 22px/31px var(--mono);width:60px;border-radius:18px;background:#e1ebf0;color:var(--navy);text-align:center}
.rev-list>div:last-child{background:#e0f3ee;border-radius:10px;color:#065e5d;font-weight:700}
.rev-list>div:last-child b{background:var(--aqua);color:#fff}
.revision:has(.rev-list>div:nth-child(5)){gap:10px}
.rev-list:has(>div:nth-child(5)){gap:2px}
.rev-list:has(>div:nth-child(5))>div{font-size:22px;padding-block:0;line-height:29px}
.rev-list:has(>div:nth-child(5)) b{font-size:21px;line-height:29px}
.revision:has(.rev-list>div:nth-child(5)) .filename{line-height:31px}
.revision:has(.rev-list>div:nth-child(5)) .source-line{padding-block:0;line-height:1.25}
.ignore{gap:14px;padding:24px}
.ignore>div{flex:1;height:90%;background:#edf7f5;color:#076761;border-radius:12px}
.ignore b{display:block;text-align:center;font-size:31px;background:#077570;color:white;padding:14px;border-radius:12px 12px 0 0}
.ignore>div:only-child{flex:0 1 490px}
.ignore>div:only-child p{justify-content:center;font-size:30px;margin:23px 14px}
.ignore p{display:flex;align-items:center;gap:10px;margin:30px 14px;font-size:26px}
.ignore>div+div{background:#f0f3f7;color:#435b76}
.ignore>div+div b{background:#52687e}
.ignore>div+div .icon{display:none}
/* GitHub and synthesis pages */
.screen,.wide{position:absolute;top:230px;width:100%;height:502px}
.screen{display:grid;grid-template-columns:960px 480px;gap:32px;align-items:center}
.screen ol{list-style:none;padding:0;display:grid;gap:36px;font-size:30px}
.screen li,.repo-name{display:flex;align-items:flex-start;gap:16px}
.pin{flex:none;display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:#cf580d;color:white;font:700 25px/1 var(--sans)}
.shot{height:502px;display:flex;align-items:center;flex-direction:column;justify-content:center}
.annotated,.pat-route>div{position:relative}
.annotated:is(.r4-quick,.s3-url){padding-bottom:54px}
.annotated img{width:auto;height:auto;max-width:948px;max-height:490px}
.annotated .pin,.pat-route .pin{position:absolute;transform:translate(-50%,-50%);pointer-events:none}
.repo-name{margin-bottom:36px;font-size:30px;align-items:center;align-self:flex-start;margin-left:36px}
.repo-name code{font-size:30px}
.pat-route{display:flex;gap:34px;align-items:center}
.pat-route>div:first-child{width:224px}
.pat-route>div+div{width:644px}
/* A full-height GitHub capture and a fixed, 360px-wide teaching column. */
.slide[data-kind=web]{inset:0;height:900px}
.web-movie{position:absolute;left:0;top:0;width:1191px;height:900px;object-fit:contain;background:white}
.web-heading,[data-kind=web] .steps,.web-action,.web-frame .web-lens,.web-check{
  position:absolute;left:1216px;width:360px
}
.web-heading{top:18px;height:130px;display:grid;grid-template-rows:36px 1fr;align-items:center}
.web-heading .lab{display:flex;align-items:center;font-size:24px;gap:12px}
.web-heading h1{white-space:normal;font-size:34px;line-height:42px;margin:0}
:is([data-page="20"],[data-page="41"]) .web-heading h1{max-width:290px}
[data-kind=web] .steps{top:152px;height:64px}
[data-kind=web] .step.done .num{position:relative;margin-left:16px}
[data-kind=web] .step.done .num:before{
  content:"";position:absolute;left:-17px;top:13px;width:6px;height:11px;
  border:solid #06685f;border-width:0 3px 3px 0;transform:rotate(45deg)
}
.web-action{top:216px;height:144px;display:flex;align-items:center;font-size:34px;line-height:43px}
.web-heading h1,.web-action p,.web-check p{padding-block:5px}
.web-action p,.web-check p{text-wrap:balance}
.web-action :is(b,code){font-weight:700;color:#065e5d}
[data-page="24"] [data-show="4"] .web-action b:first-child{color:#a23f0d}
.web-action code,.web-check :is(code,b){white-space:nowrap}
.web-frame .web-lens{top:360px;height:220px;object-fit:contain;background:white;outline:2px solid var(--rule)}
.web-frame .web-lens:is(:hover,:focus-visible){outline:4px solid var(--aqua)}
#lightbox>.web-lens{position:absolute;inset:0;width:min(96vw,1080px);height:min(96vh,660px)}
.web-check{top:598px;height:134px;padding:0 10px;display:flex;align-items:center;gap:8px;
  color:#0b574d;background:#ddf3e9;border-radius:12px;font-size:24px;line-height:31px}
.web-check .icon{width:30px;height:30px;padding:4px;background:#087569;color:white;border-radius:50%;stroke-width:3}
#replay{display:none}
[data-kind=web].on~footer{left:1216px;right:24px;bottom:16px;height:142px;
  flex-direction:column;font-size:21px}
[data-kind=web].on~footer .controls{width:100%;flex-wrap:wrap;gap:10px}
[data-kind=web].on~footer .controls>i{display:none}
[data-kind=web].on~footer .controls button{gap:6px;padding:0;min-width:0}
[data-kind=web].on~footer kbd{font-size:18px;width:26px;height:28px;line-height:26px}
[data-kind=web].on~footer #teacher{width:158px}
[data-kind=web].on~footer #contents{width:132px}
[data-kind=web].on~footer #fullscreen{width:50px;order:1}
[data-kind=web].on~footer :is(#prev,#next){order:2;width:76px;height:52px;font-size:26px}
[data-kind=web].on~footer #replay{order:2;display:inline-flex;width:188px;height:52px;
  font-size:24px;font-weight:700;color:var(--navy);border:1.5px solid #b8c6d1}
[data-kind=web].on~footer #replay:hover{background:#e4ecef}
.equation{width:100%;padding:0 76px}
.formula,.choice{display:flex;align-items:center;gap:38px;font-size:40px}
.formula{justify-content:center;margin-bottom:72px}
.formula code{background:var(--navy);color:white;padding:20px 34px;font-size:50px;font-weight:700;border-radius:15px}
.formula code:first-child{background:var(--aqua)}
.formula span{font-size:64px}
.choice{border-top:2px solid #dbe5eb;padding:18px 60px}
.choice b{width:300px}
.choice code{font-size:36px;color:var(--aqua)}
'''

JS = r'''
'use strict';
const byId=id=>document.getElementById(id);
const deck=byId("deck"), panel=byId("notes"), menu=byId("menu");
const slides=Array.from(deck.querySelectorAll("section.slide"));
let index=0, beat=1;
function fit(){
  const w=window.innerWidth-panel.offsetWidth,h=window.innerHeight;
  const s=Math.min(w/1600,h/900);
  deck.style.transform='translate('+((w-1600*s)/2)+'px,'+((h-900*s)/2)+'px) scale('+s+')';
  fitZoom();
}
const box=byId('lightbox');
function fitZoom(){
  const clone=box.querySelector('.magnified');
  if(!clone)return;
  const scale=.96*Math.min(innerWidth/clone.offsetWidth,innerHeight/clone.offsetHeight);
  clone.style.transform='translate(-50%,-50%) scale('+scale+')';
}
const count=i=>Number(slides[i].dataset.frames);
const findPage=n=>slides.findIndex(s=>+s.dataset.page===+n);
const all=(el,css)=>Array.from(el.querySelectorAll(css));
function sizeTerminal(t){
  if(t.closest('[data-page="7"]')) return;
  // First choose a one-line command size where possible. Long commands can still
  // wrap visually, keeping the underlying data-cmd untouched for the clipboard.
  const chars=Math.max(...all(t,'[data-cmd]').flatMap(el=>el.dataset.cmd.split('\n').map(s=>s.length)));
  const preferred=Math.max(20,Math.min(28,Math.floor((t.clientWidth-89)/(chars*.601))));
  t.classList.add('measuring');
  const presets=[
    [28,24,1.50,68,10,57,10],[27,24,1.47,64,9,50,7],
    [26,23,1.43,60,8,47,6],[25,23,1.40,57,7,44,5],
    [24,22,1.37,54,6,42,4],[23,22,1.33,52,5,40,3],
    [22,21,1.31,50,4,38,3],[21,20,1.28,48,4,36,2],
    [20,20,1.25,44,3,34,2],[20,20,1.18,42,2,32,1]
  ];
  for(const [cmd,out,lead,bar,ypad,label,gap] of presets){
    for(const [prop,val] of Object.entries({cmd:Math.min(preferred,cmd),out,bar,ypad,rlabel:label,gap})){
      t.style.setProperty('--'+prop,val+'px');
    }
    t.style.setProperty('--lead',lead);
    if(t.lastElementChild.offsetTop+t.lastElementChild.offsetHeight<=t.clientHeight-9) break;
  }
  t.classList.remove('measuring');
}
function sizeSlide(){
  const s=slides[index];
  all(s,'.terminal').filter(t=>t.offsetWidth).forEach(sizeTerminal);
  for(const e of all(s,'.takeaway span:not([hidden]),header h1,.step')){
    const min=e.matches('.step')?22:e.matches('h1')?38:27;
    e.style.fontSize='';
    let size=parseFloat(getComputedStyle(e).fontSize);
    while((e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+1)&&size>min){
      e.style.fontSize=(--size)+'px';
    }
  }
}
// A fresh URL restarts even a GIF that has already stopped on its last frame.
let movie=null;
function playMovie(){
  if(movie){
    URL.revokeObjectURL(movie.src);
    movie.removeAttribute('src');
  }
  movie=slides[index].querySelector('.web-frame:not([hidden]) .web-movie');
  if(!movie)return;
  const raw=atob(movie.dataset.gif.split(',')[1]);
  const bytes=new Uint8Array(raw.length);
  for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i);
  movie.src=URL.createObjectURL(new Blob([bytes],{type:'image/gif'}));
}
function go(i,k=1){
  index=Math.max(0,Math.min(slides.length-1,i));
  beat=Math.max(1,Math.min(count(index),k));
  const s=slides[index], number=s.dataset.page;
  for(const p of slides){p.hidden=p!==s;p.classList.toggle('on',p===s)}
  s.dataset.step=beat;
  for(const el of all(s,'[data-show]')) el.hidden=+el.dataset.show!==beat;
  playMovie();
  for(const b of all(s,'.step')){
    const n=+b.dataset.index;
    b.classList.toggle('current',n===beat);
    b.classList.toggle('done',n<beat);
    if(n===beat) b.setAttribute('aria-current','step');
    else b.removeAttribute('aria-current');
  }
  for(const row of all(s,'.row')){
    row.classList.toggle('active',+row.dataset.row<=beat&&beat<=+row.dataset.through);
    row.classList.toggle('past',+row.dataset.through<beat);
  }
  for(const b of all(s,'.copy')){
    clearTimeout(b.timer);
    b.dataset.normal ||= b.querySelector('span').textContent;
    if(b.dataset.mode==='step'){
      b.hidden=!b.closest('.window').querySelector('.active');
      b.dataset.normal=b.closest('.window').querySelector('.active .replace')?'คัดลอกตัวอย่าง':'คัดลอกขั้นนี้';
    }
    resetCopy(b);
  }
  byId('number').textContent=number.padStart(2,'0');
  byId('total').textContent=slides.at(-1).dataset.page;
  byId('position').textContent=beat;
  byId('beats').textContent=count(index);
  byId('beatCount').hidden=count(index)===1;
  byId('prev').disabled=index===0&&beat===1;
  byId('next').disabled=index===slides.length-1&&beat===count(index);
  byId('notePage').textContent='หน้า '+number+' · '+s.dataset.title;
  byId('question').textContent=s.dataset.q;
  byId('answer').textContent=s.dataset.a;
  panel.scrollTop=0;
  for(const b of all(menu,'[data-go]')) b.toggleAttribute('aria-current',b.dataset.go===number);
  const hash='#'+number+(beat===1?'':'.'+beat);
  if(location.hash!==hash) history.replaceState(null,'',hash);
  sizeSlide();
}
function parseHash(){
  const m=location.hash.match(/^#(\d+)(?:\.(\d+))?$/);
  if(!m)return go(0);
  go(findPage(m[1]),Number(m[2]||1));
}
function move(n){
  if(n===1 && beat===count(index)){
    if(index+1<slides.length)go(index+1);
  }else if(n===-1 && beat===1){
    if(index>0)go(index-1,count(index-1));
  }else go(index,beat+n);
}
function toggleNotes(){
  panel.hidden=!panel.hidden;
  byId("teacher").setAttribute('aria-expanded',String(!panel.hidden));
  fit();
}
function toggleMenu(){
  if(menu.open) return menu.close();
  menu.showModal();
  menu.querySelector('[aria-current]').focus();
}
async function full(){
  if(document.fullscreenElement) await document.exitFullscreen();
  else if(document.fullscreenEnabled) await document.documentElement.requestFullscreen();
}
function resetCopy(b){
  b.querySelector('span').textContent=b.dataset.normal;
  b.querySelector('use').setAttribute('href','#i-copy');
  b.classList.remove('ok');
}
async function copyCommands(b){
  const current=slides[index], k=beat;
  const group=b.closest('.window');
  const lines=all(group,b.dataset.mode==='step'?'.active [data-cmd]':'[data-cmd]');
  const text=lines.map(el=>el.dataset.cmd).join('\n');
  let ok=false;
  try {await navigator.clipboard.writeText(text);ok=true}
  catch(e){
    const tmp=document.createElement('textarea');
    tmp.value=text;
    tmp.style.cssText='position:fixed;top:0;left:0;opacity:0';
    document.body.append(tmp);tmp.select();
    try{ok=document.execCommand('copy')}finally{tmp.remove();b.focus({preventScroll:true})}
  }
  if(!ok) {window.prompt('คัดลอกคำสั่งด้วย Ctrl+C',text);return}
  if(current!==slides[index]||k!==beat) return;
  b.querySelector('span').textContent='คัดลอกแล้ว';
  b.querySelector('use').setAttribute('href','#i-tick');
  b.classList.add('ok');
  clearTimeout(b.timer);
  b.timer=setTimeout(()=>resetCopy(b),1500);
}
all(deck,'.copy').forEach(b=>b.onclick=()=>copyCommands(b));
all(deck,'.step').forEach(b=>b.onclick=()=>go(index,+b.dataset.index));
all(document,'[data-go]').forEach(b=>b.onclick=()=>{
  if(menu.open) menu.close();
  go(findPage(b.dataset.go),Number(b.dataset.beat||1));
});
for(const panel of all(deck,'.art,.artwork')){
  if(!panel.querySelector('[data-zoom]')) panel.setAttribute('data-zoom','');
}
all(deck,'[data-zoom]').forEach(art=>{
  art.setAttribute('tabindex','0');
  const expand=()=>{
    const clone=art.cloneNode(true);
    clone.removeAttribute('tabindex');
    if(art.matches('.web-lens'))clone.title='คลิกหรือกด Esc เพื่อปิด';
    if(art.matches('.art,.artwork')){
      clone.classList.add('magnified');
      clone.style.width=art.offsetWidth+'px';
      clone.style.height=art.offsetHeight+'px';
    }
    box.replaceChildren(clone);
    box.showModal();
    fitZoom();
  };
  art.addEventListener('click',expand);
  art.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();e.stopPropagation();expand()}});
});
box.onclick=()=>box.close();
box.onclose=()=>box.replaceChildren();
byId('teacher').onclick=byId('closeNotes').onclick=toggleNotes;
byId('contents').onclick=byId('closeMenu').onclick=toggleMenu;
byId('prev').onclick=()=>move(-1);
byId('replay').onclick=playMovie;
byId('next').onclick=()=>move(1);
byId('fullscreen').onclick=full;
byId('fullscreen').hidden=!document.fullscreenEnabled;
addEventListener('keydown',e=>{
  if(e.ctrlKey||e.metaKey||e.altKey) return;
  const key=e.key.toLowerCase();
  if(box.open) return;
  if(menu.open){if(key==='o')toggleMenu();return}
  if(key==='enter'&&e.target.closest('button'))return;
  if(['arrowright','pagedown',' ','enter'].includes(key))move(1);
  else if(['arrowleft','pageup','backspace'].includes(key))move(-1);
  else if(key==='home')go(0);
  else if(key==='end')go(slides.length-1,count(slides.length-1));
  else if(key==='n'||(key==='escape'&&!panel.hidden))toggleNotes();
  else if(key==='o')toggleMenu();
  else if((key==='r'||e.code==='KeyR')&&movie)playMovie();
  else if(key==='f')full();
  else return;
  e.preventDefault();
});
addEventListener('resize',fit);
addEventListener('hashchange',parseHash);
fit();parseHash();
document.fonts.ready.then(sizeSlide);
'''


@lru_cache(None)
def _embed(name):
    if name.endswith(('.gif', '.png')):
        path = ROOT / 'img' / 'gif' / name
        mime = path.suffix[1:]
    else:
        path = ROOT / 'img' / (name+'.jpg')
        mime = 'jpeg'
    return f'data:image/{mime};base64,' + base64.b64encode(path.read_bytes()).decode('ascii')


def _render(p):
    note = NOTES[str(p.page)]
    lab = f'LAB {p.group} ขั้น {p.tag}' if p.tag else ''
    group = f'LAB {p.group} · {LABS[p.group]}' if 1 <= p.group <= 4 else LABS[p.group]
    body = p.body() if callable(p.body) else p.body
    for refs in re.findall(r'data-written="([^"]+)"', body):
        for ref in refs.split():
            if record(ref).lab != p.group:
                raise ValueError(f'หน้า {p.page} มีไฟล์จากต่าง LAB {ref}')
    head = '' if p.kind in ('cover','opener','web') else _header(p)
    return (f'<section class="slide" data-title="{esc(p.title)}" data-group="{esc(group)}" data-lab="{lab}" '
            f'data-q="{esc(note["q"])}" data-a="{esc(note["a"])}" data-frames="{p.count}" data-page="{p.page}" '
            f'data-kind="{p.kind}" style="--beats:{p.count}" aria-label="หน้า {p.page} {esc(p.title)}" hidden>'
            f'{head}{body}</section>')


def build(out=DEFAULT):
    if not SLIDES:
        raise ValueError('ยังไม่มีสไลด์')
    LAB_PAGES.clear()
    pages = sorted(SLIDES.values(), key=lambda p:p.page)
    for slide in pages:
        for n in slide.steps:
            LAB_PAGES[slide.group, n].append(slide.page)
    sections = '\n'.join(_render(p) for p in pages)
    menu, last = '', -1
    for p in pages:
        if last != p.group:
            last = p.group
            label = f'LAB {last} · ' if 1 <= last <= 4 else ''
            menu += f'<h3>{label}{LABS[last]}</h3>'
        menu += f'<button data-go="{p.page}"><b>{p.page:02d}</b>{esc(p.title)}</button>'
    fonts = (ROOT / 'fonts.css').read_text(encoding='utf-8')
    doc = f'''<!doctype html>
<html lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Week 02 · Git และ GitHub | MLOps</title>
<style>{fonts}
{CSS}</style></head>
<body>{DEFS}<main id="deck" aria-label="Week 02 เรื่อง Git และ GitHub">
{sections}
{FOOTER}{menu}</dialog>
<dialog id="lightbox" aria-label="ขยายภาพ คลิกหรือกด Esc เพื่อปิด"></dialog>
<script>{JS}</script></body></html>
'''
    doc = re.sub(r'@img:([a-z0-9-]+)@', lambda m:_embed(m[1]), doc)
    raw = doc.encode('utf-8')
    if len(raw) > 12_000_000:
        raise ValueError(f'HTML ก่อนฝัง GIF และแว่นขยายเกิน 12 MB ({len(raw)} bytes)')
    # Keep the original size check for the deck. Add each walkthrough asset once,
    # after the check, without duplicating its data URI in a script or preload.
    raw = re.sub(rb'@web:(p\d+-[1-5](?:-lens\.png|\.gif))@',
                 lambda m: _embed(m[1].decode('ascii')).encode('ascii'), raw)
    target = Path(out)
    target.parent.mkdir(exist_ok=True, parents=True)
    target.write_bytes(raw)
    return target

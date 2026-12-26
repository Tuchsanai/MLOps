"""Run a LAB guide for real and write the real results back into it. The guide (README.md) is the only source.

python run_lab.py 1 --container devtools-w03-lab1-xxxxxx        (needs Docker, pip install pyte pillow, Windows fonts)

For every ```bash block of the numbered steps, in order:
  1. type it into one SSH login of the container (root@devtools, image tuchsanai/devtools:2569_2)
  2. write images/lab<n>-<step><letter>.gif and put the picture right under the block
  3. put the real output in the ```text block under the picture (no output -> no block)
Blocks inside <details> (exercises) are run too, without a picture.
A line  <!-- key Ctrl+X -->  presses that key in the editor the command before it has opened (git merge opens nano).
A block is skipped when the line above it is  <!-- skip -->  (setup the reader does once, or steps on GitHub).
At the end the commits must be the ones listed in backbone.py, otherwise nothing is written.
"""
import argparse, copy, json, os, re, subprocess, sys

import pyte
from PIL import Image, ImageDraw, ImageFont

import backbone

HERE = os.path.dirname(os.path.abspath(__file__))
WEEK = os.path.normpath(os.path.join(HERE, '..', '..'))
FOLDER = {1: '00_LAB1', 2: '01_LAB2', 3: '02_LAB3', 4: '03_LAB4', 5: '04_LAB5'}
THAI = 'กขคงจฉชซ'
IMAGE = 'tuchsanai/devtools:2569_2'
ANSI = re.compile(r'\x1b\[[0-9;?]*[a-zA-Z]|\x1b\][^\x07]*\x07|\x1b[=>]')

# runs inside the container: types commands into one real bash, returns the raw terminal bytes of each
DRIVER = r'''
import json,os,pty,re,select,sys,time,fcntl,termios,struct
spec=json.load(open(sys.argv[1])); pid,fd=pty.fork()
if pid==0:
    os.environ['TERM']='xterm-256color'
    # a real SSH login, like the reader's; the key pair was made by start.sh of the image
    os.execvp('ssh',['ssh','-tt','-i','/etc/devtools/ssh/devtoolSSH','-o','BatchMode=yes','-o','StrictHostKeyChecking=no','-o','UserKnownHostsFile=/dev/null','-o','LogLevel=ERROR','root@localhost'])
def size(rows):
    fcntl.ioctl(fd,termios.TIOCSWINSZ,struct.pack('HHHH',rows,112,0,0))
size(60)
def drain():
    while select.select([fd],[],[],0.4)[0]: os.read(fd,65536)
P=re.compile(rb'root@[\w-]+:[^\r\n]*[#] $'); A=re.compile(rb'\x1b\[[0-9;?]*[a-zA-Z]|\x1b\][^\x07]*\x07')
def read(limit=60,editor=False):
    b=b''; t=time.time()
    while time.time()-t<limit:
        if select.select([fd],[],[],0.12)[0]:
            try: b+=os.read(fd,65536)
            except OSError: break
        elif P.search(A.sub(b'',b)) or (editor and b'^X Exit' in A.sub(b'',b.replace(b'\x1b(B',b''))): return b.decode('utf-8','replace')
    raise SystemExit('TIMEOUT '+repr(b[-300:]))
first=read(); out=[]
for c in spec:
    if c.get('editor'): size(14); drain()
    if c.get('key'): os.write(fd,{'Ctrl+X':b'\x18'}[c['key']]); r=read(); size(60); drain()
    else: os.write(fd,c['cmd'].encode()+b'\n'); r=read(editor=c.get('editor'))
    if not c.get('hide'): out.append({**c,'raw':r})
first=re.split(r'\r?\n',first)[-1]          # without the welcome text
json.dump({'prompt':first,'cmds':out},open(sys.argv[2],'w'))
'''


def docker(*a, stdin=None):
    # bytes, not text: Windows would turn \n into \r\n on the way into the container
    r = subprocess.run(['docker', *a], input=None if stdin is None else stdin.encode('utf-8'), capture_output=True)
    if r.returncode:
        raise SystemExit(f'docker {" ".join(a)[:120]}\n' + (r.stdout[-800:] + r.stderr[-1500:]).decode('utf-8', 'replace'))
    return r.stdout.decode('utf-8')


def split(block):
    """bash block -> single commands (a heredoc is one command)"""
    out, cur, end = [], [], None
    for line in block.strip('\n').split('\n'):
        cur.append(line)
        if end:
            if line != end:
                continue
            end = None
        else:
            m = re.search(r"<<'(\w+)'", line)
            if m:
                end = m[1]
                continue
        out.append('\n'.join(cur))
        cur = []
    return [c for c in out if c.strip()]


def parse(text):
    """-> list of blocks {id, step, letter, title, cmds, start, end}; start/end = the bash block in `text`"""
    blocks, step, title, label, practice = [], None, '', None, None
    pos, lines = 0, text.split('\n')
    offs = []
    for l in lines:
        offs.append(pos)
        pos += len(l) + 1
    i = 0
    while i < len(lines):
        l = lines[i]
        m = re.match(r'## (\d+)\. (.+)', l)
        if m:
            step, title, label, practice = int(m[1]), m[2], None, None
        elif l.startswith('## '):
            step = None
        elif re.match(r'### ', l):
            label = None
        p = re.match(r'\*\*ข้อ (\d+)\*\*', l)
        if p:
            practice, step = int(p[1]), None
        g = re.match(r'\*\*([' + THAI + r'])\. (.+?)\*\*', l)
        if g:
            label = (g[1], g[2])
        key = re.match(r'<!-- key (\S+) -->$', l)
        if key and step:
            blocks.append(dict(step=step, practice=None, letter=label[0], title=label[1], cmds=[key[1]], key=key[1], start=offs[i], end=offs[i] + len(l)))
        if l == '```bash':
            j = i + 1
            while lines[j] != '```':
                j += 1
            above = next((x for x in reversed(lines[:i]) if x.strip()), '')
            if '<!-- skip -->' not in above and (step or practice):
                blocks.append(dict(step=step, practice=None if step else practice, letter=label[0] if label and step else '', title=(label[1] if label else title) if step else '',
                                   cmds=split('\n'.join(lines[i + 1:j])), start=offs[i], end=offs[j] + 3))
            i = j
        i += 1
    seen = set()
    for b in blocks:
        b['id'] = f"{b['step']:02d}{chr(97 + THAI.index(b['letter'])) if b['letter'] else ''}" if b['step'] else f"p{b['practice']}"
        if b['step']:
            assert b['id'] not in seen, f"two blocks share step {b['id']}: give each its own **ก. ...** label"
            seen.add(b['id'])
    return blocks


def message_of(cmd):
    m = re.match(r'git commit .*-(?:a?m) "(.+)"', cmd)
    if m:
        return m[1]
    m = re.match(r'git merge ([\w-]+)$', cmd)
    return f"Merge branch '{m[1]}'" if m else None


def editor_screens(cmds):
    """separate the editor from the ordinary terminal text: the command that opened it keeps `nano` (raw) and `screen`
    (what was visible); the key press keeps the output that follows once the editor is closed"""
    last, early = None, ''
    for c in cmds:
        if c.get('editor'):
            typed, _, c['nano'] = c['raw'].partition('\x1b[?1049h')
            assert c['nano'], f"no editor opened by: {c['cmd']}"
            scr = pyte.Screen(COLS, 14)
            pyte.Stream(scr).feed(c['nano'])
            c['screen'] = [l.rstrip() for l in scr.display]
            c['raw'], last = c['cmd'] + '\r\n', c
            early = re.sub(r'\x1b\[\?2004l\r?', '', typed.split('\r\n', 1)[1])
        elif c.get('key'):
            after = re.sub(r'^(?:\s|\x1b[=>]|\x1b\[\?\d+[hl])+', '', c['raw'].split('\x1b[?1049l')[-1])
            c.update(cmd=c['key'], raw=c['key'] + '\r\n' + early + after, nano=last['nano'], opened=last['cmd'])
    return cmds


def clean(raw):
    t = re.sub(r'\r+\n', '\n', ANSI.sub('', raw))
    return [([p for p in l.split('\r') if p] or [''])[-1].rstrip() for l in t.split('\n')]


def body(c):
    return '\n'.join(clean(c['raw'])[len(c['cmd'].split('\n')):-1])


def shown(cmds):
    """text for the guide: every command with its output; commands without any output are left out when nothing is learned from them"""
    o = []
    for c in cmds:
        b = body(c)
        if c.get('editor'):
            continue
        if c.get('key'):
            o.append(b)
            continue
        if not b and re.match(r'(cd|mkdir) ', c['cmd']):
            continue
        o.append('$ ' + c['cmd'].split('\n')[0] + (' ...' if '\n' in c['cmd'] else ''))
        if b:
            o.append(b)
    return '\n'.join(o) if any(body(c) for c in cmds) else ''


# ---------------------------------------------------------------- GIF
COLS, LH, CW, BAR = 112, 23, 10, 46
W = COLS * CW + 22
MONO = ImageFont.truetype('C:/Windows/Fonts/consola.ttf', 18)
HEAD = ImageFont.truetype('C:/Windows/Fonts/consolab.ttf', 20)
TH = ImageFont.truetype('C:/Windows/Fonts/LeelaUIb.ttf', 20)
COL = {'default': '#e8edf4', 'black': '#808a99', 'red': '#ff7b72', 'green': '#6ee787', 'brown': '#ffd866', 'yellow': '#ffd866', 'blue': '#79b8ff', 'magenta': '#d2a8ff', 'cyan': '#5fe3dc', 'white': '#ffffff'}


def thai(d, x, y, text, fill):
    """Pillow without raqm puts a tone mark on top of the vowel below it: draw the mark a little higher"""
    before = ''
    for ch in text:
        lift = 6 if ch in '\u0e48\u0e49\u0e4a\u0e4b\u0e4c' and before in '\u0e31\u0e34\u0e35\u0e36\u0e37\u0e4d' and before else 0
        d.text((x, y - lift), ch, font=TH, fill=fill)
        x += d.textlength(ch, font=TH)
        before = ch
    return x


def frame(buf, cur, rows, left, title, right):
    im = Image.new('RGB', (W, BAR + 16 + rows * LH), '#0b1220')
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, BAR], fill='#15294a')
    x = 14
    for part, col in ((left, '#5fe3dc'), ('   ' + title, '#ffffff')):
        x = thai(d, x, 9, part, col)
    d.text((W - 14 - d.textlength(right, font=MONO), 14), right, font=MONO, fill='#8fd3cf')
    top = max(0, cur[1] - rows + 1)
    for r in range(rows):
        for c, ch in buf.get(top + r, {}).items():
            if ch.reverse:
                d.rectangle([11 + c * CW, BAR + 8 + r * LH, 11 + (c + 1) * CW, BAR + 7 + (r + 1) * LH], fill='#cfd8e3')
            if ch.data.strip():
                f = MONO if ord(ch.data[0]) < 0x0e00 else TH
                d.text((11 + c * CW, BAR + 8 + r * LH), ch.data, font=f, fill='#0b1220' if ch.reverse else COL.get(ch.fg, '#' + ch.fg if re.fullmatch('[0-9a-f]{6}', ch.fg) else COL['default']))
    y = BAR + 9 + (cur[1] - top) * LH
    d.rectangle([11 + cur[0] * CW, y, 20 + cur[0] * CW, y + LH - 4], fill='#ffffff')
    under = buf.get(cur[1], {}).get(cur[0])
    if under and under.data.strip():
        d.text((11 + cur[0] * CW, y - 1), under.data, font=MONO, fill='#0b1220')
    return im


def gif(cmds, prompt, path, left, title, right):
    scr = pyte.Screen(COLS, 400)
    st = pyte.Stream(scr)
    st.feed(prompt)
    fr = []

    def snap(ms):
        fr.append(({y: {x: copy.copy(scr.buffer[y][x]) for x in range(COLS)} for y in range(scr.cursor.y + 2)}, (scr.cursor.x, scr.cursor.y), ms))
    def nano(c, ms):
        nonlocal scr, st
        scr = pyte.Screen(COLS, 14)
        st = pyte.Stream(scr)
        st.feed(c['nano'])
        fr.append(({y: {x: copy.copy(scr.buffer[y][x]) for x in range(COLS)} for y in range(14)}, (scr.cursor.x, scr.cursor.y), ms))
    if not cmds[0].get('key'):
        snap(700)
    for c in cmds:
        if c.get('key'):
            nano(c, 2600)
            scr = pyte.Screen(COLS, 400)
            st = pyte.Stream(scr)
            st.feed(prompt + c['opened'] + '\r\n' + c['raw'].split('\r\n', 1)[1])
            snap(5000)
            continue
        n = len(c['cmd'].split('\n'))
        lines = c['raw'].split('\r\n')
        toks = re.findall(r'\x1b\[[0-9;?]*[a-zA-Z]|[\s\S]', '\r\n'.join(lines[:n]))
        k = max(1, len(toks) // min(16, max(4, len(toks) // 4)))
        for i in range(0, len(toks), k):
            st.feed(''.join(toks[i:i + k]))
            snap(80)
        snap(450)
        if c.get('editor'):
            nano(c, 5000)
            continue
        rest = '\r\n'.join(lines[n:])
        st.feed('\r\n' + rest)
        snap(1500 + min(2600, 240 * rest.count('\n')))
    fr[-1] = (*fr[-1][:2], 5000)
    rows = min(30, max(14 if any(c.get('nano') for c in cmds) else 6, max(f[1][1] for f in fr) + 2))
    ims = [frame(b, c, rows, left, title, right) for b, c, _ in fr]
    pal = ims[-1].quantize(64, dither=0)
    q = [x.quantize(palette=pal, dither=0) for x in ims]
    q[0].save(path, save_all=True, append_images=q[1:], duration=[f[2] for f in fr], loop=0, optimize=True)


def main():
    a = argparse.ArgumentParser()
    a.add_argument('lab', type=int)
    a.add_argument('--container', required=True, help='throwaway container, created when missing; never the student container "devtools"')
    a.add_argument('--check', action='store_true', help='run and compare only, write nothing')
    a = a.parse_args()
    assert a.container.startswith('devtools-'), 'use a throwaway container name: devtools-w03-...'
    n, folder = a.lab, os.path.join(WEEK, FOLDER[a.lab])
    readme = os.path.join(folder, 'README.md')
    text = open(readme, encoding='utf-8').read()
    blocks = parse(text)
    if a.container not in docker('ps', '-a', '--format', '{{.Names}}').split():
        docker('run', '-dit', '--name', a.container, '--hostname', 'devtools', '--privileged', IMAGE)
    docker('exec', a.container, 'timeout', '60', 'bash', '-c', 'until [ -f /etc/devtools/ssh/devtoolSSH ] && (echo > /dev/tcp/127.0.0.1/22) 2>/dev/null; do sleep 1; done')
    run = f'run{os.getpid()}'
    docker('exec', a.container, 'mkdir', '-p', f'/root/{run}')
    docker('exec', '-i', a.container, 'bash', '-c', 'cat > /root/.gitconfig', stdin='[user]\n\tname = Somchai Student\n\temail = student@example.com\n[core]\n\tpager = cat\n')
    docker('exec', a.container, 'bash', '-c', f'[ ! -e /workspace/wine-lab ] || mv /workspace/wine-lab /root/{run}/previous')
    if n > 1:
        docker('exec', '-i', '-w', '/workspace', a.container, 'bash', '-s', stdin=backbone.script(n - 1))
    spec = []
    for i, b in enumerate(blocks):
        for c in b['cmds']:
            msg = message_of(c)
            if msg:
                spec.append({'cmd': ' ' + backbone.env(msg), 'hide': True, 'block': i})
            if b.get('key'):
                spec[-1]['editor'] = True
                spec.append({'cmd': c, 'key': c, 'block': i})
            else:
                spec.append({'cmd': c, 'block': i})
    docker('exec', '-i', a.container, 'bash', '-c', f'cat > /root/{run}/driver.py', stdin=DRIVER)
    docker('exec', '-i', a.container, 'bash', '-c', f'cat > /root/{run}/spec.json', stdin=json.dumps(spec))
    docker('exec', a.container, 'python3', f'/root/{run}/driver.py', f'/root/{run}/spec.json', f'/root/{run}/out.json')
    res = json.loads(docker('exec', a.container, 'cat', f'/root/{run}/out.json'))
    editor_screens(res['cmds'])
    # ---- the guide must end on the commits of backbone.py
    want = docker('exec', '-i', '-w', f'/root/{run}', a.container, 'bash', '-s', stdin=backbone.script(n).replace('/workspace/wine-lab', f'/root/{run}/expected') + '\ngit log --all --format="%h %s" | sort; git branch\n')
    got = docker('exec', '-w', '/workspace/wine-lab', a.container, 'bash', '-c', 'git log --all --format="%h %s" | sort; git branch; git status -s')
    ok = want.split('\n')[sum(l.startswith('@') for l in want.split('\n')):] == got.split('\n')
    print('commits:', 'same as backbone.py' if ok else 'DIFFERENT\n--- want\n' + want + '--- got\n' + got)
    changed, new, prompt, recs, shift = 0, text, res['prompt'], {}, 0
    os.makedirs(os.path.join(folder, 'images'), exist_ok=True)
    for i, b in enumerate(blocks):
        cmds = [c for c in res['cmds'] if c['block'] == i]
        key = b['step'] or f"p{b['practice']}"
        recs.setdefault(key, []).extend({k: c[k] for k in ('cmd', 'raw', 'screen', 'key') if k in c} for c in cmds)
        at = b['end'] + shift
        tail = new[at:]
        m = re.match(r'\n+(!\[[^\]]*\]\(images/lab\d-\d\d[a-z]?\.gif\)\n*)?(```text\n.*?^```)?', tail, re.S | re.M)
        pic, txt = (m[1] or '').strip() if m else '', shown(cmds)
        part = ''
        if b['step']:
            name = f"lab{n}-{b['id'] if b['letter'] else b['id'] + 'a'}.gif"
            alt = re.match(r'!\[([^\]]*)\]', pic)[1] if pic else f"LAB {n} ขั้น {b['step']}{b['letter']} {re.sub('[`*]', '', b['title'])}"
            part += f'\n\n![{alt}](images/{name})'
            if ok and not a.check:
                gif(cmds, prompt, os.path.join(folder, 'images', name), f"LAB {n} · ขั้น {b['step']}{b['letter']}", re.sub('[`*]', '', b['title']), f"[ {b['key']} ]" if b.get('key') else 'devtools')
        if txt:
            part += f'\n\n```text\n{txt}\n```'
        used = m.end() if m and (m[1] or m[2]) else 0
        if not m[2] and used:
            used = len(tail[:used].rstrip('\n'))
        changed += tail[:used] != part
        new = new[:at] + part + tail[used:]
        shift += len(part) - used
        if not cmds[-1].get('editor'):
            prompt = clean(cmds[-1]['raw'])[-1] + ' '
    print(f'{len(blocks)} blocks, {len(res["cmds"])} commands, {changed} blocks changed')
    for i, b in enumerate(blocks):
        print(f"--- {b['id']} {b['title']}")
        print(shown([c for c in res['cmds'] if c['block'] == i]))
    if not ok:
        sys.exit(1)
    if a.check:
        return
    open(readme, 'w', encoding='utf-8', newline='\n').write(new)
    json.dump([{'n': k, 'cmds': v} for k, v in recs.items()], open(os.path.join(WEEK, 'tools', 'slides', 'rec', f'lab{n}.rec.json'), 'w', encoding='utf-8'), ensure_ascii=False)


if __name__ == '__main__':
    main()

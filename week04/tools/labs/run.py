"""Run the Week 04 LAB guides for real and write README.md with the real results and GIFs.

python week04/tools/labs/run.py 1 2 3 4        (Docker, pip install pyte pillow, Windows fonts)

Source of a guide : src/lab<n>.md        Result : week04/0<n-1>_LAB<n>/README.md + images/lab<n>-*.gif
SSH login, typing, cleaning and drawing come from week03/tools/labs/run_lab.py. What is new here:

  one container for all LABs     LAB n starts from what LAB n-1 left; earlier LABs are replayed when they are not asked for
  {{commit message}}             the hash of that commit, in commands and in the text
  <!-- key Ctrl+X -->            presses the key in the nano window that the command before it opened
  <!-- github -->                the block talks to GitHub. Without --github it is rehearsed against a bare repository in the
                                 container and the guide keeps what was recorded from the real GitHub before
                                 (or says that it is not recorded yet), never the rehearsal

--github FILE reads GIT_USER_NAME and GIT_TOKEN from FILE and uses https://github.com/<name>/digit-lab, which must be a new and
empty private repository. The token only goes to the throwaway container; the account name is written as OWNER everywhere.

LAB 1 downloads the starter project from main on GitHub: push starter/digit-lab.tar.gz before running when it changes.
Commit dates are fixed (clock.json: command -> dates, one for each time it is typed), so the hashes stay the same every time
the guides are run, also when new commands are put between the old ones. A command that is not listed gets the date before it
plus one second. write() stops when a hash changes, because the GitHub steps were recorded with the old ones.
"""
import argparse, concurrent.futures, json, os, re, secrets, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
WEEK = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(WEEK, '..', 'week03', 'tools', 'labs'))
import run_lab as w3  # noqa: E402

FOLDER = {1: '00_LAB1', 2: '01_LAB2', 3: '02_LAB3', 4: '03_LAB4'}
REPO = '/workspace/digit-lab'
START = {1: 1798509600, 2: 1798520400, 3: 1798596000, 4: 1798682400}      # 29 Dec 2026 09:00 and 12:00, 30 Dec 09:00, 31 Dec 09:00 (+07:00)
CLOCK = json.load(open(os.path.join(HERE, 'clock.json'), encoding='utf-8'))
WAIT = '> ⏳ ภาพและผลรันของช่วงนี้จะเพิ่มหลังรันกับ GitHub จริง'
# GitHub adds this when the case of GIT_USER_NAME differs from the real account name; a reader never sees it
MOVED = re.compile(r'remote: This repository moved\. Please use the new location:[^\n]*\n[^\n]*remote:   https://github\.com/OWNER/digit-lab\.git[^\n]*\n')
DATED = re.compile(r'git (commit|revert|merge|tag -a|stash|pull|switch|reset)\b')

# the week03 driver, plus {{message}} -> hash at the moment the command is typed
DRIVER = w3.DRIVER.replace("first=read(); out=[]", '''import subprocess
def resolve(t):
    def one(m):
        o=subprocess.run(['git','-C',%r,'log','--all','--reflog','--format=%%h\\t%%s'],capture_output=True,text=True).stdout.split('\\n')
        h=[l.split('\\t')[0] for l in o if l.split('\\t')[1:]==[m[1]]]
        if not h: raise SystemExit('no commit called '+m[1])
        return h[0]
    return re.sub(r'\\{\\{(.+?)\\}\\}',one,t)
first=read(); out=[]''' % REPO).replace("for c in spec:\n", "for c in spec:\n    c['cmd']=resolve(c['cmd'])\n")
assert DRIVER.count('resolve(') == 2


def blocks_of(text):
    out = w3.parse(text)
    for b in out:
        above = text[:b['start']].rstrip('\n').rsplit('\n', 1)[-1]
        b['mark'] = 'github' if above == '<!-- github -->' else ''
    return out


def spec_of(n, blocks):
    spec, t, known = [], START[n], {c: list(x) for c, x in CLOCK[str(n)].items()}
    for i, b in enumerate(blocks):
        for c in b['cmds']:
            if b.get('key'):
                spec[-1]['editor'] = True
                spec.append({'cmd': c, 'key': c, 'block': i})
                continue
            if DATED.match(c):
                t = known[c].pop(0) if known.get(c) else t + 1
                spec.append({'cmd': f' export GIT_AUTHOR_DATE="{t} +0700" GIT_COMMITTER_DATE="{t} +0700"', 'hide': True, 'block': i})
            spec.append({'cmd': c, 'block': i})
    return spec


def play(box, n, blocks, owner):
    run = f'/root/run{n}'
    w3.docker('exec', box, 'mkdir', '-p', run)
    for name, data in (('driver.py', DRIVER), ('spec.json', json.dumps(spec_of(n, blocks)))):
        w3.docker('exec', '-i', box, 'bash', '-c', f'cat > {run}/{name}', stdin=data)
    w3.docker('exec', box, 'python3', f'{run}/driver.py', f'{run}/spec.json', f'{run}/out.json')
    res = json.loads(w3.docker('exec', box, 'cat', f'{run}/out.json'))
    if owner:
        for c in res['cmds']:
            c['raw'] = re.sub(re.escape(f'github.com/{owner}/'), 'github.com/OWNER/', c['raw'], flags=re.I)
            c['raw'] = MOVED.sub('', c['raw'])
            assert owner.lower() not in c['raw'].lower(), 'account name in the output of ' + c['cmd']
    w3.editor_screens(res['cmds'])
    log = w3.docker('exec', '-w', REPO, box, 'git', 'log', '--all', '--reflog', '--format=%h\t%s')
    names = {}
    for line in log.strip().split('\n'):
        h, s = line.split('\t', 1)
        names.setdefault(s, h)
    return res, names


def write(n, text, blocks, res, names, real, pool):
    folder = os.path.join(WEEK, FOLDER[n])
    os.makedirs(os.path.join(folder, 'images'), exist_ok=True)
    out, at, prompt, jobs, recs = '', 0, res['prompt'], [], {}
    rec = os.path.join(WEEK, 'tools', 'slides', 'rec', f'lab{n}.rec.json')
    old = json.load(open(rec, encoding='utf-8')) if os.path.exists(rec) else {'names': {}, 'steps': []}
    moved = {m: (h, names[m]) for m, h in old['names'].items() if m in names and names[m] != h}
    assert real or not moved, f'LAB {n}: these hashes changed, so the GitHub recordings no longer fit: {moved}'
    before = {}                       # a recorded GitHub step is found by its commands, so steps may get new letters
    for x in old['steps']:
        before.setdefault(tuple(c['cmd'] for c in x['cmds']), []).append(x['cmds'])
    for i, b in enumerate(blocks):
        cmds = [c for c in res['cmds'] if c['block'] == i]
        block = '' if b.get('key') else '```bash\n' + '\n'.join(c['cmd'] for c in cmds) + '\n```'
        head = text[at:b['start']]
        if b['mark']:
            head = head[:head.rindex('<!-- ')]
        out += head + block
        at = b['end']
        key, live = f"{b['step'] or 'p' + str(b['practice'])}{b['letter']}", not b['mark'] or real
        same = before.get(tuple(c['cmd'] for c in cmds))
        seen = same.pop(0) if same else None
        if not live and not seen:
            out += '\n\n' + WAIT
        else:
            if not live:
                cmds = seen
            if b['step']:
                name = f"lab{n}-{b['id'] if b['letter'] else b['id'] + 'a'}.gif"
                title = re.sub('[`*]', '', b['title'])
                out += ('\n\n' if block else '') + f"![LAB {n} ขั้น {b['step']}{b['letter']} {title}](images/{name})"
                jobs.append(pool.submit(w3.gif, cmds, prompt, os.path.join(folder, 'images', name), f"LAB {n} · ขั้น {b['step']}{b['letter']}", title, f"[ {b['key']} ]" if b.get('key') else 'devtools'))
            txt = w3.shown(cmds)
            if txt:
                out += f'\n\n```text\n{txt}\n```'
            recs.setdefault(key, []).extend({k: c[k] for k in ('cmd', 'raw', 'screen', 'key') if k in c} for c in cmds)
        if not cmds[-1].get('editor'):
            prompt = w3.clean(cmds[-1]['raw'])[-1] + ' '
    out += text[at:]
    out = re.sub(r'\{\{(.+?)\}\}', lambda m: names[m[1]], out)
    assert '<!-- ' not in out, re.search('<!-- .*', out)[0]
    open(os.path.join(folder, 'README.md'), 'w', encoding='utf-8', newline='\n').write(out)
    os.makedirs(os.path.dirname(rec), exist_ok=True)
    json.dump({'names': names, 'steps': [{'n': k, 'cmds': v} for k, v in recs.items()]}, open(rec, 'w', encoding='utf-8'), ensure_ascii=False)
    return jobs


def main():
    a = argparse.ArgumentParser()
    a.add_argument('labs', type=int, nargs='+')
    a.add_argument('--check', action='store_true', help='run only, write nothing')
    a.add_argument('--github', metavar='FILE', help='run the GitHub steps for real with GIT_USER_NAME and GIT_TOKEN of this .env file')
    a = a.parse_args()
    t0, real, owner = time.time(), bool(a.github), ''
    hub = '[url "/root/hub/"]'
    if real:
        env = dict(re.findall(r'^(\w+)=(.*?)\s*$', open(a.github, encoding='utf-8').read(), re.M))
        owner = env['GIT_USER_NAME']
        hub = f'[credential]\n\thelper = store\n[url "https://github.com/{owner}/"]'
    box = f'devtools-w04-{secrets.token_hex(3)}'
    w3.docker('run', '-dit', '--rm', '--name', box, '--hostname', 'devtools', '--privileged', w3.IMAGE)
    try:
        w3.docker('exec', box, 'timeout', '60', 'bash', '-c', 'until [ -f /etc/devtools/ssh/devtoolSSH ] && (echo > /dev/tcp/127.0.0.1/22) 2>/dev/null; do sleep 0.5; done')
        w3.docker('exec', '-i', box, 'bash', '-c', 'cat > /root/.gitconfig', stdin='[user]\n\tname = Somchai Student\n\temail = student@example.com\n[core]\n\tpager = cat\n' + hub + '\n\tinsteadOf = https://github.com/OWNER/\n')
        if real:
            w3.docker('exec', '-i', box, 'bash', '-c', 'umask 077; cat > /root/.git-credentials', stdin=f'https://{owner}:{env["GIT_TOKEN"]}@github.com\n')
        w3.docker('exec', box, 'git', 'init', '-q', '--bare', '-b', 'main', '/root/hub/digit-lab.git')
        jobs = []
        with concurrent.futures.ProcessPoolExecutor(min(8, os.cpu_count() or 4)) as pool:
            for n in range(1, max(a.labs) + 1):
                text = open(os.path.join(HERE, 'src', f'lab{n}.md'), encoding='utf-8').read()
                blocks = blocks_of(text)
                res, names = play(box, n, blocks, owner)
                print(f'LAB {n}: {len(blocks)} blocks, {len(res["cmds"])} commands, {time.time() - t0:.0f}s')
                if n in a.labs:
                    for i, b in enumerate(blocks):
                        print(f"--- {b['id']} {b['title']} {b['mark']}")
                        print(w3.shown([c for c in res['cmds'] if c['block'] == i]))
                    if not a.check:
                        jobs += write(n, text, blocks, res, names, real, pool)
            for j in jobs:
                j.result()
        print(f'{len(jobs)} GIFs, {time.time() - t0:.0f}s')
    finally:
        w3.docker('stop', '-t', '2', box)           # started with --rm: stopping removes it and its volume


if __name__ == '__main__':
    main()

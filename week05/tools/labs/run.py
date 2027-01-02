"""Run the DVC guides (Week 05: LAB 1-4, Week 06: LAB 5-9) for real and write README.md with the real results and GIFs.

python week05/tools/labs/run.py 1 2 3 4 5 6 7 8 9        (Docker, pip install pyte pillow, Windows fonts; about three minutes)
python week05/tools/labs/run.py 9 --check                  run only, write nothing (earlier LABs are replayed)

Source of a guide : week0<5|6>/tools/labs/src/lab<n>.md        Result : the folder in PLACE, README.md + images/lab<n>-*.gif
Typing over SSH, cleaning and drawing come from base.py (a copy of the Week 04 runner) and week03/tools/labs/run_lab.py. New here:

  two servers                 devtools, where everything is typed, and dev2 on the same network; both are thrown away at the end
  passwords                   typed when dev2 asks, and `yes` the first time SSH does not know dev2, as the reader does
  one pair for all LABs       LAB n starts from what LAB n-1 left; earlier LABs are replayed when they are not asked for

LAB 1 downloads starter/digit8-lab.tar.gz from main on GitHub. While it is not pushed yet, the copy of this folder is used and
the run says so; run again after the push. Commit dates are fixed, so the hashes stay the same every time.
"""
import argparse, concurrent.futures, os, re, secrets, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPOSITORY = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import base as w4  # noqa: E402

w3, REPO = w4.w3, '/workspace/digit8-lab/min'
PLACE = {1: ('week05', '00_LAB1'), 2: ('week05', '01_LAB2'), 3: ('week05', '02_LAB3'), 4: ('week05', '03_LAB4'),
         5: ('week06', '00_LAB5'), 6: ('week06', '01_LAB6'), 7: ('week06', '02_LAB7'), 8: ('week06', '03_LAB8'), 9: ('week06', '04_LAB9')}
STARTER = os.path.join(REPOSITORY, 'week05', 'starter', 'digit8-lab.tar.gz')
ASK = '''            except OSError: break
            plain=A.sub(b'',b)
            if plain.endswith(b'password: '): os.write(fd,b'passwd\\n')
            elif plain.endswith(b'(yes/no/[fingerprint])? '): os.write(fd,b'yes\\n')
'''
w4.DRIVER = w4.DRIVER.replace(repr(w4.REPO), repr(REPO)).replace('            except OSError: break\n', ASK, 1)
assert repr(REPO) in w4.DRIVER and "b'passwd" in w4.DRIVER
w4.FOLDER = {n: folder for n, (_, folder) in PLACE.items()}
w4.REPO = REPO
w4.START = {n: 1799028000 + 86400 * 7 * (n > 4) + 5400 * (n - 1) for n in PLACE}      # Mon 4 and Mon 11 Jan 2027

sys.stdout.reconfigure(encoding='utf-8')
# DVC draws progress bars and wipes most of them: the text in the guide is the screen when the command ends, without the
# progress lines that stay behind (the GIFs show everything)
clean = w3.clean
PROGRESS = re.compile(r'(Collecting|Fetching|Pushing|Building workspace index|Comparing indexes|Applying changes)( +\|.*)?$|\s*\d+% .*\|')


def seen(raw):
    lines = clean(raw)
    if '\x1b[A' in raw or re.search('[\u2800-\u28ff]', raw):
        scr = w3.pyte.Screen(w3.COLS, 200)
        w3.pyte.Stream(scr).feed(raw)
        lines = [re.sub(r'(password:) .*', r'\1', line.rstrip()) for line in scr.display[:scr.cursor.y + 1]]
    return [line for line in lines if not PROGRESS.match(line)]


w3.clean = seen
plain = w3.frame


def frame(buf, cur, rows, *text):
    """Consolas has no block characters in Pillow: paint the progress bar of DVC"""
    im = plain(buf, cur, rows, *text)
    d, top = w3.ImageDraw.Draw(im), max(0, cur[1] - rows + 1)
    for r in range(rows):
        for c, ch in buf.get(top + r, {}).items():
            if '\u2588' <= ch.data[:1] <= '\u258f':
                x, y = 11 + c * w3.CW, w3.BAR + 8 + r * w3.LH
                d.rectangle([x, y, x + w3.CW - 1, y + w3.LH - 1], fill='#0b1220')
                d.rectangle([x, y + 3, x + w3.CW - 1, y + w3.LH - 4], fill=w3.COL['default'])
    return im


w3.frame = frame
# the file as it is in this repository, when GitHub does not have it yet
CURL = '#!/bin/sh\ncase "$*" in *week05/starter/digit8-lab.tar.gz*) exec cat /root/digit8-lab.tar.gz;; *) exec /usr/bin/curl "$@";; esac\n'


def main():
    a = argparse.ArgumentParser()
    a.add_argument('labs', type=int, nargs='+')
    a.add_argument('--check', action='store_true', help='run only, write nothing')
    a = a.parse_args()
    t0, tag = time.time(), secrets.token_hex(3)
    net, box, store = f'devtools-w05-net-{tag}', f'devtools-w05-{tag}', f'devtools-w05-dev2-{tag}'
    started = []
    w3.docker('network', 'create', net)
    try:
        for name, host in ((box, 'devtools'), (store, 'dev2')):
            w3.docker('run', '-dit', '--rm', '--name', name, '--hostname', host, '--network', net, '--network-alias', host, w3.IMAGE)
            started.append(name)
        for name in started:
            w3.docker('exec', name, 'timeout', '60', 'bash', '-c', 'until [ -f /etc/devtools/ssh/devtoolSSH ] && (echo > /dev/tcp/127.0.0.1/22) 2>/dev/null; do sleep 0.5; done')
        w3.docker('exec', '-i', box, 'bash', '-c', 'cat > /root/.gitconfig', stdin='[user]\n\tname = Somchai Student\n\temail = student@example.com\n[core]\n\tpager = cat\n')
        url = 'https://github.com/Tuchsanai/MLOps/raw/main/week05/starter/digit8-lab.tar.gz'
        if subprocess.run(['docker', 'exec', box, '/usr/bin/curl', '-sfL', '-o', '/dev/null', url]).returncode:
            print('NOTE: digit8-lab.tar.gz is not on GitHub yet, using the copy in week05/starter')
            subprocess.run(['docker', 'cp', STARTER, box + ':/root/digit8-lab.tar.gz'], check=True, capture_output=True)
            w3.docker('exec', '-i', box, 'bash', '-c', 'cat > /usr/local/bin/curl && chmod +x /usr/local/bin/curl', stdin=CURL)
        jobs = []
        with concurrent.futures.ProcessPoolExecutor(min(8, os.cpu_count() or 4)) as pool:
            for n in range(1, max(a.labs) + 1):
                text = open(os.path.join(REPOSITORY, PLACE[n][0], 'tools', 'labs', 'src', f'lab{n}.md'), encoding='utf-8').read()
                blocks = w4.blocks_of(text)
                res, names = w4.play(box, n, blocks, '')
                print(f'LAB {n}: {len(blocks)} blocks, {len(res["cmds"])} commands, {time.time() - t0:.0f}s')
                if n in a.labs:
                    for i, b in enumerate(blocks):
                        print(f"--- {b['id']} {b['title']}")
                        print(w3.shown([c for c in res['cmds'] if c['block'] == i]))
                    if not a.check:
                        w4.WEEK = os.path.join(REPOSITORY, PLACE[n][0])
                        jobs += w4.write(n, text, blocks, res, names, False, pool)
            for j in jobs:
                j.result()
        print(f'{len(jobs)} GIFs, {time.time() - t0:.0f}s')
    finally:
        for name in started:
            w3.docker('stop', '-t', '2', name)      # started with --rm: stopping removes it and its volume
        w3.docker('network', 'rm', net)


if __name__ == '__main__':
    main()

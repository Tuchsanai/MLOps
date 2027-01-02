"""Draw the commit graphs of the LAB guides with the shapes of the slides (../slides/graph.py, release.py).

python week04/tools/labs/graphs.py            writes week04/0<n-1>_LAB<n>/images/lab<n>-graph<step>.png
Every hash is compared with the recordings in ../slides/rec first. Needs playwright and Chrome.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEEK = os.path.normpath(os.path.join(HERE, '..', '..'))
SLIDES = os.path.join(WEEK, 'tools', 'slides')
sys.dont_write_bytecode = True
sys.path.insert(0, SLIDES)
from art import HEAD, MAIN, NAVY, circle, code, group, path, rect, txt  # noqa: E402
from build import font_css  # noqa: E402
from graph import HISTORY, Branch, Commit, Head, arrow, graph  # noqa: E402
from release import GOLD, tag  # noqa: E402

W, R, FS = 1500, 38, 24
ORANGE, INK = '#e07b12', '#1f2d3d'
FOLDER = {1: '00_LAB1', 2: '01_LAB2', 3: '02_LAB3', 4: '03_LAB4'}
MESSAGE = {'6': 'Explain how to run', '7@lab': 'Add Khlong Toei', '8@lab': 'Explain postcodes file', '9@lab': 'Add Phaya Thai',
           '10@lab': 'Add postcode check', '11@lab': 'Add three more areas', '12@lab': 'Add Bang Na', '13@lab': 'Count areas in check',
           'W1': 'wip', 'W2': 'wip 2', 'W3': 'wip 3', 'U': 'Update', 'D': 'Start reading many letters', 'T': 'Add temp area',
           '14@lab': 'Keep dark ink only', '15@lab': 'Add Thung Kru', '16@lab': 'Add Bangkok Noi', '17@lab': 'Revert "Keep dark ink only"',
           '18@lab': 'Revert "Explain postcodes file"', '19@lab': 'Reapply "Keep dark ink only"', '20@lab': 'Drop only very light ink',
           '21@lab': 'Add Bang Kapi', 'F@lab': 'Fix name of Thung Khru', 'M@lab': "Merge branch 'fix-v1.0'", '22@lab': 'Add Bang Khun Thian'}


class Panel:
    """One state of the history. Commits stand on y=Y, their branches on y=TOP."""
    TOP, Y = 118, 226

    def __init__(self, title='', height=350):
        self.title, self.h, self.under, self.over, self.nodes = title, height, '', '', {}
        self.branches, self.head = [], None

    def line(self, names, x0, dx, y=None, short=None):
        for i, n in enumerate(names):
            c = Commit(n, x0+i*dx, y or self.Y, R, FS)
            self.nodes[n] = c
            self.over += txt(c.x, c.y+R+70, (short or {}).get(n, MESSAGE[n]), 25, fill=INK)
        return self

    def branch(self, name, at, where='top', w=None):
        c = self.nodes[at]
        w = w or max(130, 34+len(name)*17)
        x, y = (c.x, self.TOP) if where == 'top' else (c.x+R+70+w//2, c.y)
        self.branches.append(Branch(name, at, x, y, w, 52, 27))
        return self

    def at(self, name, side='left'):
        """HEAD on a branch, or straight above a commit (detached)."""
        b = next((b for b in self.branches if b.name == name), None)
        if b:
            d = b.w//2+52+66
            self.head = Head(name, b.x-d if side == 'left' else b.x+d, b.y, 132, 56, 32)
        else:
            self.head = Head(name, self.nodes[name].x, self.TOP, 132, 56, 32)
        return self

    def ring(self, name, color, text='', dy=0):
        c = self.nodes[name]
        self.over += circle(c.x, c.y, R+11, 'none', color, 6)
        if text:
            w = 30+len(text)*15
            y = self.TOP+dy
            self.over += rect(c.x-w/2, y-24, w, 48, '#ffe9ec' if color == HEAD else '#fff3c4', color, 3, 10)
            self.over += (txt if any(ord(ch) > 127 for ch in text) else code)(c.x, y+9, text, 26, fill=HEAD if color == HEAD else NAVY)
        return self

    def undo(self, a, b, text):
        """An arc over the nodes: a takes back what b did."""
        a, b = self.nodes[a], self.nodes[b]
        y, top = a.y-R-8, a.y-R-76
        self.over += path(f'M{a.x} {y}C{a.x-20} {top} {b.x+20} {top} {b.x+6} {y-12}', stroke=ORANGE, w=5, extra='stroke-dasharray="12 8"')
        self.over += path(f'M{b.x} {y+2}l-3 -24l20 9Z', ORANGE)
        m = (a.x+b.x)/2
        self.over += rect(m-len(text)*7-16, top+1, len(text)*14+32, 40, '#fff3e0', ORANGE, 2.5, 10) + txt(m, top+30, text, 24, fill='#8a4300')
        return self

    def note(self, x, y, text, color=INK, size=27, anchor='middle'):
        self.over += txt(x, y, text, size, fill=color, anchor=anchor)
        return self

    def release(self, name, at, dx, dy):
        c = self.nodes[at]
        self.over += tag(f'{name}-{at}', name, c, c.x+dx, c.y+dy, w=150, h=58, fs=29)
        return self

    def lost(self, names):
        xs = [self.nodes[n].x for n in names]
        live = max(n.x for n in self.nodes.values() if n.x < min(xs))
        for x, y, h in ((live+R+12, self.Y-R-12, 2*R+20), (min(xs)-150, self.Y+R+8.5, 72)):
            self.under += rect(x, y, W-20-x, h, '#ffffff', extra='opacity=".76"')
        return self

    def size(self):
        return self.h if self.title else self.h-46

    def svg(self, key):
        o = rect(3, 3, W-6, self.size()-6, '#ffffff', '#c9d6df', 3, 18)
        if not self.title:
            return o + group(self.drawing(key), 0, -46)
        return o + self.drawing(key)

    def drawing(self, key):
        o = ''
        if self.title:
            o += rect(3, 3, W-6, 52, '#e8f4f1', '#c9d6df', 3, 18) + txt(28, 38, self.title, 27, 1, NAVY, 'start')
        commits = list(self.nodes.values())
        if self.under:                      # all nodes and messages, a white veil over the lost ones, then the live pointers
            o += graph(key+'-all', commits, []) + self.over + self.under
            live = self.nodes[self.branches[0].target]
            return o + graph(key, [live], self.branches, self.head)
        return o + graph(key, commits, self.branches, self.head) + self.over


def pictures():
    P, out = Panel, {}
    p = P(height=500).line(['6', '7@lab', '8@lab', '9@lab'], 240, 330).branch('main', '9@lab').at('main').ring('6', '#e0a100', 'HEAD~3')
    p.over += rect(70, 408, 1010, 66, '#fff8e6', '#e0a100', 3, 12) + code(96, 451, 'Working Directory', 28, NAVY, anchor='start')
    p.over += txt(412, 451, 'ได้ไฟล์ของ commit 6 ส่วน HEAD และ main ไม่ย้าย', 28, fill=INK, anchor='start')
    p.over += arrow(240, 342, 240, 402, ORANGE, 8, 24)
    out['lab1-graph6'] = [p]
    out['lab2-graph2'] = [P('ก่อน · สาม commit ย่อย').line(['10@lab', 'W1', 'W2', 'W3'], 240, 330).branch('main', 'W3').at('main'),
                          P('หลัง · รวมเป็น commit เดียว').line(['10@lab', '11@lab'], 240, 330).branch('main', '11@lab').at('main')]
    out['lab2-graph3'] = [P('ก่อน · commit เดียวมีสองเรื่อง').line(['11@lab', 'U'], 240, 360).branch('main', 'U').at('main'),
                          P('หลัง · หนึ่ง commit ต่อหนึ่งเรื่อง').line(['11@lab', '12@lab', '13@lab'], 240, 360).branch('main', '13@lab').at('main')]
    out['lab2-graph4'] = [P('1 · หลัง git branch many-letters').line(['12@lab', '13@lab', 'D'], 200, 380).branch('main', 'D').branch('many-letters', 'D', 'right').at('main'),
                          P('2 · หลัง git reset --hard HEAD~1').line(['12@lab', '13@lab', 'D'], 200, 380).branch('main', '13@lab').branch('many-letters', 'D', 'right').at('main')]
    names = ['12@lab', '13@lab', 'T']
    out['lab2-graph5'] = [P('1 · ก่อน').line(names, 400, 380).branch('main', 'T').at('main'),
                          P('2 · หลัง git reset --hard HEAD~2 ถอยเกินไป').line(names, 400, 380).lost(['13@lab', 'T']).branch('main', '12@lab').at('main'),
                          P('3 · หลังกู้คืนด้วยรหัสจาก git reflog').line(names, 400, 380).lost(['T']).branch('main', '13@lab').at('main')]
    team = ['13@lab', '14@lab', '15@lab', '16@lab']
    out['lab3-graph3'] = [P(height=392).line(team, 210, 350).branch('main', '16@lab').at('main').ring('14@lab', HEAD, 'commit ที่ผิด')
                          .note(560, 366, 'มิน', NAVY).note(910, 366, 'มิน', NAVY).note(1260, 366, 'ก้อง', NAVY)]
    out['lab3-graph4'] = [P('1 · ทดสอบที่ commit 13').line(team, 210, 350).branch('main', '16@lab').at('13@lab').note(300, 128, 'อ่านผิด 6 ตัว', MAIN, 29, 'start'),
                          P('2 · ทดสอบที่ commit 14').line(team, 210, 350).branch('main', '16@lab').at('14@lab').note(650, 128, 'อ่านผิด 56 ตัว', HEAD, 29, 'start')]
    out['lab3-graph5'] = [P('1 · หลัง git reset --hard HEAD~3').line(team, 330, 330).branch('main', '13@lab').branch('origin/main', '16@lab').at('main')
                          .note(825, 128, 'ขาด 3 commit  GitHub จึงปฏิเสธ git push', HEAD, 27),
                          P('2 · หลัง git reset --hard origin/main').line(team, 250, 280).branch('main', '16@lab').branch('origin/main', '16@lab', 'right', 210).at('main')]
    out['lab3-graph6'] = [P('ก่อน').line(team[1:], 210, 350).branch('main', '16@lab').at('main').ring('14@lab', HEAD, 'commit ที่ผิด'),
                          P('หลัง · commit เดิมอยู่ครบ').line(team[1:]+['17@lab'], 140, 305).branch('main', '17@lab', 'right').at('main', 'right').undo('17@lab', '14@lab', 'ยกเลิกผล')]
    short = {'14@lab': 'ตัดหมึก < 14', '15@lab': 'Thung Kru', '16@lab': 'Bangkok Noi', '17@lab': 'Revert 14', '18@lab': 'Revert 8', '19@lab': 'Reapply', '20@lab': 'ตัดหมึก < 2'}
    p = P(height=360).line([f'{n}@lab' for n in range(14, 21)], 110, 184, short=short)
    out['lab3-graph8'] = [p.branch('main', '20@lab').at('main', 'right').undo('17@lab', '14@lab', 'ยกเลิก 14').undo('19@lab', '17@lab', 'ยกเลิก 17')]
    p = P(height=370).line(['6', '20@lab'], 240, 620)
    p.over += ''.join(circle(550+d, p.Y, 6, MAIN) for d in (-26, 0, 26)) + txt(550, p.Y+50, 'commit 7–19', 25, fill=INK)
    out['lab4-graph1'] = [p.branch('main', '20@lab', 'right').at('main', 'right').release('v0.1', '6', 120, -100).release('v1.0', '20@lab', 120, -100)]
    two = ['20@lab', '21@lab']
    out['lab4-graph4'] = [P(height=360).line(two, 560, 400).branch('main', '21@lab').at('main').release('v1.0', '20@lab', -150, -70)]
    out['lab4-graph5'] = [P(height=360).line(two, 560, 400).branch('main', '21@lab').at('20@lab').release('v1.0', '20@lab', -170, -50)]
    p = P(height=560).line(two, 400, 560).branch('main', '21@lab').release('v1.0', '20@lab', -160, -70)
    p.line(['F@lab'], 760, 0, 420)
    out['lab4-graph6'] = [p.branch('fix-v1.0', 'F@lab', 'right', 196).at('fix-v1.0', 'right').release('v1.0.1', 'F@lab', -170, 30)]
    p = P(height=560).line(['20@lab', '21@lab', 'M@lab', '22@lab'], 260, 335, short={'M@lab': 'Merge'}).branch('main', '22@lab').at('main').release('v1.0', '20@lab', -140, -80)
    p.line(['F@lab'], 625, 0, 420)
    out['lab4-graph7'] = [p.release('v1.0.1', 'F@lab', -180, 20)]
    return out


def check():
    names = {}
    for n in FOLDER:
        names |= json.load(open(os.path.join(SLIDES, 'rec', f'lab{n}.rec.json'), encoding='utf-8'))['names']
    wrong = {k: (HISTORY[k][0], names[m]) for k, m in MESSAGE.items() if HISTORY[k][0] != names[m]}
    assert not wrong, wrong


def main():
    from playwright.sync_api import sync_playwright
    check()
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        page = b.new_page(viewport={'width': W, 'height': 1300})
        for name, panels in pictures().items():
            y, body = 0, ''
            for i, x in enumerate(panels):
                body += group(x.svg(f'{name}-{i}'), 0, y)
                y += x.size()+14
            page.set_content(f'<style>{"".join(font_css())}body{{margin:0;background:#fff}}svg{{display:block}}</style><svg width="{W}" height="{y-14}" viewBox="0 0 {W} {y-14}" xmlns="http://www.w3.org/2000/svg">{body}</svg>')
            page.evaluate('document.fonts.ready')
            page.locator('svg').screenshot(path=os.path.join(WEEK, FOLDER[int(name[3])], 'images', name+'.png'))
        b.close()
    print(len(pictures()), 'graphs')


if __name__ == '__main__':
    main()

"""Week 02 LAB 4 and closing overview, pages 39–53."""
import kit as k
from kit import frame, out


def score(ref):
    """Use the percentage from the same run for the diagram and terminal."""
    return k.record(ref).out.split()[-1]


def accuracy(ref):
    return out(ref, lit=score(ref), big=True)


def introduce():
    k.opener(39, f'พลอยได้ {score("L4.7.1")} แล้ว ทำไมมินยังได้ {score("L4.4.9")}',
             prepare='ดาวน์โหลด `iris-starter.zip` จากคู่มือขั้นที่ 1 แล้วแตกไฟล์')
    k.concept(40, 'โปรเจกต์นี้ทายพันธุ์ดอก Iris', 'irisflower',
              'รุ่นแรกให้โมเดลดูแค่กลีบเลี้ยง (sepal) 2 ค่า', steps=1,
              points=[('`petals.csv`', 'ขนาดดอก Iris 30 ดอก'),
                      ('`iris.py`', 'โปรแกรมทายพันธุ์'),
                      ('`README.md`', 'จดผลการทดลอง')])


def windows():
    k.concept(43, 'เปิดสองหน้าต่าง เล่นเป็นสองคน', 'twowin',
              'ทั้งสองหน้าต่าง `ssh` เข้า devtools ก่อน เหมือนหน้า 7 แล้วใช้ repo เดียวกัน', steps='4, 6',
              points=[('หน้าต่างที่ 1', '**มิน** โฟลเดอร์ `min`'),
                      ('หน้าต่างที่ 2', '**พลอย** โฟลเดอร์ `ploy`')])


def trial(compare=False):
    """Keep the edit in place when Ploy tests the changed file."""
    # Both snippets are the same line. Omit the paper's line-number gutter.
    style = '''<style>
    .iris-trial{display:grid;grid-template-rows:306px 110px;align-content:center}
    .iris-trial .paper{width:94%}
    .iris-trial .source-line{padding:12px 16px}
    .iris-trial .source-line span{display:none}
    .iris-scores{display:flex;justify-content:center;align-items:center;gap:48px;
        font-size:26px;color:var(--muted);text-align:center}
    .iris-scores b{display:block;font:700 34px/1.4 var(--mono);color:var(--navy)}
    .iris-scores div:last-child b{color:var(--aqua)}
    .iris-scores svg{color:#bf5509;font-size:40px}
    </style>'''
    result = ''
    if compare:
        result = (f'<div class="iris-scores"><div>ก่อนแก้<b>{score("L4.6.7")}</b></div>'
                  f'{k.icon("right")}<div>หลังแก้<b>{score("L4.7.1")}</b></div></div>')
    return f'<div class="iris-trial">{style if not compare else ""}{k.iris_change()}{result}</div>'


def collaborate():
    # Use the same three column positions, including on the long clone page.
    width = 828
    baseline, original, improved = map(score, ('L4.4.9', 'L4.6.7', 'L4.7.1'))
    k.demo(44, 'มินโคลน รัน แล้วส่ง v2', '4–5', [
        frame('โคลน v1', 'L4.4.1 L4.4.3 L4.4.4 L4.4.5 L4.4.6',
              k.team(1, 1, 0, arrow='github>min', label='clone'),
              'เปลี่ยน `OWNER` เป็นชื่อบัญชีของคุณ ถ้าถาม Password ให้วาง **PAT**',
              out('L4.4.5', ['Cloning into', 'Receiving objects'], mint='Iris-demo')),
        frame('รัน', 'L4.4.9', k.team(1, 1, 0, scores=[baseline, '', '']),
              'โมเดลทายถูก **7 จาก 9 ดอก**', accuracy('L4.4.9')),
        frame('จดแล้วเก็บ', 'L4.5.0 L4.5.1 L4.5.2 L4.5.3',
              k.team(2, 1, 0, scores=[baseline, '', '']),
              'มินจดคะแนนลง `README.md` แล้วเก็บเป็น **v2** ในเครื่อง GitHub ยังเป็น **v1**',
              out('L4.5.3', mint='1 file changed')),
        frame('ส่ง v2', 'L4.5.4',
              k.team(2, 2, 0, scores=[baseline, baseline, ''], arrow='min>github', label='push'),
              'มินส่ง **v2** ขึ้น GitHub ตอนนี้ทั้งสองที่มีรุ่นเดียวกัน',
              out('L4.5.4', ['To https', 'main -> main'], mint='main -> main'))
    ], width=width, copy='step')
    # Keep the long commit on one line without shrinking every command.
    k.SLIDES[44].body += """<style>
[data-page="44"] .terminal{--cmd:22px!important}
[data-ref="L4.5.3"]{letter-spacing:-.65px}
</style>"""

    k.demo(45, 'พลอยโคลนแล้วลองแก้โค้ด', '6–7', [
        frame('โคลน v2', 'L4.6.0 L4.6.1 L4.6.2 L4.6.3 L4.6.4 L4.6.7',
              k.team(2, 2, 2, scores=[baseline, baseline, original], arrow='github>ploy', label='clone'),
              'พลอยได้ทั้ง v1 และ v2 รันได้คะแนนเท่ามิน', accuracy('L4.6.7')),
        frame('แก้หนึ่งบรรทัด', 'L4.7.0', trial(),
              '`sed` แก้บรรทัด `X =` ให้โมเดลดูครบทั้ง **4 ค่า**'),
        frame('รัน', 'L4.7.1', trial(compare=True),
              'คราวนี้ทายถูกครบทั้ง **9 ดอก**', accuracy('L4.7.1'))
    ], width=width, copy='step')

    k.demo(46, 'พลอยส่ง v3 แต่มินยังไม่รู้', 7, [
        frame('เก็บ v3', 'L4.7.2 L4.7.3 L4.7.4 L4.7.5',
              k.team(2, 2, 3, scores=[baseline, baseline, improved]),
              'เก็บทั้งโค้ดและคะแนนไว้ในรุ่นเดียวกัน',
              out('L4.7.5', lit='2 files changed')),
        frame('ส่ง', 'L4.7.6',
              k.team(2, 3, 3, scores=[baseline, improved, improved], arrow='ploy>github', label='push'),
              'นี่คือคำตอบของคำถามแรก มินกับพลอยใช้โค้ด **คนละรุ่น**',
              out('L4.7.6', ['To https', 'main -> main'], mint='main -> main'))
    ], width=width)


def fetched(focus):
    """Attach the sample's captions to the corresponding v2 and v3 nodes."""
    art = k.history(3, 2, 3, focus=focus)
    if focus == 3:
        detail = (k._text(338, 390, 'รุ่นที่ใช้อยู่', 27, 'orange')
                  + k._text(566, 390, 'รุ่นที่เพิ่งรับมา', 27, 'green'))
    else:
        detail = ('<path d="M338 325v30" stroke="#bf5509" stroke-width="4"/>'
                  '<use href="#file-icon" x="259" y="371" color="#ac500e" fill="#ffedd8"/>'
                  + k._text(360, 396, 'iris.py', 28, 'mono orange')
                  + k._text(338, 456, score('L4.8.4'), 38, 'mono green'))
    return art.replace('</svg>', detail + '</svg>')


def tested(main, ref):
    """Both trial and merged runs use v3. Put the score under HEAD at v3."""
    art = k.history(3, main, 3, head=3)
    return art.replace('</svg>', k._text(566, 457, score(ref), 38, 'mono green') + '</svg>')


def receive():
    k.demo(47, 'เครื่องมินยังไม่รู้ว่ามี v3', 8, [
        frame('ถาม Git', 'extra.0.0', k.history(2, 2, 2, hub=3),
              'Git เทียบกับที่เครื่องรู้ล่าสุด ไม่ได้ถาม GitHub ใหม่',
              out('extra.0.0', [0, 1, 3], lit='up to date', mint='origin/main')),
        frame('รู้จักสองป้าย', '', k.history(2, 2, 2, hub=3, focus='labels'),
              '`main` คือป้ายรุ่นของมิน `origin/main` คือป้ายรุ่นบน GitHub ที่เครื่องมินรู้ล่าสุด')
    ])

    received = k.record('L4.8.1').out.split('..')[-1].split()[0]
    k.demo(48, 'หลัง git fetch คะแนนของมินจะเปลี่ยนไหม', 8, [
        frame('รับประวัติใหม่', 'L4.8.1', fetched(3),
              '`git fetch` รับประวัติของ v3 มาที่เครื่องมิน แต่ **ไฟล์ในโฟลเดอร์ยังเป็น v2**',
              out('L4.8.1', ['From https', 'origin/main'], lit=received, mint='origin/main')),
        frame('เทียบรุ่น', 'L4.8.2', k.history(3, 2, 3, focus='gap', caption='ตามหลัง 1 รุ่น (1 commit)'),
              'คำว่า **behind** บอกว่า `main` ของมินตามหลัง `origin/main` อยู่ **1 รุ่น**',
              out('L4.8.2', [0, 1, 4], lit=['behind', '1 commit'], mint='origin/main')),
        frame('รันโปรแกรมอีกครั้ง', 'L4.8.4', fetched(2),
              f'มินยังได้ **{score("L4.8.4")}** เพราะ `git fetch` ยังไม่ได้เปลี่ยนไฟล์ **iris.py** จาก v2 เป็น v3',
              accuracy('L4.8.4'))
    ])

    k.demo(49, 'ลองงานของพลอยก่อน แล้วค่อยรวม', '9–10', [
        frame('เปิดดูชั่วคราว', 'L4.9.0', k.history(3, 2, 3, head=3),
              '`git switch --detach` เปิดรุ่นอื่นดูชั่วคราว `HEAD` คือรุ่นที่เปิดอยู่ `main` ยังอยู่ที่ v2',
              out('L4.9.0', lit='HEAD', mint=received)),
        frame('ลองรัน', 'L4.9.2', tested(2, 'L4.9.2'),
              'ได้คะแนนตรงกับที่พลอยจดไว้ จึงรวมได้', accuracy('L4.9.2')),
        frame('กลับมา', 'L4.10.0', k.history(3, 2, 3, head=2),
              '`git switch main` กลับมาที่ v2 ของมินก่อนรวม',
              out('L4.10.0', 'Switched to branch', lit='main')),
        frame('รวม', 'L4.10.1 L4.10.4', tested(3, 'L4.10.4'),
              f'**Fast-forward** คือป้าย `main` เลื่อนมาที่ v3 มินได้ **{score("L4.10.4")}** เท่าพลอยแล้ว',
              [out('L4.10.1', 'Fast-forward', mint='Fast-forward'), accuracy('L4.10.4')])
    ])

    k.demo(50, 'รอบต่อไปใช้ git pull คำสั่งเดียว', '11–13', [
        frame('พลอยส่ง v4', 'L4.11.1 L4.11.2 L4.11.3 L4.11.4',
              k.team(3, 4, 4, arrow='ploy>github', label='push'),
              'พลอยจดเพิ่มว่าแบ่งข้อมูลสอน **21 ดอก** สอบ **9 ดอก**',
              out('L4.11.4', ['To https', 'main -> main'], mint='main -> main')),
        frame('มินรับ', 'L4.12.1 L4.12.2',
              k.history(4, 4, 4, hub=4, caption='README.md เพิ่ม 1 บรรทัด'),
              'ป้ายทั้งสองเลื่อนมาที่ v4 ไฟล์เปลี่ยนทันที',
              [out('L4.12.1', 'working tree clean', mint='working tree clean'),
               out('L4.12.2', ['Fast-forward', 'README.md'], lit='README.md')]),
        frame('ตรวจผลสุดท้าย', 'L4.13.1 L4.13.3',
              k.history(4, 4, 4, hub=4, score=score('L4.13.1')),
              f'โค้ดล่าสุดยังได้ **{score("L4.13.1")}** และไม่มีงานค้าง พร้อมส่งงาน',
              [accuracy('L4.13.1'), out('L4.13.3', 'working tree clean', mint='working tree clean')])
    ], width=828)


def finish():
    k.concept(51, 'git pull คือ git fetch ต่อด้วย git merge', k.pull_equation(),
              'ก่อน pull ดูด้วย `git status` ว่าไม่มีงานค้าง', steps=12)
    k.ready(52, 'ให้มินลองงานของพลอยก่อนรวม แล้วรับรุ่นถัดไปด้วย `git pull`',
            'โฟลเดอร์ `iris-starter` และ PowerShell สองหน้าต่างที่เข้า devtools แล้ว',
            ['รู้จัก 3 ไฟล์', 'อัปโหลด v1', 'คัดลอก HTTPS', 'มินโคลน v1', 'มินส่ง v2',
             'พลอยโคลน v2', 'พลอยส่ง v3', 'มินรับประวัติ', 'ลอง v3', 'รวมเข้า main',
             'พลอยส่ง v4', 'มินรับด้วย pull', 'ตรวจผล'],
            'เก็บภาพหน้าต่างมิน 4 ช่วง · **หลัง fetch** · **ตอนลอง v3** · **หลัง merge** · **หลัง pull**',
            starts=(4, 6, 8, 11, 13))
    # Steps 2 and 3 share one screen sequence. The HTTPS step starts at Code.
    ready = k.SLIDES[52].body
    k.SLIDES[52].body = lambda: ready().replace('data-lm="3"', 'data-lm="3" data-beat="5"')
    k.summary()


def add():
    introduce()
    windows()
    collaborate()
    receive()
    finish()

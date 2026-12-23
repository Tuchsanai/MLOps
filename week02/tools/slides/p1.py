"""Week 02 opening and LAB 1, pages 1–17."""
import re

import kit as k
from kit import frame, out


def opening():
    k.cover('06048208 MLOps · Week 02 (Git สัปดาห์ที่ 1 จาก 3)',
            'Git และ GitHub\nสำหรับงาน ML',
            'จากการเก็บประวัติโค้ดในเครื่อง\nสู่การส่งงานให้ทีมบน GitHub',
            'ผศ. ดร.ทัศนัย พลอยสุวรรณ',
            'คณะเทคโนโลยีสารสนเทศ\nสถาบันเทคโนโลยีพระจอมเกล้าเจ้าคุณทหารลาดกระบัง (KMITL)')

    k.concept(2, 'โปรเจกต์เดียวกัน ทำไมได้คะแนนไม่เท่ากัน', 'hook',
              'พลอยได้ **100.0%** มินได้ **77.8%** เก็บคำถามนี้ไว้ก่อน จะได้คำตอบใน LAB 4',
              alt='มินได้ 77.8% พลอยได้ 100.0%')
    k.concept(3, 'ไฟล์ไหนคือรุ่นที่ใช้จริง', 'files',
              'Git ช่วยจำสามเรื่องนี้ให้ โดยใช้ชื่อไฟล์เดิม',
              lead='ชื่อไฟล์บอกไม่ได้ว่า', points=['รุ่นไหนใหม่กว่า', 'ใครแก้', 'แก้อะไร'])
    k.concept(4, 'Git อยู่ในเครื่องเรา GitHub อยู่บนเว็บ', 'githome',
              'LAB 1 ใช้ **Git** อย่างเดียว ตั้งแต่ LAB 2 ใช้ทั้งสองอย่าง',
              points=[('Git', 'เก็บประวัติในเครื่อง ใช้ได้แม้ไม่มีเน็ต'), ('GitHub', 'ที่กลางไว้ส่งงานให้ทีม')])
    k.command_list(5, 'คำสั่ง Git ทั้งบทมีเท่านี้ คลิกเพื่อไปหน้านั้น', [
        ('บันทึกในเครื่อง', [
            (7, 'git config', 'ตั้งชื่อผู้เขียน'),
            (8, 'git init', 'เริ่มเก็บประวัติ'),
            (12, 'git status', 'ดูว่าไฟล์อยู่ตรงไหน'),
            (13, 'git add', 'เลือกไฟล์'),
            (13, 'git commit', 'บันทึกเป็นรุ่น'),
            (16, 'git log', 'ดูประวัติ')]),
        ('รับลงมา', [
            (25, 'git clone', 'คัดลอก repo ลงเครื่อง'),
            (26, 'git remote set-url', 'แก้ที่อยู่ปลายทาง')]),
        ('ส่งขึ้นไป', [
            (32, 'git branch -M', 'เปลี่ยนชื่อ branch'),
            (34, '.gitignore', 'กันไฟล์ไม่ให้ส่ง'),
            (36, 'git remote add', 'จดที่อยู่ปลายทาง'),
            (36, 'git push', 'ส่งขึ้น GitHub')]),
        ('ทำงานกับเพื่อน', [
            (48, 'git fetch', 'รับมาดูก่อน'),
            (49, 'git switch --detach', 'เปิดลองชั่วคราว'),
            (49, 'git merge', 'รวมเข้าของเรา'),
            (50, 'git pull', 'รับและรวมทีเดียว')]),
    ], 'ไม่ต้องจำตอนนี้ ใช้หน้านี้เป็นที่กลับมาหาคำสั่ง')
    # Resolve the page links at build time, after all available LABs are registered.
    catalog = k.SLIDES[5].body
    k.SLIDES[5].body = lambda: catalog().replace(
        '<em>', '<em style="font:26px/40px var(--sans);margin-block:-3px">')


def setup_author():
    """Keep the original illustration and the highlighted main label."""
    svg = re.sub(r'aria-label="[^"]+"', 'aria-label="ตั้งชื่อ อีเมล และ branch เริ่มต้น"', k.setup(3))
    return re.sub(r'โปรเจกต์ใหม่[^<]+', 'เส้นงาน (branch) แรกของทุกโปรเจกต์จะชื่อ ', svg)


ECHO_STYLE = """
<style>
.echo-demo{display:grid;grid-template-rows:206px 1fr;gap:24px;padding:22px 26px}
.echo-demo .paper{width:100%;height:100%;padding-bottom:0}
.echo-demo .filename{padding:8px 20px;margin-bottom:10px}
.echo-empty{display:flex;align-items:center;justify-content:center;gap:12px;
    border:3px dashed #9db5c5;border-radius:12px;color:var(--muted);font-size:30px}
.echo-demo table{width:100%;border-spacing:0;text-align:left;font-size:25px;
    border-radius:12px;overflow:hidden;box-shadow:0 0 0 2px #dbe5eb}
.echo-demo :is(th,td){padding:5px 18px;white-space:nowrap}
.echo-demo th{background:var(--navy);color:white;font-size:24px}
.echo-demo td:first-child{width:55%;font-weight:700}
.echo-demo tbody tr:nth-child(odd){background:#f0f6fb}
.echo-demo tbody tr+tr td{border-top:1px solid #dbe5eb}
.echo-demo .focus td{background:#fff1d6;font-weight:700}
.echo-demo .focus td:first-child{box-shadow:inset 6px 0 #dc691c}
.echo-demo code b{color:#ad4017}
.score-file{display:flex;flex-direction:column;align-items:center;padding-top:58px;gap:28px}
.score-file .written{width:100%}
.score-file .paper{width:92%}
.score-file .source-line{padding-block:12px}
.score-file .previous{display:flex;align-items:center;justify-content:space-evenly;
    width:92%;padding:12px 0;border-radius:12px;background:#fff0e9;color:#8a4029}
.score-file del{white-space:pre;font:26px/1.5 var(--mono);text-decoration-thickness:2px}
[data-page="10"] .active .quote{color:var(--terminal);background:var(--lit);
    border-radius:4px;box-shadow:0 3px var(--sun)}
.slide:is([data-page="10"],[data-page="12"],[data-page="15"]) .lines code[data-ref]{
    padding-left:0;text-indent:0}
</style>
"""


def echo_demo(beat):
    if beat == 1:
        paper = '<div class="echo-empty">ยังไม่มี <code>train.py</code></div>'
    else:
        refs = ('L1.6.1', 'L1.6.2')[:beat-1]
        paper = k.written(*refs, highlight=beat != 4, size=32)

    rows = ''
    for i, meaning in enumerate(('แสดงบนจอ', 'สร้างใหม่หรือเขียนทับ', 'ต่อท้าย'), 1):
        pattern = "echo 'ข้อความ'"
        if i > 1:
            operator = k.cmd(f'L1.6.{i-1}').split()[-2]
            pattern += f' <b>{k.esc(operator)}</b> ไฟล์'
        focus = ' class="focus"' if beat == i else ''
        rows += f'<tr{focus}><td><code>{pattern}</code></td><td>{meaning}</td></tr>'
    return (f'<div class="echo-demo">{paper}<table>'
            '<thead><tr><th>รูปแบบคำสั่ง</th><th>ความหมาย</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


def score_file(beat):
    refs = ('L1.6.4', 'L1.6.5')[:beat]
    paper = k.written(*refs, highlight=beat != 3, size=31)
    previous = ''
    if beat == 1:
        old = k.esc(k.record('L1.6.3').out)
        previous = f'<div class="previous"><b>สองบรรทัดที่ถูกเขียนทับ</b><del>{old}</del></div>'
    return f'<div class="score-file">{paper}{previous}</div>'


def teach_echo():
    path = '/workspace/git-local'
    k.demo(9, 'echo พิมพ์ข้อความ ขึ้นจอหรือลงไฟล์ก็ได้', 6, [
        frame('ขึ้นจอ', 'L1.6.0', echo_demo(1),
              "`echo` แสดงข้อความที่อยู่ในเครื่องหมาย `'` ออกมาบนจอ ยังไม่มีไฟล์เกิดขึ้น",
              out('L1.6.0', big=True)),
        frame('ลงไฟล์', 'L1.6.1', echo_demo(2),
              '`>` ส่งข้อความลงไฟล์แทนจอ ถ้ามีไฟล์อยู่แล้วจะ**เขียนทับ**ทั้งไฟล์'),
        frame('ต่อท้าย', 'L1.6.2', echo_demo(3),
              '`>>` เพิ่มต่อท้าย บรรทัดเดิมยังอยู่'),
        frame('เปิดดู', 'L1.6.3', echo_demo(4),
              '`cat` แสดงเนื้อหาในไฟล์ออกมาบนจอ', out('L1.6.3'))
    ], bar=path)
    k.SLIDES[9].body += ECHO_STYLE

    k.demo(10, 'หลายบรรทัดก็ใช้ echo คำสั่งเดียว', 6, [
        frame('เขียนทับ', 'L1.6.4', score_file(1),
              "เปิดด้วย `'` พิมพ์กี่บรรทัดก็ได้ จอจะขึ้น `>` รอเอง จนกว่าจะปิดด้วย `'` "),
        frame('ต่อท้าย', 'L1.6.5', score_file(2),
              '`>>` เก็บสองบรรทัดแรกไว้ แล้วเพิ่มอีกสองบรรทัด'),
        frame('รัน', 'L1.6.6', score_file(3),
              '`python` รันโค้ดในไฟล์ ได้ค่าเฉลี่ย **90.0**', out('L1.6.6', lit='90.0', big=True))
    ], bar=path)
    # Mark only the visible delimiters. The clipboard reads the original data-cmd.
    for ref in ('L1.6.4', 'L1.6.5'):
        command = k.cmd(ref)
        marked = k._mark(command, quote="'")
        k.SLIDES[10].body = k.SLIDES[10].body.replace(
            f'>{k.esc(command)}</code>', f'>{marked}</code>')


def prepare():
    k.opener(6, 'เก็บงาน 5 รุ่น โดยใช้ชื่อไฟล์เดิม',
             prepare='devtools จาก Week 01 และ PowerShell หนึ่งหน้าต่าง')
    k.demo(7, 'เตรียมเครื่องก่อนใช้ Git ครั้งแรก', '1–3', [
        frame('เข้า devtools', 'L1.1.ssh', k.setup(1),
              'เมื่อ SSH ถามรหัสผ่าน ให้พิมพ์รหัสของ **devtools** แล้วกด Enter แม้จอจะไม่แสดงตัวอักษร'),
        frame('เข้าโฟลเดอร์งาน', 'L1.2.0', k.setup(2),
              'เมื่อล็อกอินแล้ว ให้พิมพ์ `cd /workspace` ในหน้าต่างเดิมเพื่อเข้าโฟลเดอร์งาน'),
        frame('ตั้งค่า Git ครั้งเดียว', 'L1.3.0 L1.3.1 L1.3.2', setup_author(),
              'เปลี่ยนข้อความในเครื่องหมายคำพูดเป็น **ชื่อและอีเมลของคุณ** ก่อนรันคำสั่ง')
    ], width=828, copy='step')

    k.demo(8, 'เริ่มโปรเจกต์ใหม่ชื่อ git-local', 4, [
        frame('สร้างโฟลเดอร์', 'L1.4.0', k.folder('git-local'),
              '`mkdir` สร้างโฟลเดอร์ `cd` เข้าไปข้างใน หนึ่งโปรเจกต์ใช้หนึ่งโฟลเดอร์'),
        frame('ให้ Git เริ่มจำ', 'L1.4.2', k.folder('git-local', True),
              '`git init` เตรียมโฟลเดอร์ให้ Git ใช้ ไฟล์จะยังไม่ถูกเก็บ จนกว่าเราจะสั่ง',
              out('L1.4.2', mint='.git/')),
        frame('ดูของที่ซ่อนอยู่', 'L1.4.3', k.folder('git-local', True, True),
              '`ls -la` แสดงทุกอย่างรวมของที่ซ่อน `.git` คือที่เก็บทุกรุ่น ห้ามลบ',
              out('L1.4.3', lit='.git'))
    ], bar='devtools')

    teach_echo()

    k.concept(11, 'เก็บงานหนึ่งรุ่น เหมือนถ่ายรูปเก็บเข้าอัลบั้ม', k.studio(),
              'เลือกไฟล์ขึ้นเวทีด้วย `git add` แล้วถ่ายเก็บด้วย `git commit`', steps=5)


def save():
    path = '/workspace/git-local'
    first, second = (k.record(f'L1.{n}.2').out.split(']')[0].split()[-1] for n in (8, 9))
    sheets = [k.written(f'L1.7.{i}', highlight=False, size=25) for i in range(3)]
    k.demo(12, 'สร้าง 3 ไฟล์จริงของโปรเจกต์ (ทับไฟล์ที่ฝึก)', 7, [
        frame('train.py', 'L1.7.0', k.papers(*sheets[:1]),
              'ใช้ `>` จึง**เขียนทับ**ไฟล์ที่ฝึกไว้'),
        frame('config.py', 'L1.7.1', k.papers(*sheets[:2]),
              'ไฟล์ใหม่ เก็บค่าที่ใช้ตั้งโมเดล'),
        frame('README.md', 'L1.7.2', k.papers(*sheets),
              'ไฟล์ใหม่ บอกว่าโปรเจกต์นี้ทำอะไร'),
        frame('ถาม Git', 'L1.7.4', k.areas(),
              '**Untracked** แปลว่า Git เห็นไฟล์แล้ว แต่ยังไม่เคยเก็บ',
              out('L1.7.4', [4, 6, 7, 8], lit='Untracked files'))
    ], bar=path)

    k.SLIDES[12].body += """<style>
.papers:has([data-written="L1.7.0"]){display:grid;grid-template-rows:repeat(3,1fr);
    grid-template-columns:100%;padding-block:32px;gap:16px}
.papers [data-written^="L1.7."]:last-child .filename{background:#d9f4ea;color:#06685f}
</style>"""

    k.demo(13, 'บันทึก train.py เป็นรุ่นที่ 1', 8, [
        frame('เลือกไฟล์', 'L1.8.0', k.areas('train.py'),
              'เลือกไฟล์เดียวก่อน ไฟล์ยังอยู่ในโฟลเดอร์งานเหมือนเดิม'),
        frame('ตรวจก่อนเก็บ', 'L1.8.1', k.areas('train.py', check=True),
              '**Changes to be committed** คือไฟล์ที่จะเข้ารุ่นนี้',
              out('L1.8.1', ['Changes to be committed', 'new file:'], lit='Changes to be committed', mint='train.py')),
        frame('เก็บเป็นรุ่น', 'L1.8.2', k.areas(version=1, commit=first),
              'หนึ่งรุ่นเรียกว่า 1 **commit** ข้อความหลัง `-m` บอกว่ารุ่นนี้ทำอะไร',
              out('L1.8.2', lit=first, mint='train.py'))
    ], bar=path)

    k.demo(14, 'รุ่นที่ 2 เก็บไฟล์ที่เหลือพร้อมกัน', 9, [
        frame('เลือกที่เหลือ', 'L1.9.0', k.areas(['config.py', 'README.md'], 1),
              '**จุด** หมายถึงทุกไฟล์ในโฟลเดอร์นี้ที่ยังไม่ได้เก็บ'),
        frame('เก็บเป็นรุ่น', 'L1.9.2', k.areas(version=2, commit=second),
              'ตอนนี้เก็บครบ **3 ไฟล์** ใน **2 รุ่น**',
              out('L1.9.2', lit=second, mint=['README.md', 'config.py']))
    ], bar=path)

    rounds = []
    for n, name, file, line, say in [
        (10, 'รุ่นที่ 3 เพิ่มวิธีรัน', ('L1.7.2', 'L1.10.0'), 'Run python train.py',
         'แก้แล้วต้อง `git add` ใหม่ทุกครั้ง ก่อน `git commit`'),
        (11, 'รุ่นที่ 4 โหลดข้อมูล', ('L1.7.0', 'L1.11.0'), '(150, 4)',
         'รันให้ผ่านก่อน แล้วค่อยเก็บ (150, 4) คือดอกไม้ 150 ดอก ดอกละ 4 ค่า'),
        (12, 'รุ่นที่ 5 ฝึกโมเดล', ('L1.7.0', 'L1.11.0', 'L1.12.0'), '3',
         'ชื่อ `train.py` ชื่อเดียว แต่ย้อนดูได้ทุกรุ่น')
    ]:
        commands = [f'L1.{n}.{i}' for i in range(4)]
        sheet = k.written(*file, size=32 if n == 10 else 23)
        rounds.append(frame(name, commands, sheet, say, out(commands[1], lit=line)))
    k.demo(15, 'รุ่นที่ 3–5 แก้ ตรวจ แล้วเก็บ ทำซ้ำแบบเดิม', '10–12', rounds, bar=path, rounds=True, width=804)
    k.SLIDES[15].body += """<style>
.art>.written[data-written^="L1.7."] .paper{width:96%;height:94%;padding-bottom:0}
.art>.written[data-written^="L1.7."] .source-line{gap:12px;padding:4px 10px}
.art>.written[data-written^="L1.7."] .source-line span{width:30px}
.written[data-written*="L1.12.0"] .source-line{line-height:1.28}
</style>"""

    k.demo(16, 'ดูทุกรุ่นด้วย git log', 13, [
        frame('ตรวจว่าไม่มีงานค้าง', 'L1.13.2', k.areas(version=5),
              '**working tree clean** คือทุกอย่างเก็บแล้ว',
              out('L1.13.2', mint='working tree clean')),
        frame('ดูประวัติ', 'L1.13.3', k.versions(['เริ่มเขียน\ntrain.py', 'เพิ่มอีก\n2 ไฟล์', 'เพิ่ม\nวิธีรัน', 'โหลด\nข้อมูล', 'ฝึก\nโมเดล']),
              'บรรทัดบนสุดคือรุ่นล่าสุด รหัสข้างหน้าของแต่ละคนจะไม่เหมือนกัน',
              out('L1.13.3', dim='HEAD', lit=[s.split()[0] for s in k.record('L1.13.3').out.splitlines()]))
    ], bar=path)

    k.ready(17, 'เก็บงาน 5 รุ่นบน branch `main` โดยใช้ชื่อไฟล์เดิม',
            'เปิด devtools จาก Week 01 และ PowerShell หนึ่งหน้าต่าง',
            ['เข้า devtools', 'เข้าโฟลเดอร์งาน', 'ตั้งค่า Git', 'เริ่มโปรเจกต์', 'รู้จัก 3 พื้นที่', 'ฝึกเขียนไฟล์',
             'สร้าง 3 ไฟล์', 'รุ่น 1 เก็บโค้ด', 'รุ่น 2 เก็บที่เหลือ', 'รุ่น 3 เพิ่มวิธีรัน',
             'รุ่น 4 โหลดข้อมูล', 'รุ่น 5 ฝึกโมเดล', 'ตรวจประวัติ'],
            'ตรวจด้วย `git log --oneline` ให้เห็น 5 รุ่นบน `main` และ `git status` ขึ้น **working tree clean**',
            image='studio-t', starts=(4, 5, 8, 13))


def add():
    opening()
    prepare()
    save()

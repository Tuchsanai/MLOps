"""Week 02 · LAB 3, pages 28–38."""
import kit as k
from kit import frame, out


PROJECT = 'iris-remote-lab'
PATH = '/workspace/' + PROJECT


# Scoped to this lab. Keep long commands intact in the clipboard and let the
# terminal measure the rendered lines, including the long echo and remote URL.
STYLE = """
<style>
[data-page="28"]::after{content:"";position:absolute;inset:auto 0 0;height:84px;
    background:linear-gradient(transparent,#061529aa);pointer-events:none}
[data-page="29"] .artwork{overflow:hidden}
[data-page="29"] .artwork .photo{transform:scale(1.06)}
[data-page="36"] .art .photo{height:376px;object-fit:cover;transform:translateY(-24px)}
[data-page="32"] .terminal{--cmd:22px!important}
.local-files{display:grid;place-content:center;grid-template-columns:78%}
.local-files b{font-size:31px;color:var(--navy);margin-bottom:12px}
.local-files p{display:flex;align-items:center;gap:20px;padding:15px 12px;
    border-top:2px solid #dce7ed;font-size:30px}
.local-files svg{width:32px;height:36px;color:#375b85}
.ignore-rules{display:flex;justify-content:center;padding:66px 0}
[data-page="36"] .terminal{--cmd:25px!important}
[data-ref="L3.6.0"],[data-ref="L3.10.0"]{text-wrap:balance}
[data-src="L3.3.3"]{text-wrap:balance}
.term[data-src="L3.9.1"],.term[data-src="L3.10.1"]{font-size:21px}
.term[data-src="L3.10.1"]{tab-size:2}
.lab3-check{display:grid;grid-template-rows:48px 264px 86px;align-content:space-evenly;
    place-items:center;color:var(--navy)}
.lab3-check b{font-size:30px}
.lab3-check .photo{width:680px;height:var(--shot-height);object-fit:cover;object-position:bottom}
.lab3-check>svg{border:3px solid #dc691c;border-radius:14px}
</style>
"""


def author():
    # The LAB 1 illustration, scoped to the local repository in this lab.
    return k._svg('ตั้งชื่อและอีเมลผู้เขียนเฉพาะโปรเจกต์นี้',
                  k._text(310, 64, 'ใช้ชื่อและอีเมลของคุณ', 31)
                  + '<image href="@img:author@" x="22" y="82" width="576" height="324"/>'
                  + k._text(310, 463, PROJECT, 29, 'mono green'), 620)


def prepare():
    k.opener(28, 'ส่ง 3 รุ่นขึ้นไป โดยไม่ส่งไฟล์ลับ',
             prepare='PAT ที่มีสิทธิ์เขียน (แบบ repo จาก LAB 2 ใช้ได้)')
    k.SLIDES[28].body += STYLE
    k.concept(29, 'คราวนี้เริ่มจากเครื่องเรา', 'start2',
              'LAB 2 **รับงานลงมา** ส่วน LAB 3 **ส่งงานขึ้นไป**',
              alt='LAB 2 ใช้ clone รับงานจาก GitHub ส่วน LAB 3 ใช้ push ส่งงานจากเครื่องเรา')
    k.demo(31, 'เริ่มโปรเจกต์ใหม่ในเครื่อง', '2–4', [
        frame('สร้างและเริ่ม', 'L3.2.ssh L3.3.0 L3.3.1 L3.3.3', k.folder(PROJECT, init=True),
              'เหมือน LAB 1 เปลี่ยนแค่ชื่อโฟลเดอร์', out('L3.3.3', mint='.git/')),
        frame('ชื่อเฉพาะโปรเจกต์', 'L3.4.0 L3.4.1', author(),
              'ไม่มี `--global` คือตั้งเฉพาะโปรเจกต์นี้ ถ้าใช้ชื่อเดิมจาก LAB 1 ข้ามได้')
    ], width=828, copy='step')


def local_files(names):
    """Files on disk before Git has been asked for their status."""
    rows = ''
    for name in names:
        icon = ('<svg viewBox="0 0 32 32"><path d="M2 6h11l4 4h13v17H2Z" '
                'fill="#ffcf83" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>'
                if name.endswith('/') else
                '<svg viewBox="-2 -2 28 36"><use href="#file-icon" fill="#e5f1f9"/></svg>')
        rows += f'<p>{icon}<code>{k.esc(name)}</code></p>'
    return f'<div class="local-files"><b>ไฟล์และโฟลเดอร์ที่เพิ่งสร้าง</b>{rows}</div>'


def save():
    first, second, third = (k.record(ref).out.split(']')[0].split()[-1]
                            for ref in ('L3.5.2', 'L3.6.2', 'L3.9.1'))
    files = ('README.md', 'iris.py')
    branch = k.branch().replace('สาขา', ' branch').replace('ยังเป็นรุ่นเดิม', 'ยังเป็นรุ่นเดิม (commit เดิม)')
    k.demo(32, 'เก็บสองรุ่นแรก', '5–6', [
        frame('รุ่นที่ 1', 'L3.5.0 L3.5.1 L3.5.2', k.areas(version=1, files=files[:1], commit=first),
              'เขียน เลือก เก็บ เหมือน LAB 1',
              out('L3.5.2', lit=first, mint='README.md')),
        frame('ชื่อ branch', 'L3.5.4', branch,
              'Git เรียกเส้นงานว่า **branch** ถ้าของเราขึ้น `main` อยู่แล้ว คำสั่งนี้ไม่เปลี่ยนอะไร'),
        frame('รุ่นที่ 2', 'L3.6.0 L3.6.1 L3.6.2', k.areas(version=2, files=files, commit=second),
              'โปรแกรมเล็ก ๆ นับกลีบดอกที่ยาวน้อยกว่า 2',
              out('L3.6.2', lit=second, mint='iris.py'))
    ], bar=PATH)

    local = tuple(line.split()[1] for line in k.record('L3.7.6').out.splitlines())
    k.demo(33, 'บางไฟล์ไม่ควรขึ้น GitHub', 7, [
        frame('สร้างไฟล์ทดลอง', 'L3.7.0 L3.7.2 L3.7.3 L3.7.4 L3.7.5', local_files(local),
              'จำลองรายงาน ข้อมูลดิบ log และรหัสลับ ซึ่งไม่ควรขึ้น GitHub'),
        frame('ถาม Git', 'L3.7.6', k.ignore(local),
              '`??` คือยังไม่เคยเก็บ ถ้าสั่ง `git add .` ตอนนี้จะติดไปทั้งหมด',
              out('L3.7.6', lit='??'))
    ], bar=PATH)

    rules = ('L3.8.0', 'L3.8.1', 'L3.8.2', 'L3.8.3')
    lines = k.record('L3.8.4').out.splitlines()
    name = k.cmd(rules[0]).split()[-1]
    first_rule = k.paper(name, lines[:1], new=1, size=32)
    all_rules = k.paper(name, lines, new=(2, 3, 4), size=32)
    k.demo(34, 'บอก Git ให้ข้ามไฟล์ด้วย .gitignore', 8, [
        frame('กฎแรกด้วย >', rules[0], f'<div class="ignore-rules">{first_rule}</div>',
              'หนึ่งบรรทัดคือหนึ่งกฎ บรรทัดนี้ให้ข้ามไฟล์ `.env`'),
        frame('เพิ่มอีก 3 กฎด้วย >>', rules[1:], f'<div class="ignore-rules">{all_rules}</div>',
              '`>>` ต่อท้าย กฎแรกยังอยู่ `*.log` คือทุกไฟล์ที่ลงท้ายด้วย `.log`'),
        frame('ดูอีกครั้ง', 'L3.8.5', k.ignore('.gitignore', local),
              'Git ข้ามทั้ง **4 รายการ** แล้ว', out('L3.8.5', lit='??', mint='.gitignore'))
    ], bar=PATH)

    saved = k.ignore((*files, '.gitignore'), local, saved=True)
    k.demo(35, 'รุ่นที่ 3 เก็บกฎไว้ให้ทั้งทีมใช้', 9, [
        frame('เก็บกฎ', 'L3.9.0 L3.9.1', saved,
              'เก็บ `.gitignore` ไว้ด้วย เพื่อนในทีมจะได้ใช้กฎเดียวกัน',
              out('L3.9.1', lit=third, mint='.gitignore')),
        frame('ดูไฟล์ที่ถูกข้าม', 'L3.9.2 L3.9.3', saved,
              '`!!` คือ Git ข้ามให้ ไฟล์ยังอยู่ในเครื่องและเปิดได้ตามเดิม',
              [out('L3.9.2', lit='!!'), out('L3.9.3', mint='2')])
    ], bar=PATH, width=828)


def github_check(image, heading, height, source, crops):
    """Enlarge the three items in the orange outline using the screenshot pixels."""
    # Coordinates refer to the original JPEG. Only the slide view omits the
    # incomplete toolbar at the top. Clicking the photo opens the entire image.
    photo = k.pic(image, heading)
    detail = ('<svg width="658" height="86" viewBox="0 0 652 80" aria-hidden="true">'
              f'<defs><image id="detail-{image}" href="@img:{image}@" '
              f'width="{source[0]}" height="{source[1]}"/></defs>')
    for x, width, (left, top, w, h) in crops:
        scaled = width * h / w
        detail += (f'<svg x="{x}" y="{(80-scaled)/2}" width="{width}" height="{scaled}" '
                   f'viewBox="{left} {top} {w} {h}">'
                   f'<use href="#detail-{image}"/></svg>')
    return (f'<div class="lab3-check" style="--shot-height:{height}px">'
            f'<b>{heading}</b>{photo}{detail}</svg></div>')


def send():
    k.demo(36, 'เชื่อมกับ GitHub แล้วส่งขึ้นไป', '10–11', [
        frame('จดที่อยู่', 'L3.10.0', k.pic('origin', 'จดที่อยู่ของ repo บน GitHub ในชื่อ origin'),
              'เปลี่ยนสีเหลืองเป็นชื่อบัญชีของคุณ `origin` คือชื่อเล่นของที่อยู่นี้'),
        frame('ตรวจ', 'L3.10.1', k.sync(3, 0, 'link', label='origin', project=PROJECT),
              'ต้องเป็นที่อยู่ repo ของคุณทั้งสองบรรทัด',
              out('L3.10.1', lit=['(fetch)', '(push)'], mint='origin')),
        frame('ส่ง', 'L3.11.0', k.sync(3, 3, 'right', label='push', project=PROJECT),
              'ส่งทั้ง **3 รุ่น** `-u` ใส่ครั้งเดียวกับโปรเจกต์ที่เริ่มด้วย `git init` ถ้าโคลนมาไม่ต้องใส่',
              out('L3.11.0', lit='[new branch]', mint='main -> main'))
    ], bar=PATH, width=828, copy='step')

    hashes = [line.split()[0] for line in k.record('L3.12.1').out.splitlines()]
    files = github_check('r3-files', 'ไฟล์ในหน้า Code บน GitHub', 264, (1520, 700), [
        (14, 200, (64, 403, 200, 60)), (232, 234, (64, 493, 234, 60)), (490, 150, (64, 583, 150, 60))
    ])
    commits = github_check('r3-commits', 'รหัส commit ทั้ง 3 รุ่นบน GitHub', 206, (2160, 740), [
        (38 + 217*i, 142, (1863.5, y, 103, 32)) for i, y in enumerate((350, 493, 636))
    ])
    k.demo(37, 'ตรวจว่าเครื่องกับ GitHub ตรงกัน', '11–12', [
        frame('สถานะ', 'L3.12.0', files,
              'บน GitHub มีแค่ **3 ไฟล์** ไม่มีไฟล์ลับ',
              out('L3.12.0', [0, 1, 3], lit='up to date', mint='working tree clean')),
        frame('ประวัติ', 'L3.12.1', commits,
              'รหัสตรงกันทั้ง **3 รุ่น**', out('L3.12.1', lit=hashes, dim='HEAD'))
    ], bar=PATH)

    k.ready(38, 'ส่ง 3 รุ่น (3 commit) ขึ้น GitHub โดยไม่ส่งไฟล์ลับ',
            'เปิด devtools เตรียมบัญชี GitHub และ PAT ที่มีสิทธิ์เขียน',
            ['สร้าง repo ว่าง', 'เข้า devtools', 'เริ่มโปรเจกต์', 'ตั้งชื่อผู้เขียน',
             'รุ่น 1 เก็บ README', 'รุ่น 2 เก็บโค้ด', 'สร้างไฟล์ในเครื่อง', 'เขียนกฎ',
             'รุ่น 3 เก็บกฎ', 'เชื่อมกับ GitHub', 'ส่งขึ้น GitHub', 'เทียบประวัติ'],
            'ตรวจว่า GitHub มี **3 ไฟล์** รหัสตรงกันทั้ง **3 รุ่น** และอีก **4 รายการ** อยู่แค่ในเครื่อง',
            starts=(2, 5, 7, 10))


def add():
    prepare()
    save()
    send()

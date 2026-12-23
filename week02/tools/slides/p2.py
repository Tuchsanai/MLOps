"""Week 02, LAB 2, pages 18–27. GitHub walkthroughs are in web.py."""
import re

import kit as k
from kit import frame, out


def fit_screens():
    k.SLIDES[19].body += '<style>[data-page="19"] .artwork img{object-view-box:inset(54px 19px 22px 28px)}</style>'
    k.SLIDES[22].body += '<style>[data-page="22"] .artwork img{object-view-box:inset(40px 49px)}</style>'


def prepare():
    k.opener(18, 'โคลน (clone) คือคัดลอกทั้งโปรเจกต์จาก GitHub ลงเครื่อง',
             prepare='บัญชี GitHub และ devtools')
    k.concept(19, 'Private เปิดได้เฉพาะคนที่มีสิทธิ์', 'pubpriv',
              'repo คือที่เก็บโปรเจกต์พร้อมประวัติ LAB นี้ใช้ **Private** จึงต้องยืนยันตัวตน', steps=1,
              points=[('Public', 'ใครก็อ่านได้'), ('Private', 'เฉพาะคนที่เราเชิญ')])

    k.concept(22, 'เวลา Git ถามรหัสผ่าน ให้ใช้ PAT', 'pat3',
              '**PAT** คือรหัสที่เราสร้างไว้ให้ Git ใช้', steps=3,
              points=['ใช้แทนรหัสผ่านเวลาใช้ Git', 'กำหนดสิทธิ์และวันหมดอายุได้', 'หลุดแล้วยกเลิกได้'])

    fit_screens()


def github_commit(commit):
    # The highlighted hash is at (991, 200) in the 1520 x 470 capture.
    return f"""<div style="position:relative">
        <div style="position:absolute;top:45px;width:100%;text-align:center;color:var(--navy);font-weight:700;font-size:30px">
            รหัสรุ่น (commit) บน GitHub
        </div>
        <div style="position:absolute;top:112px;left:6px;width:608px;height:188px">
            {k.pic('r2-hash', 'รหัสรุ่น (commit) บน GitHub')}
        </div>
        <svg class="picture" viewBox="0 0 620 502" style="position:absolute;pointer-events:none">
            <path d="M402 206V318Q402 330 390 330H322Q310 330 310 342V356"
                  stroke="#d56a18" stroke-width="4" fill="none"/>
            <rect x="188" y="356" width="244" height="84" rx="16"
                  fill="#fff0d9" stroke="#d56a18" stroke-width="4"/>
            {k._text(310, 413, commit, 44, 'mono')}
        </svg>
    </div>"""


def config_file(token):
    # Keep the host and project at the same positions before and after set-url.
    return k.config(token).replace('url = ', 'url = <br>').replace('<wbr>', '<br>')


def clone():
    project = 'complaint-urgency'
    commit = k.record('L2.8.0').out.split()[0]
    k.demo(25, 'วิธีที่ 1 โคลนแล้วกรอก PAT ตอนถูกถาม', '4–8, 11', [
        frame('กลับเข้า devtools', 'L2.4.ssh L2.5.0', k.setup(1),
              'เหมือนตอนเริ่ม LAB 1'),
        frame('โคลน', 'L2.6.0', k.sync(0, 1, 'left', label='git clone', project=project),
              'Password ให้วาง **PAT** ตอนวางจอจะไม่ขึ้นตัวอักษร',
              out('L2.6.0', ['Username', 'Password'], lit=['Username', 'Password'])),
        frame('ตรวจสถานะ', 'L2.7.0 L2.7.1', k.sync(1, 1, 'link', label='up to date', project=project),
              '`origin` คือชื่อเล่นของที่อยู่บน GitHub **up to date** คือตรงกัน',
              out('L2.7.1', [0, 1, 3], lit='up to date', mint='origin/main')),
        frame('เทียบรหัสรุ่น', 'L2.8.0', github_commit(commit),
              f'รหัส `{commit}` ตรงกันทั้งสองที่ แปลว่าเป็นงานรุ่นเดียวกัน',
              out('L2.8.0', lit=commit, dim='HEAD'))
    ], width=828, copy='step')
    # The kit's quiet-command note applies only to cd, not to the SSH login.
    page = k.SLIDES[25]
    page.body = page.body.replace('เมื่อสำเร็จจะไม่มีข้อความตอบกลับ',
                                  k.rich(f'เมื่อ `{k.cmd("L2.5.0")}` สำเร็จ จะไม่มีข้อความตอบกลับ'))
    page.body += '<style>[data-page="25"] .term[data-src="L2.8.0"]{font-size:20px}</style>'

    k.demo(26, 'วิธีที่ 2 ใส่ PAT ในที่อยู่ (ดูเป็นตัวอย่าง)', '9–10', [
        frame('แยกโฟลเดอร์', 'L2.5.0 L2.9.0 L2.9.1', k.folder('pat-lab'),
              'หน้านี้ดูเป็นตัวอย่าง งานจริงใช้ **วิธีที่ 1** แยกโฟลเดอร์ไว้จะได้ไม่ชนกัน'),
        frame('โคลน', 'L2.10.0', config_file(True),
              '`XXXXXXXX` คือ PAT Git ไม่ถาม แต่ **PAT** ถูกจดลงไฟล์ในเครื่อง',
              out('L2.10.0', ['Cloning into', 'Receiving objects'], mint='100%')),
        frame('ลบ PAT', 'L2.10.1 L2.10.2 L2.10.3', config_file(False),
              'ที่อยู่ไม่มี PAT แล้ว แต่ PAT ยังค้างในประวัติคำสั่งของเทอร์มินัล',
              out('L2.10.3', mint='https://github.com/'))
    ], width=828, copy=False)
    # Wrap before each URL, preserving the command text and its data-cmd value.
    page = k.SLIDES[26]
    page.body = re.sub(r'(<code data-ref="[^"]+"[^>]*>[^<]+ )(https://.*?)</code>',
                       r'\1<span style="white-space:nowrap;padding-left:1ch">\2</span></code>', page.body)


def add():
    prepare()
    clone()
    k.ready(27, 'โคลน `complaint-urgency` แบบ Private ลงใน devtools',
            'เปิด devtools และ PowerShell แล้วเข้า GitHub ด้วยบัญชีฝึก',
            ['สร้าง repo ส่วนตัว', 'คัดลอกที่อยู่', 'สร้าง PAT', 'เข้า devtools', 'เข้า `/workspace`',
             'โคลนแล้วกรอก PAT', 'ตรวจสถานะ', 'เทียบรหัสรุ่น', 'แยกโฟลเดอร์', 'โคลนแล้วลบ PAT', 'เทียบทั้ง 2 วิธี'],
            'ทั้งสองโฟลเดอร์ขึ้น **working tree clean** รหัสรุ่น (**commit**) ตรงกับ GitHub และไม่มี PAT ในที่อยู่',
            split=5, starts=(4, 6, 9))

    # Step 11 has no command of its own. Link to the final check.
    render = k.SLIDES[27].body

    def map_links():
        return (render().replace('data-lm="11"', 'data-lm="11" data-beat="4"'))

    k.SLIDES[27].body = map_links

from art import base
from cases import older, page, scopes, strip
from pages.s05 import ROWS
from sources import output
from divider import subject
from zones import GOLD

TITLE = 'การนำไฟล์มาจาก commit เก่า'
QUESTION = 'git restore --source=HEAD~2 postcodes.txt ต่างจาก git switch --detach HEAD~2 อย่างไร'
ANSWER = '--source นำกลับมาเฉพาะไฟล์ที่ระบุ ส่วน --detach ย้าย HEAD และเปลี่ยนไฟล์ทั้งโครงการ'
HINT_ABOUT = 'สองแถวสุดท้ายของตาราง: `--source` ระบุว่านำไฟล์มาจาก commit ใด ส่วนท้ายคำสั่งระบุว่านำไฟล์ใดมา โดย HEAD ไม่ย้าย'
HINT_STEPS = [
    'เรื่องที่สาม: สองเรื่องแรกใช้ไฟล์ล่าสุด ส่วนเรื่องนี้ระบุ commit ต้นทางด้วย `--source`',
    'ไฟล์ในโฟลเดอร์ขณะนี้เหมือน commit 6 `git log --oneline` แสดง commit ล่าสุดไว้บรรทัดแรก',
    'นับย้อนจาก HEAD ทีละ commit `HEAD~1` คือ commit 5 และ `HEAD~2` คือ commit 4 ใช้รหัส `fb272e4` แทนได้',
    '`--source` ระบุ commit ต้นทาง และชื่อไฟล์ระบุว่านำมาเฉพาะ `postcodes.txt`',
    'HEAD ยังอยู่ที่ commit 6 `git status` จึงแสดงไฟล์นี้เป็น modified หากต้องการใช้ฉบับนี้ต่อ ให้ใช้ `git add` แล้ว `git commit`',
    '`git restore postcodes.txt` นำไฟล์มาจาก Staging Area ซึ่งยังเก็บฉบับของ commit 6 ไว้',
    'ต่างจากคำสั่งก่อนหน้าเฉพาะส่วนท้าย เปลี่ยนจากชื่อไฟล์เป็นจุด',
    'ไฟล์ที่ Git ติดตามแต่ไม่มีใน commit 4 จะถูกลบ และงานที่ยังไม่ commit จะถูกเขียนทับ ควรใช้ `git status` ก่อน',
]
CAPTIONS = [
    'เริ่มตัวอย่างใหม่: ไฟล์ในโฟลเดอร์เหมือน commit 6',
    'ต้องการ postcodes.txt ของ commit 4 ซึ่งย้อนจาก HEAD ไป 2 commit',
    'ใช้ --source ระบุ commit ต้นทาง แล้วตามด้วยชื่อไฟล์',
    'ได้ postcodes.txt ของ commit 4 ส่วน README.md ไม่เปลี่ยน',
    'คืนไฟล์ให้เหมือน commit 6 ก่อน คราวนี้ต้องการทุกไฟล์ของ commit 4',
    'ใช้จุดแทนชื่อไฟล์ หมายถึงทุกไฟล์',
    'ทุกไฟล์กลับไปเป็นของ commit 4 โดย HEAD ยังอยู่ที่เดิม',
]
STEPS = 8


def render(step):
    if step == 1:
        return subject(3, int(__name__[-2:]))
    row, beat = (4, step-1) if step <= 5 else (5, step-4)
    if step == 6:
        terminal = strip(*scopes(1))  # undo the first example before the second
    elif beat < 3:
        log = 'git log --oneline -3'
        terminal = strip(log, rows=output('use source', log),
                         colors=(base, base, GOLD if beat == 2 else base), out=700)
    else:
        terminal = strip(*scopes(row))
    only = ROWS[3][1].split()[-1] if row == 4 else ''
    return page(TITLE, int(__name__[-2:]), step, STEPS, row, older(beat, only) + terminal, CAPTIONS[step-2])

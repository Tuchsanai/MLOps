from art import header, takeaway
from pages.s05 import ROWS
from restore_source import taken, versions
from walk import Example, heading

TITLE = 'การนำไฟล์มาจาก commit เก่า'
QUESTION = 'git restore --source=HEAD~2 postcodes.txt ต่างจาก git switch --detach HEAD~2 อย่างไร'
ANSWER = '--source นำกลับมาเฉพาะไฟล์ที่ระบุ ส่วน --detach ย้าย HEAD และเปลี่ยนไฟล์ทั้งโครงการ'
HINT_ABOUT = '`--source` กำหนดว่านำไฟล์มาจาก commit ใด ส่วนท้ายคำสั่งกำหนดว่านำไฟล์ใดมา ทั้งสองรูปแบบไม่ย้าย HEAD'
HINT_STEPS = [
    'ตัวเลขหลังเครื่องหมาย `~` คือจำนวน commit ที่นับย้อนจาก HEAD ดังนั้น `HEAD~1` คือ commit 5 และ `HEAD~2` คือ commit 4',
    'ระบุชื่อไฟล์ จึงเปลี่ยนเพียงไฟล์เดียว หากต้องการใช้ไฟล์นี้ต่อ ให้ใช้ `git add` และ `git commit` ตามปกติ',
    'ไฟล์ที่ Git ติดตามแต่ไม่มีใน commit นั้นจะถูกลบออกจากโฟลเดอร์ และงานที่ยังไม่ได้ commit จะถูกเขียนทับ จึงควรใช้ `git status` ก่อน',
]
CAPTIONS = [
    'ทุก commit เก็บไฟล์ของตัวเองไว้ครบ โดย HEAD~2 คือ commit 4',
    'ระบุชื่อไฟล์: นำ postcodes.txt มาจาก commit 4 เพียงไฟล์เดียว',
    'ใช้จุดแทนชื่อไฟล์: นำทุกไฟล์มาจาก commit 4',
]
STEPS = 3
PAGE = int(__name__[-2:])


def render(step):
    count = f'{step}/{STEPS}'
    if step == 1:
        a = header(TITLE, PAGE, 800, 59, count) + versions()
    else:
        row = step + 2
        example = Example('restore', row, *ROWS[row-1][:2], '', '', row, len(ROWS))
        a = heading(TITLE, PAGE, count, example) + taken(example.command)
    return a + takeaway(CAPTIONS[step-1], 1400, 35, .78)

import forms

TITLE = 'รูปแบบการใช้งาน git reset'
QUESTION = 'git reset --hard HEAD~1 กับ git reset --hard e39464d ให้ผลเหมือนกันเมื่อใด'
ANSWER = 'เมื่อ e39464d เป็น commit ก่อนหน้า HEAD หนึ่งลำดับ เพราะทั้งสองแบบระบุ commit เดียวกัน'
HINT_ABOUT = 'ภาพรวมรูปแบบของ `git reset` และ `git reflog` ก่อนศึกษาตัวอย่างทีละรูปแบบ และใช้อ้างอิงขณะทำ LAB 2'
HINT_STEPS = [
    'แผ่นไฟล์แสดงว่างานยังอยู่ที่ใด กากบาทคืองานที่ถูกทิ้ง ก่อนใช้ `--hard` ตรวจด้วย `git status` และเก็บงานที่ต้องการไว้ก่อน',
]
STEPS = 1

ROWS = [
    ('git reset --soft <commit>', 'git reset --soft HEAD~1', 'แก้ไขหรือรวม commit'),
    ('git reset <commit>', 'git reset HEAD~1', 'แยก commit\nโดยเลือก stage ใหม่'),
    ('git reset --hard <commit>', 'git reset --hard e39464d', 'ปรับทั้งสามพื้นที่\nให้ตรงกับ commit ปลายทาง'),
    ('git reset --hard origin/main', '', 'ปรับ main และไฟล์\nให้ตรงกับ origin/main'),
    ('git reflog', '', 'ค้นหารหัส commit เพื่อกู้คืน'),
]
REMINDER = 'ไม่ควรใช้ git reset นำ commit ที่ push แล้วออกจาก history'


def render(step):
    return forms.summary(TITLE, int(__name__[-2:]), forms.reset, ROWS, REMINDER)

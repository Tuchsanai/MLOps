import forms

TITLE = 'รูปแบบการใช้งาน git reset'
QUESTION = 'git reset HEAD~1 กับ git reset 5687d52 ให้ผลเหมือนกันเมื่อใด'
ANSWER = 'เมื่อ 5687d52 เป็น commit ก่อนหน้า HEAD หนึ่งลำดับ เพราะทั้งสองแบบระบุ commit เดียวกัน'
HINT_ABOUT = 'ภาพรวมรูปแบบของ `git reset` และ `git reflog` ก่อนศึกษาตัวอย่างทีละรูปแบบ และใช้อ้างอิงขณะทำ LAB 2'
HINT_STEPS = [
    'สามแถวแรกถอย commit เหมือนกัน แต่ต่างกันที่ตำแหน่งของการเปลี่ยนแปลง สองแถวสุดท้ายใช้ปรับให้ตรงกับ GitHub และค้นหารหัส commit',
]
STEPS = 1

ROWS = [
    ('git reset --soft <commit>', 'git reset --soft HEAD~1', 'แก้ไขหรือรวม commit'),
    ('git reset <commit>', 'git reset 5687d52', 'แยก commit\nโดยเลือก stage ใหม่'),
    ('git reset --hard <commit>', 'git reset --hard 5687d52', 'ยกเลิก commit\nและการแก้ไขทั้งหมด'),
    ('git reset --hard origin/main', '', 'ปรับ main ให้ตรงกับ GitHub'),
    ('git reflog', '', 'ค้นหารหัส commit เพื่อกู้คืน'),
]
REMINDER = 'ไม่ควรใช้ git reset นำ commit ที่ push แล้วออกจาก history'


def render(step):
    return forms.summary(TITLE, int(__name__[-2:]), forms.reset, ROWS, REMINDER)

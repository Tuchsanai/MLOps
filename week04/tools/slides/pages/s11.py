from walk import walkthrough

TITLE = 'ตัวอย่างการใช้ git reset'
QUESTION = 'หากไม่ระบุตัวเลือก ผลจะเหมือนกับรูปแบบใด'
ANSWER = '--mixed ซึ่งเป็นค่าเริ่มต้นของ git reset การเปลี่ยนแปลงจึงอยู่ใน Working Directory'
HINT_ABOUT = 'เปรียบเทียบ `git reset` สามรูปแบบ ทุกรูปแบบย้าย `main` กลับไปยัง commit 5 และต่างกันที่ตำแหน่งของการเปลี่ยนแปลง'
HINT_STEPS = [
    '`HEAD~1` คือ commit ก่อนหน้าหนึ่งลำดับ การ์ดย้อนกลับมายัง Staging Area จึงใช้ `git commit` ได้ทันที',
    'ข้อความ `Unstaged changes` ระบุว่าการแก้ไขอยู่ใน Working Directory จึงเลือก `git add` ใหม่ทีละไฟล์ได้',
    'commit 6 กู้คืนได้ด้วย `git reflog` แต่ `99999 Test` กู้คืนไม่ได้ เนื่องจากไม่เคยบันทึกใน Git',
]
CAPTIONS = [
    'อยู่ใน Staging Area ใช้เมื่อต้องการแก้ไขหรือรวม commit',
    'อยู่ใน Working Directory ใช้เมื่อต้องการแยก commit โดยเลือก stage ใหม่',
    'ทั้ง commit 6 และงานที่ยังไม่ได้ commit ถูกนำออก จึงต้องตรวจสอบก่อนใช้',
]
STEPS = 3

ROWS = [
    ('git reset --soft <commit>', 'git reset --soft HEAD~1', 'แก้ไขหรือรวม commit'),
    ('git reset <commit>', 'git reset 5687d52', 'แยก commit\nโดยเลือก stage ใหม่'),
    ('git reset --hard <commit>', 'git reset --hard 5687d52', 'ยกเลิก commit\nและการแก้ไขทั้งหมด'),
]

render = walkthrough(TITLE, int(__name__[-2:]), 'reset', ROWS, CAPTIONS)

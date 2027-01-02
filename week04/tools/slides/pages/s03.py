from art import header, takeaway
from opening import opening

SECTION = 'ภาพรวม'
TITLE = 'โครงการตัวอย่างของทั้งสี่หัวข้อ'
QUESTION = 'ตัวอย่างของแต่ละหัวข้อเริ่มจาก commit ใด'
ANSWER = 'git restore และ git reset เริ่มที่ commit 6 ส่วน git revert เริ่มที่ commit 9 ซึ่ง push แล้ว และ git tag เริ่มหลังได้ commit R'
HINT_ABOUT = 'แนะนำโครงการอ่านรหัสไปรษณีย์ซึ่งใช้ตลอดส่วนทฤษฎี และระบุว่าตัวอย่างของแต่ละหัวข้อเริ่มจาก commit ใด'
HINT_STEPS = [
    'ก้องสร้าง commit 1–6 รหัสใต้ node คือ hash โปรแกรมอ่านลายมือบนซองได้ 10520 ถูกต้อง `HEAD` ชี้ `main` และ `main` ชี้ commit 6',
    'มินทำงานต่อจาก commit 6 และ push แล้ว `HEAD` จึงมาอยู่ที่ commit 9 การ์ดแสดงไฟล์ที่เปลี่ยนและข้อความของแต่ละ commit',
    'ซองเดียวกับขั้นแรก แต่ตัวเลขตัวที่สี่เปลี่ยนจาก 2 เป็น 3 การหาว่าเริ่มผิดที่ commit ใดอยู่ในหัวข้อ git revert',
    'เส้นจากแต่ละ commit ชี้ไปยังหัวข้อที่เริ่มจากจุดนั้น commit R เกิดจาก `git revert` ส่วนป้ายสีทองคือ version ที่กำหนดด้วย `git tag`',
]
CAPTIONS = [
    'โครงการอ่านรหัสไปรษณีย์ของก้องมี 6 commit และอ่านได้ถูกต้อง',
    'มินเพิ่ม commit 7–9 แล้ว push ขึ้น GitHub',
    'ที่ commit 9 โปรแกรมอ่าน 10520 เป็น 10530 จดหมายจึงไปผิดพื้นที่',
    'ทั้งสี่หัวข้อใช้โครงการเดียวกัน แต่เริ่มที่ commit ต่างกัน',
]
STEPS = 4


def render(step):
    a = header(TITLE, int(__name__[-2:]), 1010, 68, f'{step}/{STEPS}')
    return a + opening(step) + takeaway(CAPTIONS[step-1], 1450, 36, .85)

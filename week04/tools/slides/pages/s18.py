from walk import walkthrough
from pages.s16 import ROWS

TITLE = 'ตัวอย่างการใช้ git revert'
QUESTION = 'หลังใช้ git revert --no-commit ต้องใช้คำสั่งใดต่อจึงจะบันทึกผล'
ANSWER = 'git commit เพราะผลของการยกเลิกรออยู่ใน Staging Area'
HINT_ABOUT = 'ศึกษา `git revert` สามรูปแบบกับ commit 8 ซึ่งเป็นสาเหตุที่พบในหน้าก่อน'
HINT_STEPS = [
    'commit R นำบรรทัดที่ commit 8 เพิ่มออก ส่วน commit 8 และ 9 ยังอยู่ใน history ครบ และโปรแกรมอ่านได้ 10520 ถูกต้อง',
    'เป้าหมายคือ commit R ซึ่งเป็นการยกเลิกอยู่แล้ว ผลของ commit 8 จึงกลับมา Git กำหนดชื่อ commit ใหม่ขึ้นต้นด้วย `Reapply`',
    'การ์ดที่ลบบรรทัดอยู่ใน Staging Area และ `main` ยังอยู่ที่ commit 9 ต้องใช้ `git commit` เพื่อบันทึกผล',
]
CAPTIONS = [
    'commit 8 ยังอยู่ โดยมี commit R เพิ่มขึ้นเพื่อยกเลิกผล',
    'การยกเลิก commit R นำผลของ commit 8 กลับมาใน commit ชื่อ Reapply',
    'ผลของการยกเลิกรออยู่ใน Staging Area ใช้เมื่อต้องการตรวจสอบก่อน commit',
]
STEPS = 3


render = walkthrough(TITLE, int(__name__[-2:]), 'revert', ROWS[:3], CAPTIONS)

from cases import page
from divider import subject
from pages.s16 import ROWS
from reverts import hold, reapply

TITLE = 'การนำกลับมาและตรวจสอบ'
QUESTION = 'หลังใช้ git revert --no-commit ต้องใช้คำสั่งใดต่อจึงจะบันทึกผล'
ANSWER = 'git commit เพราะผลของการยกเลิกรออยู่ใน Staging Area'
HINT_ABOUT = 'แถวที่สองและสามของตาราง: ยกเลิก commit R เพื่อนำงานเดิมกลับมา และพักผลไว้ตรวจสอบก่อน commit'
HINT_STEPS = [
    'เรื่องที่สาม: `git revert` ใช้กับ commit ใดก็ได้ รวมถึง commit ที่เกิดจาก `git revert` เอง',
    'ต่อจากหน้า 17 เทอร์มินัลแสดงสามบรรทัดแรกของ log โดย R อยู่บนสุด ต้องการนำวิธีตัดหมึกจางกลับมาปรับค่าใหม่',
    'เป้าหมายคือ `9fd20f3` ซึ่งเป็นรหัสของ commit R ไม่ใช่รหัสของ commit 8',
    'บรรทัดเดิมกลับมาใน commit ใหม่ Git ตั้งชื่อขึ้นต้นด้วย `Reapply` ผลการอ่านจึงผิดเหมือนเดิมจนกว่าจะปรับค่า',
    'ตัวอย่างใหม่เริ่มที่ commit 9 อีกครั้ง ก่อนมี commit R',
    '`--no-commit` ทำทุกอย่างเหมือนแถวแรก ยกเว้นการสร้าง commit เขียนย่อเป็น `-n` ได้',
    '`git diff --staged` แสดงบรรทัดที่จะถูกลบ ผลรออยู่ใน Staging Area ส่วน `main` ยังอยู่ที่ commit 9 จึงทดสอบก่อนได้',
    '`git commit` ใช้ข้อความที่ Git เตรียมไว้ให้ จึงได้ commit R เหมือนในหน้า 17',
]
CAPTIONS = [
    'ต่อจาก commit R: ต้องการนำงานของ commit 8 กลับมาปรับใหม่',
    'ใช้ git revert กับ commit R ซึ่งเป็นตัวที่ยกเลิก commit 8',
    'งานของ commit 8 กลับมาใน commit ใหม่ชื่อ Reapply',
    'เริ่มตัวอย่างใหม่ที่ commit 9: ต้องการตรวจผลก่อนสร้าง commit',
    'เพิ่ม --no-commit เพื่อพักผลไว้ก่อน',
    'ผลของการยกเลิกรออยู่ใน Staging Area โดย main ยังอยู่ที่ commit 9',
    'ตรวจสอบแล้วจึงใช้ git commit ได้ commit R',
]
STEPS = 8


def render(step):
    number = int(__name__[-2:])
    if step == 1:
        return subject(3, number, 'revert')
    body = reapply(step-1) if step < 5 else hold(step-4)
    return page(TITLE, number, step, STEPS, 2 if step < 5 else 3, body, CAPTIONS[step-2], 'revert', ROWS)

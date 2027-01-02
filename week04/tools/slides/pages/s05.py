import forms

TITLE = 'รูปแบบการใช้งาน git restore'
QUESTION = 'git restore postcodes.txt กับ git restore --staged postcodes.txt ต่างกันอย่างไร'
ANSWER = 'คำสั่งแรกคืนไฟล์ใน Working Directory จาก Staging Area ส่วน --staged ปรับไฟล์ใน Staging Area ให้ตรงกับ HEAD โดยคงไฟล์ในโฟลเดอร์ไว้'
HINT_ABOUT = 'ภาพรวมห้ารูปแบบของ `git restore` ก่อนศึกษาตัวอย่างทีละรูปแบบ และใช้อ้างอิงขณะทำ LAB 1'
HINT_STEPS = [
    'ลูกศรชี้จากต้นทาง สองแถวแรกใช้ Staging Area แถวที่สามใช้ `HEAD` ปรับเฉพาะ Staging Area สองแถวสุดท้ายใช้ commit ในวงสีเหลือง',
]
STEPS = 1

ROWS = [
    ('git restore <file>', 'git restore postcodes.txt', 'ยกเลิกการแก้ไข\nที่ยังไม่ได้ stage'),
    ('git restore .', '', 'เช่นเดียวกับแถวแรก\nแต่มีผลกับทุกไฟล์'),
    ('git restore --staged <file>', 'git restore --staged memo.txt', 'นำออกจาก Staging Area\nโดยคงการแก้ไขไว้'),
    ('git restore --source=HEAD~N <file>', 'git restore --source=HEAD~2 postcodes.txt', 'นำไฟล์เดียวกลับมา\nจาก commit เก่า'),
    ('git restore --source=HEAD~N .', 'git restore --source=HEAD~2 .', 'นำทุกไฟล์กลับมา\nจาก commit เก่า'),
]
REMINDER = 'การแก้ไขที่ไม่เคย stage หรือ commit เมื่อใช้ git restore แล้วกู้คืนไม่ได้'


def render(step):
    return forms.summary(TITLE, int(__name__[-2:]), forms.restore, ROWS, REMINDER)

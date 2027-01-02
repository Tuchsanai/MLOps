import forms

TITLE = 'รูปแบบการใช้งาน git revert'
QUESTION = 'รูปแบบใดไม่สร้าง commit ใหม่'
ANSWER = '--no-commit ซึ่งพักผลไว้ใน Staging Area และ --abort ซึ่งยกเลิกกระบวนการ'
HINT_ABOUT = 'ภาพรวมรูปแบบของ `git revert` ก่อนศึกษาตัวอย่างทีละรูปแบบ และใช้อ้างอิงขณะทำ LAB 3'
HINT_STEPS = [
    'R คือ commit ใหม่ที่ยกเลิกผลของ commit เดิม สองแถวแรกสร้าง commit ใหม่ แถวที่สามแผ่นไฟล์คือผลที่รอ commit สองแถวสุดท้ายใช้เมื่อเกิด conflict',
]
STEPS = 1

ROWS = [
    ('git revert <commit>', 'git revert 7b804db', 'ยกเลิกผลของ commit ที่ระบุ'),
    ('git revert <commit ของ Revert>', 'git revert 9fd20f3', 'นำการเปลี่ยนแปลง\nที่ยกเลิกแล้วกลับมา'),
    ('git revert --no-commit <commit>', 'git revert --no-commit 7b804db', 'ตรวจสอบหรือรวม\nการยกเลิกก่อน commit'),
    ('git revert --continue', '', 'ดำเนินการต่อหลังแก้ conflict'),
    ('git revert --abort', '', 'ยกเลิกการ revert\nที่เกิด conflict'),
]
REMINDER = 'git revert รักษา history เดิม จึงใช้กับ commit ที่ push แล้วได้'


def render(step):
    return forms.summary(TITLE, int(__name__[-2:]), forms.revert, ROWS, REMINDER)

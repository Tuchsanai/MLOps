import forms

TITLE = 'รูปแบบการใช้งาน git tag'
QUESTION = 'หากกำหนด tag ผิด commit ควรแก้ไขอย่างไร'
ANSWER = 'ลบด้วย git tag -d v1.0 แล้วสร้างใหม่ หาก push แล้วต้องลบใน GitHub ด้วย git push origin --delete v1.0'
HINT_ABOUT = 'ภาพรวมรูปแบบของ `git tag` ก่อนศึกษาตัวอย่างทีละรูปแบบ และใช้อ้างอิงขณะทำ LAB 4'
HINT_STEPS = [
    'สองแถวแรกต่างกันที่ `<commit>` ท้ายคำสั่ง ส่วนสองแถวสุดท้ายใช้ส่ง tag ไปยัง GitHub',
]
STEPS = 1

ROWS = [
    ('git tag -a <name> -m "<message>"', 'git tag -a v1.0 -m "First version"', 'กำหนด version ให้\ncommit ปัจจุบัน'),
    ('git tag -a <name> -m "<message>" <commit>', 'git tag -a v0.1 -m "Version from Kong" e39464d', 'กำหนด version ให้\ncommit เดิม'),
    ('git tag', 'git tag -n', 'แสดงชื่อ tag ทั้งหมด\n-n แสดงข้อความด้วย'),
    ('git push origin <name>', 'git push origin v1.0', 'ส่ง tag ที่ระบุ\nไปยัง GitHub'),
    ('git push origin --tags', '', 'ส่ง tag ทั้งหมด\nไปยัง GitHub'),
]
REMINDER = 'git push ตามปกติไม่ส่ง tag จึงต้องระบุ tag ทุกครั้ง'


def render(step):
    return forms.summary(TITLE, int(__name__[-2:]), forms.tag, ROWS, REMINDER)

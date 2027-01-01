from walk import walkthrough

TITLE = 'การส่ง tag ไปยัง GitHub'
QUESTION = 'git push ตามปกติส่ง tag ไปยัง GitHub ด้วยหรือไม่'
ANSWER = 'ไม่ส่ง ต้องระบุชื่อ tag หรือใช้ --tags'
HINT_ABOUT = 'ศึกษาการส่ง tag ไปยัง GitHub ซึ่งไม่รวมอยู่ใน `git push` ตามปกติ'
HINT_STEPS = [
    'ข้อความ `[new tag]` ปรากฏเฉพาะ `v1.0` ส่วน `v0.1` ยังอยู่ในเครื่องเท่านั้น',
    'Git ส่งเฉพาะ tag ที่ GitHub ยังไม่มี ข้อความจึงแสดง `v0.1` เพียงรายการเดียว',
]
CAPTIONS = [
    'GitHub ได้รับเฉพาะ v1.0 ที่ระบุ',
    'GitHub ได้รับ tag ที่เหลือทั้งหมด',
]
STEPS = 2

ROWS = [
    ('git push origin <name>', 'git push origin v1.0', 'ส่ง tag ที่ระบุ\nไปยัง GitHub'),
    ('git push origin --tags', '', 'ส่ง tag ทั้งหมด\nไปยัง GitHub'),
]

render = walkthrough(TITLE, int(__name__[-2:]), 'tag', ROWS, CAPTIONS, first=4)

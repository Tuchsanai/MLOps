from walk import walkthrough

TITLE = 'การกำหนดและแสดง git tag'
QUESTION = 'tag ต่างจาก branch อย่างไร'
ANSWER = 'branch เลื่อนตาม commit ใหม่ แต่ tag คงอยู่ที่ commit เดิม จึงเหมาะกับการระบุ version ที่ส่งมอบแล้ว'
HINT_ABOUT = 'ศึกษาการกำหนด tag ให้ commit ปัจจุบันและ commit เดิม และการแสดงรายชื่อ tag'
HINT_STEPS = [
    '`-a` สร้าง tag ที่มีข้อมูลกำกับ และ `-m` ระบุข้อความ คำสั่งไม่ระบุ commit จึงกำหนด `v1.0` ที่ commit ปัจจุบัน',
    '`main` เลื่อนไปที่ commit 7 แล้ว แต่ระบุรหัสต่อท้ายเพื่อกำหนด tag ให้ commit 6 ย้อนหลังได้โดยไม่ต้องย้าย HEAD',
    'คำสั่งนี้แสดงข้อมูลเท่านั้น สถานะของ repository ไม่เปลี่ยนแปลง',
    'ตัวเลือก `-n` แสดงข้อความกำกับของแต่ละ tag จึงทราบว่าแต่ละ version คืออะไร',
]
CAPTIONS = [
    'v1.0 อ้างอิง commit 6 ซึ่งเป็น commit ปัจจุบัน',
    'v0.1 อ้างอิง commit 6 โดย main ยังชี้ commit 7',
    'แสดงชื่อ tag ทั้งหมดใน repository',
    '-n แสดงชื่อ tag พร้อมข้อความกำกับ',
]
STEPS = 4

ROWS = [
    ('git tag -a <name> -m "<message>"', 'git tag -a v1.0 -m "First version"', 'กำหนด version ให้\ncommit ปัจจุบัน'),
    ('git tag -a <name> -m "<message>" <commit>', 'git tag -a v0.1 -m "Version from Kong" e39464d', 'กำหนด version ให้\ncommit เดิม'),
    ('git tag', '', 'แสดง tag ทั้งหมด'),
    ('git tag -n', 'git tag -n', 'แสดง tag\nพร้อมข้อความ'),
]

render = walkthrough(TITLE, int(__name__[-2:]), 'tag', ROWS, CAPTIONS)

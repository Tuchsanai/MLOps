from art import header, takeaway
from cases import page, project
from divider import subject
from pages.s10 import ROWS
from resets import amend, join

TITLE = 'การแก้ไขและรวม commit'
QUESTION = 'เหตุใดหลังใช้ git reset --soft จึง commit ใหม่ได้ทันทีโดยไม่ต้อง git add'
ANSWER = 'เพราะ --soft ถอยเฉพาะ main งานของ commit ที่ถอยออกยังอยู่ใน Staging Area ครบ'
HINT_ABOUT = 'แถวแรกของตาราง: `--soft` ถอย commit โดยเก็บงานไว้ใน Staging Area ใช้แก้ไข commit ล่าสุด หรือรวมหลาย commit เป็นหนึ่ง'
HINT_STEPS = [
    'หน้ากั้น: หัวข้อ git reset แบ่งเป็นสี่เรื่อง แถบด้านล่างแสดงเรื่องที่กำลังศึกษา',
    'เริ่มจากจุดเดียวกับ git restore คือ commit 6 ทุกตัวอย่างในหน้า 11–13 เป็น commit ที่ยังอยู่เฉพาะในเครื่อง',
    'commit 6 มีชื่อว่า `Explain how to run` เนื้อหาไฟล์ถูกต้องแล้ว ต้องการเปลี่ยนเฉพาะข้อความของ commit',
    '`HEAD~1` คือ commit ก่อนหน้าหนึ่งลำดับ ในที่นี้คือ commit 5 ซึ่งเป็นปลายทางที่ `main` จะย้ายไป',
    'แถบสีเขียวคือบรรทัดที่ commit 5 ยังไม่มี จึงกลายเป็นงานที่รอ commit อีกครั้ง ส่วนไฟล์ในโฟลเดอร์ไม่เปลี่ยน',
    'commit 6′ มีไฟล์เหมือน commit 6 แต่ข้อความใหม่ทำให้รหัสเปลี่ยนจาก `e39464d` เป็น `d149735`',
    'ตัวอย่างนี้เริ่มจาก commit 6 เดิม (`e39464d`) เพิ่มพื้นที่ทีละแห่งแล้ว commit ทุกครั้ง จึงได้ W1, W2 และ W3',
    '`HEAD~3` คือย้อนไปสามลำดับ ปลายทางคือ commit 6 ซึ่งเป็น commit ก่อนเริ่มงานนี้',
    'ทั้งสามบรรทัดรออยู่ใน Staging Area พร้อมกัน จึงสร้างเป็น commit เดียวได้',
    'สาม commit กลายเป็น commit S เพียงตัวเดียว ผู้อื่นอ่าน history แล้วเข้าใจได้ทันที',
]
CAPTIONS = [
    'git reset ใช้กับ commit ที่ยังไม่ได้ push',
    'ต้องการแก้ข้อความของ commit 6 ที่เพิ่งสร้าง',
    'ใช้ --soft ถอย main กลับไปหนึ่ง commit โดยเก็บงานไว้',
    'commit 6 หลุดออกไป แต่งานยังรออยู่ใน Staging Area',
    'commit อีกครั้งด้วยข้อความใหม่ ได้ commit 6′ โดยไม่ต้อง git add',
    'เริ่มตัวอย่างใหม่จาก commit 6 เดิม มีสาม commit ย่อยที่เป็นเรื่องเดียวกัน',
    'ถอยสาม commit ด้วย --soft',
    'งานของทั้งสาม commit มารวมกันใน Staging Area',
    'commit ครั้งเดียว สาม commit รวมเป็นหนึ่ง',
]
STEPS = 10


def render(step):
    number = int(__name__[-2:])
    if step == 1:
        return subject(1, number, 'reset')
    if step == 2:
        a = header('ตอนนี้โครงการอยู่ที่ commit ใด?', number, 1010, 62, f'{step}/{STEPS}')
        a += project(1, ('กลับมาเริ่มที่ commit 6 อีกครั้ง', 'HEAD อยู่ที่ commit 6 ซึ่งเป็น commit ล่าสุด',
                         'งานทั้งหมดยังอยู่ในเครื่อง ยังไม่ได้ push'))
        return a + takeaway(CAPTIONS[0], 1400, 36, .78)
    body = amend(step-2) if step < 7 else join(step-6)
    return page(TITLE, number, step, STEPS, 1, body, CAPTIONS[step-2], 'reset', ROWS)

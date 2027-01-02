from cases import page
from divider import subject
from pages.s10 import ROWS
from resets import split

TITLE = 'การแยก commit'
QUESTION = 'เหตุใดการรวม commit จึงใช้ --soft แต่การแยก commit ไม่ใช้'
ANSWER = '--soft คงทุกไฟล์ไว้ใน Staging Area จึง commit รวมได้ทันที ส่วนการแยกต้องนำไฟล์ออกจาก Staging Area ก่อน เพื่อเลือก git add ทีละเรื่อง'
HINT_ABOUT = 'แถวที่สองของตาราง: เมื่อไม่ระบุตัวเลือก งานเหลืออยู่ใน Working Directory เท่านั้น จึงเลือก `git add` ใหม่ทีละไฟล์ได้'
HINT_STEPS = [
    'เรื่องที่สอง: หนึ่ง commit ที่มีหลายเรื่องทำให้ย้อนเฉพาะเรื่องใดเรื่องหนึ่งไม่ได้ จึงควรแยกก่อน push',
    'commit U ชื่อ `Update` เปลี่ยนสองไฟล์ที่ไม่เกี่ยวข้องกัน `git show --stat` แสดงรายชื่อไฟล์ใน commit นั้น',
    'ไม่ระบุตัวเลือกให้ผลเหมือน `--mixed` ซึ่งเป็นค่าเริ่มต้นของ `git reset`',
    'Staging Area กลับไปเหมือน commit 6 ส่วนไฟล์ในโฟลเดอร์ยังครบ แถบสีเขียวคือบรรทัดที่ commit 6 ยังไม่มี',
    'เลือกเฉพาะ `postcodes.txt` ก่อน จึงได้ commit U1 ส่วน `README.md` ยังรอ `git add`',
    'commit U2 เปลี่ยนเฉพาะ `README.md` เมื่อรวมการเปลี่ยนแปลงของ U1 และ U2 แล้วจะได้เนื้อหาเท่ากับ commit U เดิม',
]
CAPTIONS = [
    'เริ่มตัวอย่างใหม่: commit U ต่อจาก commit 6 มีสองเรื่องปนกัน',
    'ถอยหนึ่ง commit โดยไม่ระบุตัวเลือก',
    'ไฟล์ใน Working Directory ไม่เปลี่ยน แต่ต้องเลือก git add ใหม่',
    'git add เฉพาะ postcodes.txt แล้วสร้าง commit U1',
    'git add README.md แล้วสร้าง commit U2 แยกจาก U1',
]
STEPS = 6


def render(step):
    number = int(__name__[-2:])
    if step == 1:
        return subject(2, number, 'reset')
    return page(TITLE, number, step, STEPS, 2, split(step-1), CAPTIONS[step-2], 'reset', ROWS, fit=False)

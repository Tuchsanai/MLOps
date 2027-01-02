from cases import page
from divider import subject
from pages.s10 import ROWS
from resets import discard, move

TITLE = 'การทิ้งและย้าย commit'
QUESTION = 'หากใช้ git reset --hard ก่อน git branch area-map จะเกิดผลอย่างไร'
ANSWER = 'ไม่มี branch ใดชี้ commit D ต้องค้นหารหัสด้วย git reflog ก่อน แล้วจึงสร้าง branch ที่รหัสนั้น'
HINT_ABOUT = '`--hard` ปรับทั้งสามพื้นที่ให้ตรงกับ commit ปลายทาง การแก้ไขที่ยังไม่ได้ commit ในไฟล์ที่ Git ติดตามจะหายไป'
HINT_STEPS = [
    'เรื่องที่สาม: `--hard` เป็นรูปแบบเดียวที่เปลี่ยนไฟล์ในโฟลเดอร์ด้วย ควรใช้ `git status` ตรวจสอบก่อนทุกครั้ง',
    '`00000 Temp` อยู่ใน commit T แล้ว ส่วน `99999 Test` อยู่ในโฟลเดอร์เท่านั้น ยังไม่ได้ `git add`',
    'ตรวจด้วย `git status` แล้วเก็บงานที่ต้องการไว้ก่อน เพราะ `--hard` เขียนทับทั้งไฟล์ในโฟลเดอร์และ Staging Area ที่นี่ `e39464d` คือ `HEAD~1`',
    'commit T ยังกู้คืนได้ด้วย `git reflog` ในหน้าถัดไป ไฟล์ใหม่ที่ไม่เคย `git add` มักไม่ถูกลบ แต่ถ้าชื่อซ้ำกับไฟล์ใน commit ปลายทางจะถูกเขียนทับ',
    'commit D เป็นงานทดลองที่ควรอยู่ใน branch อื่น จึงต้องการย้าย ไม่ใช่ทิ้ง',
    '`git branch` สร้าง branch ใหม่ที่ commit ปัจจุบันโดยไม่ย้าย HEAD ขณะนี้ `main` และ `area-map` ชี้ commit D ทั้งคู่',
    'เฉพาะ `main` ที่ถอยกลับไป commit 6 ส่วน D ยังมี `area-map` ชี้อยู่ ใช้ `git switch area-map` เพื่อทำงานต่อได้',
]
CAPTIONS = [
    'เริ่มตัวอย่างใหม่: commit T ผิดหนึ่งบรรทัด อีกบรรทัดที่ผิดยังไม่ได้ stage',
    'ตรวจด้วย git status ก่อน แล้วใช้ --hard ตามด้วยรหัสของ commit ปลายทาง',
    'ทั้งสามพื้นที่กลับไปเหมือน commit 6 งานที่ผิดถูกทิ้งทั้งหมด',
    'อีกกรณี: งานใน commit D ดีแล้ว แต่ commit ลง main โดยไม่ตั้งใจ',
    'สร้าง branch ใหม่ให้ชี้ commit D ไว้ก่อน',
    'แล้วจึงถอย main กลับ งานใน commit D ยังอยู่ที่ area-map',
]
STEPS = 7


def render(step):
    number = int(__name__[-2:])
    if step == 1:
        return subject(3, number, 'reset')
    body = discard(step-1) if step < 5 else move(step-4)
    return page(TITLE, number, step, STEPS, 3, body, CAPTIONS[step-2], 'reset', ROWS)

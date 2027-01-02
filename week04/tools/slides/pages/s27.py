from art import header, takeaway
from divider import subject
from tags import fix

TITLE = 'การแก้ไข version ที่ส่งมอบแล้ว'
QUESTION = 'หาก commit ไปแล้วโดยไม่ได้สร้าง branch ควรทำอย่างไร'
ANSWER = 'ใช้ git branch ตามด้วยชื่อ branch และรหัส commit เพื่อให้มี branch อ้างอิง โดยค้นหารหัสได้จากข้อความเตือนของ Git หรือ git reflog'
HINT_ABOUT = 'ศึกษาการแก้ไข version ที่ส่งมอบแล้ว ขณะที่ `main` มีการพัฒนาต่อไปแล้ว'
HINT_STEPS = [
    'เรื่องที่ห้า: ใช้ทุกอย่างที่เรียนในหัวข้อนี้ร่วมกัน คือ tag, branch และงานที่พักไว้ใน stash',
    'ชื่อใน `README.md` ผิดมาตั้งแต่ `v1.0` ส่วน `main` มีงานใน commit N ที่ยังไม่พร้อมส่งมอบ จึงแก้บน `main` แล้วส่งเลยไม่ได้',
    '`-c` สร้างและย้ายไปยัง branch ใหม่ที่ commit R ให้ผลเหมือน `git switch --detach v1.0` แล้วใช้ `git switch -c fix-v1.0` ตามลำดับใน LAB 4',
    '`sed` เปลี่ยนชื่อใน `README.md` ก่อน `git add` และ commit การแก้ไขจึงอยู่ใน F ซึ่งต่อจาก R โดยตรง',
    'เลขท้ายของ MAJOR.MINOR.PATCH ระบุรุ่นแก้ไข จึงตั้งชื่อ `v1.0.1` ให้ commit F ส่วน `v1.0` ยังชี้ R',
    'การแก้ไขอยู่ใน branch `fix-v1.0` เท่านั้น หากไม่นำกลับมา version ถัดไปจะผิดเหมือนเดิม',
    'M คือ merge commit ที่รวมงานจาก N กับการแก้ไขจาก F ชื่อใน `README.md` ถูกต้องแล้ว งานที่พักไว้ยังอยู่ใน stash',
    '`10900 Chatuchak` กลับมาใน Working Directory โดย `main` ยังชี้ M เมื่อทำงานเสร็จให้ commit แล้วส่ง branch และ tag ด้วย `git push origin main v1.0.1`',
]
CAPTIONS = [
    'งานยังพักอยู่ใน stash (หน้า 26 ขั้น 6) ต้องแก้ v1.0 ให้ลูกค้าก่อน',
    'สร้าง branch จาก v1.0 ก่อนแก้ไข',
    'ใช้ sed แก้ชื่อใน README.md แล้ว git add และ commit ได้ F',
    'กำหนดเป็น v1.0.1 พร้อมส่งให้ลูกค้า',
    'กลับมาที่ main ข้อผิดพลาดเดิมยังอยู่',
    'merge กลับเข้า main เพื่อให้ version ถัดไปถูกต้องด้วย',
    'ใช้ git stash pop นำงานที่พักไว้กลับมาทำต่อบน main',
]
STEPS = 8


def render(step):
    number = int(__name__[-2:])
    if step == 1:
        return subject(5, number, 'tag')
    a = header(TITLE, number, 960, 62, f'{step}/{STEPS}')
    return a + fix(step-1) + takeaway(CAPTIONS[step-2], 1400, 36, .78)

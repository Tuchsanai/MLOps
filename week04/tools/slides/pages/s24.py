from art import header, takeaway
from divider import subject
from tags import compare

TITLE = 'การเปรียบเทียบสอง version'
QUESTION = 'เหตุใดผลของ git log จึงไม่มี commit 6'
ANSWER = 'commit 6 คือ v0.1 ซึ่งเป็นจุดเริ่มต้นของช่วง จึงไม่รวมอยู่ในผล'
HINT_ABOUT = 'ศึกษาการเปรียบเทียบสอง version ด้วยชื่อ tag ทั้งในระดับ commit และระดับไฟล์'
HINT_STEPS = [
    'เรื่องที่สอง: เมื่อมีชื่อ version แล้ว ใช้ชื่อแทนรหัส commit ได้ในทุกคำสั่ง',
    '`v0.1` คือ commit 6 และ `v1.0` คือ commit R ต่อไปจะดูว่าระหว่างสองจุดนี้มีอะไรเกิดขึ้น',
    'เครื่องหมาย `..` กำหนดช่วงจาก version ก่อนหน้าไปยัง version ใหม่ ผลลัพธ์เรียงจาก commit ล่าสุด',
    '`git diff` เปรียบเทียบเนื้อหาไฟล์ของสองจุดโดยตรง ผลของ commit 8 และ R หักล้างกัน จึงไม่ปรากฏ `clean.py`',
]
CAPTIONS = [
    'v0.1 กับ v1.0 ต่างกันอย่างไร',
    'git log แสดง commit ที่เพิ่มขึ้น 4 รายการ',
    'git diff --stat แสดงไฟล์ที่ต่างกัน คือ postcodes.txt ไฟล์เดียว',
]
STEPS = 4


def render(step):
    number = int(__name__[-2:])
    if step == 1:
        return subject(2, number, 'tag')
    return header(TITLE, number, 950, 68, f'{step}/{STEPS}') + compare(step-1) + takeaway(CAPTIONS[step-2], 1400, 36, .78)

from cases import page
from divider import subject
from pages.s22 import ROWS
from tags import send

TITLE = 'การส่ง tag ไปยัง GitHub'
QUESTION = 'git push ตามปกติส่ง tag ไปยัง GitHub ด้วยหรือไม่'
ANSWER = 'ไม่ส่ง ต้องระบุชื่อ tag หรือใช้ --tags'
HINT_ABOUT = 'สองแถวสุดท้ายของตาราง: ส่ง tag ไปยัง GitHub ซึ่งไม่รวมอยู่ใน `git push` ตามปกติ'
HINT_STEPS = [
    'เรื่องที่สาม: tag ที่สร้างไว้ยังอยู่เฉพาะในเครื่อง ผู้ร่วมงานจึงยังไม่เห็น',
    'ข้อความ `Everything up-to-date` หมายถึง commit ตรงกันแล้ว แต่ไม่ได้กล่าวถึง tag',
    '`origin` คือชื่อของ repository บน GitHub ตามด้วยชื่อ tag ที่ต้องการส่ง',
    'ข้อความ `[new tag]` ปรากฏเฉพาะ `v1.0` ส่วน `v0.1` ยังอยู่ในเครื่องเท่านั้น การส่งคือการคัดลอก tag ในเครื่องจึงยังอยู่',
    '`--tags` ใช้เมื่อต้องการส่งทุก tag โดยไม่ต้องระบุชื่อ ควรตรวจรายชื่อด้วย `git tag` ก่อน',
    'Git ส่งเฉพาะ tag ที่ GitHub ยังไม่มี ข้อความจึงแสดง `v0.1` เพียงรายการเดียว ก้องรับ tag ได้ด้วย `git pull`',
]
CAPTIONS = [
    'ใช้ git push ตามปกติแล้ว แต่ tag ไม่ถูกส่งไปด้วย',
    'ระบุชื่อ tag เพื่อส่งทีละ version',
    'GitHub ได้รับเฉพาะ v1.0 ที่ระบุ',
    'ใช้ --tags เพื่อส่งทุก tag ที่เหลือ',
    'GitHub มี tag ครบทั้งสอง version แล้ว',
]
STEPS = 6


def render(step):
    number = int(__name__[-2:])
    if step == 1:
        return subject(3, number, 'tag')
    return page(TITLE, number, step, STEPS, 4 if step < 5 else 5, send(step-1), CAPTIONS[step-2], 'tag', ROWS)

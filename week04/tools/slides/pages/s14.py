from cases import page
from divider import subject
from pages.s10 import ROWS
from resets import recover

TITLE = 'การกู้คืน commit'
QUESTION = 'git reflog ช่วยกู้คืนการแก้ไขที่ยังไม่ได้ commit ได้หรือไม่'
ANSWER = 'ไม่ได้ เพราะบันทึกเฉพาะ commit ที่ HEAD เคยชี้ และข้อมูลนี้อยู่ในเครื่องเท่านั้น ไม่ถูกส่งไปยัง GitHub'
HINT_ABOUT = 'สองแถวสุดท้ายใช้ตำแหน่งที่ `origin/main` ชี้หรือรหัสจาก `git reflog` เพื่อให้ `main` กลับไปชี้ commit เดิม'
HINT_STEPS = [
    'เรื่องที่สี่: commit ที่หลุดจาก history ยังอยู่ใน Git ระยะหนึ่ง จึงนำกลับมาได้ถ้าทราบว่าอยู่ที่ใด',
    'กรณีนี้ commit 6 เคย push ไว้แล้ว `origin/main` คือตำแหน่งล่าสุดของ `main` บน GitHub ที่เครื่องนี้ทราบ',
    'หากผู้อื่น push เพิ่ม ให้ใช้ `git fetch` เพื่ออัปเดต `origin/main` ก่อน ตรวจด้วย `git status` และเก็บงานค้างไว้ก่อนใช้ `--hard`',
    '`main` และ `origin/main` ชี้ commit 6 ตรงกัน ไฟล์ในโฟลเดอร์จึงกลับมาครบด้วย',
    'กรณีนี้ไม่เคย push จึงไม่มี `origin/main` ให้อ้างอิง ส่วน `git log` เริ่มแสดงจาก commit ที่ `main` ชี้ ซึ่งขณะนี้คือ commit 5',
    '`HEAD@{1}` คือตำแหน่งของ HEAD ก่อนการย้ายครั้งล่าสุด รหัสหน้าบรรทัดคือรหัสของ commit 6 Git เก็บรายการนี้ไว้ช่วงหนึ่งเท่านั้น',
    'ตรวจด้วย `git status` ก่อนใช้รหัสที่พบกับ `git reset --hard` เพราะการกู้ commit วิธีนี้เขียนทับงานค้างในไฟล์ที่ Git ติดตามด้วย',
    'commit 6 กลับมาด้วยรหัสเดิม เพราะเป็น commit เดิมที่ `main` กลับมาชี้อีกครั้ง',
]
CAPTIONS = [
    'อีกกรณีหนึ่ง: push commit 6 แล้ว แต่ main ในเครื่องถอยไปที่ commit 5',
    'ใช้ origin/main เป็นปลายทาง',
    'main กลับมาตรงกับ GitHub ที่ commit 6',
    'ถ้าไม่เคย push: git log ไม่แสดง commit 6 และไม่มี origin/main ให้ใช้',
    'git reflog บันทึกการย้ายของ HEAD ในเครื่องนี้ จึงพบรหัสของ commit 6',
    'ย้าย main กลับไปยังรหัสที่พบ',
    'commit 6 และไฟล์กลับมาเหมือนเดิม',
]
STEPS = 8


def render(step):
    number = int(__name__[-2:])
    if step == 1:
        return subject(4, number, 'reset')
    github = step < 5
    body = recover(step-1 if github else step-4, github)
    return page(TITLE, number, step, STEPS, 4 if github else 5, body, CAPTIONS[step-2], 'reset', ROWS, fit=False)

"""The closing page."""
from deck import group,table
group('05 สรุป')
table('สรุปทั้งบท: ถามตัวเอง 5 ข้อนี้ทุกครั้งที่ทำงาน','',['ถามตัวเอง','คำสั่งที่ใช้','ฝึกใน'],[
 ['ตอนนี้ HEAD อยู่ที่ไหน','`git status` หรือ `git branch`','LAB 1'],['จะทดลองของใหม่ไหม','`git switch -c ชื่อ` ก่อนแก้ไฟล์','LAB 1, 2'],['ผลไม่ดี จะทิ้งงานไหม','`git switch main` แล้ว `git branch -D ชื่อ`','LAB 2'],
 ['ผลดี จะรวมงานอย่างไร','`git switch main` แล้ว `git merge ชื่อ`','LAB 3'],['merge แล้วชนกัน','แก้ไฟล์ → รัน → `git add ไฟล์ที่แก้` → `git commit`','LAB 4']],
 'วงจรของทุกงาน: สร้าง branch → commit → merge → รันตรวจ → ลบ branch','คำสั่งไหนในบทนี้ย้าย HEAD','`git switch` และ `git checkout` ส่วน `git branch` ไม่ย้าย และ `git commit` กับ `git merge` เลื่อน branch ที่ HEAD ชี้อยู่')

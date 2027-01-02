# Week 04 · Undoing Changes และ Versioning ใน Git

มินรับช่วงโปรแกรมอ่านรหัสไปรษณีย์จากลายมือต่อจากก้อง ระหว่างทางเผลอลบไฟล์ commit ผิด และส่งงานที่พังให้ทีม แต่ละเรื่องแก้ด้วยคำสั่งคนละตัว บทนี้สอนให้เลือกคำสั่งได้ถูก โดยถามตัวเองข้อเดียวว่า **งานที่พลาดไปถึงไหนแล้ว**

![ซองจดหมายจ่าหน้า 10520 แต่ไปอยู่ใต้ป้าย 10530 มินกับก้องช่วยกันหาสาเหตุ](02_LAB3/images/lab3-scene.png)

## วัตถุประสงค์

เมื่อจบสัปดาห์นี้ ผู้เรียนจะสามารถ

1. กู้คืนไฟล์ที่ลบ เขียนทับ หรือ `git add` ผิดด้วย `git restore` (LAB 1)
2. แก้ รวม แยก ย้าย และกู้คืน commit ที่ยังไม่ได้ push ด้วย `git reset` และ `git reflog` (LAB 2)
3. หา commit ที่เป็นสาเหตุ แล้วยกเลิกด้วย `git revert` โดยงานของผู้ร่วมงานไม่หาย (LAB 3)
4. กำหนด version ด้วย `git tag` พักงานด้วย `git stash` และแก้ไข version เก่าได้ถูกวิธี (LAB 4)

## เลือกคำสั่งจากคำถามเดียว

| งานที่พลาดไปถึงไหนแล้ว | ใช้ | history เปลี่ยนหรือไม่ | ฝึกใน |
|---|---|---|---|
| แก้หรือลบไฟล์ ยังไม่ `add` | `git restore ไฟล์` | ไม่ | LAB 1 |
| `add` แล้ว ยังไม่ commit | `git restore --staged ไฟล์` | ไม่ | LAB 1 |
| commit แล้ว ยังไม่ push | `git reset` | commit ไม่อยู่ใน branch แล้ว | LAB 2 |
| push แล้ว เพื่อนดึงไปแล้ว | `git revert` | มี commit เพิ่มหนึ่งตัว | LAB 3 |
| ผิดใน version ที่ส่งมอบแล้ว | สร้าง branch จาก tag แล้วออก version แก้ไข | มี commit และ tag เพิ่ม | LAB 4 |

## เรียนตามลำดับนี้

เปิดสไลด์ [Week04_Git_Slides.html](Week04_Git_Slides.html) ในเบราว์เซอร์ คลิกบนสไลด์หรือใช้ลูกศรซ้ายขวาเปลี่ยนขั้นและเปลี่ยนหน้า กด `H` หรือปุ่ม **Hint** เปิดปิดคำอธิบายของหน้านั้น กด `O` ดูสารบัญ และกด `N` ดูคำถามกับแนวตอบ ในส่วน LAB หลายหน้าปิดคำตอบไว้ก่อน ให้ลองทายแล้วค่อยกดต่อ

สไลด์แบ่งเป็นสองส่วนที่ใช้สีต่างกัน

- **[ส่วนที่ 1 ทฤษฎี หน้า 2–28](Week04_Git_Slides.html#2)** สีชมพู มี 4 หัวข้อ คือ restore, reset, revert และ tag ตรงกับ LAB 1–4 ทุกหัวข้อเริ่มด้วยตารางรูปแบบการใช้งาน แล้วตามด้วยตัวอย่างที่แสดงสถานะเริ่มต้น คำสั่ง และผลลัพธ์ในภาพเดียว
- **[ส่วนที่ 2 ปฏิบัติการ (LAB) หน้า 29–52](Week04_Git_Slides.html#29)** สีเขียวอมฟ้า เดินตามคู่มือทีละขั้น [หน้า 30](Week04_Git_Slides.html#30) บอกว่าแต่ละ LAB ใช้ทฤษฎีหน้าใด กดที่หัวข้อเพื่อกลับไปทบทวนได้

เรียนส่วนที่ 1 ก่อน แล้วจึงทำ LAB ทุก LAB ทำต่อกันในโฟลเดอร์ `/workspace/digit-lab` ของ `devtools` ให้ทำตามลำดับ 1 → 4

| ทฤษฎี (สไลด์) | เดินตาม LAB (สไลด์) | คู่มือ | ขั้น | เรื่อง | จดหมายถูกอ่านเป็น | อ่านผิดจาก 540 ตัว |
|---|---|---|---|---|---|---|
| [4–8](Week04_Git_Slides.html#4) | [31–34](Week04_Git_Slides.html#31) | [LAB 1](00_LAB1/README.md) | 6 | กู้คืนไฟล์ด้วย `git restore` | 10520 ลาดกระบัง | 6 |
| [9–14](Week04_Git_Slides.html#9) | [35–39](Week04_Git_Slides.html#35) | [LAB 2](01_LAB2/README.md) | 5 | จัดระเบียบ commit ด้วย `git reset` | 10520 ลาดกระบัง | 6 |
| [15–20](Week04_Git_Slides.html#15) | [40–45](Week04_Git_Slides.html#40) | [LAB 3](02_LAB3/README.md) | 8 | ยกเลิก commit ที่ push แล้วด้วย `git revert` | 10530 หนองจอก → 10520 ลาดกระบัง | 56 → 5 |
| [21–27](Week04_Git_Slides.html#21) | [46–49](Week04_Git_Slides.html#46) | [LAB 4](03_LAB4/README.md) | 8 | กำหนด version ด้วย `git tag` แล้วแก้ไข version เก่า | 10520 ลาดกระบัง | 5 |

ตารางรูปแบบการใช้งานของแต่ละคำสั่ง: [git restore](Week04_Git_Slides.html#5) · [git reset](Week04_Git_Slides.html#10) · [git revert](Week04_Git_Slides.html#16) · [git tag](Week04_Git_Slides.html#22) · [git stash](Week04_Git_Slides.html#26) · [การเลือกคำสั่งตามสถานะของงาน](Week04_Git_Slides.html#28)

ต้นคู่มือทุก LAB มีตารางบอกว่ารูปแบบคำสั่งแต่ละแถวของทฤษฎีฝึกในขั้นใด และท้ายขั้นมีลิงก์กลับไปยังสไลด์ที่เกี่ยวข้อง

ทุก LAB เริ่มด้วยการล็อกอินเข้า `devtools` จาก Windows PowerShell

```powershell
ssh -p 2222 root@localhost
```

ขั้นที่พิมพ์คำสั่งมี GIF และผลรันจริงให้เทียบ รหัส commit ที่คุณทำเองจะต่างจากในคู่มือ ให้เทียบข้อความและลำดับแทน

> ถ้าทำพลาดจนไม่รู้ว่าอยู่ตรงไหน ให้พิมพ์ `git status` กับ `git log --oneline --graph --all` ก่อนเสมอ ถ้าอยากเริ่มใหม่ทั้งหมด ให้เปลี่ยนชื่อโฟลเดอร์เดิมเก็บไว้ด้วย `mv /workspace/digit-lab /workspace/digit-lab-old` แล้วเริ่ม LAB 1 อีกครั้ง

<a id="exercise"></a>

## แบบฝึกหัดท้ายบท

แต่ละข้อไม่บอกคำสั่ง (มีในสไลด์[หน้า 51](Week04_Git_Slides.html#51) ด้วย) ให้ถามก่อนว่า **งานที่พลาดไปถึงไหนแล้ว** แล้วเลือกเอง

1. แก้ `reader.py` ไปหลายบรรทัดแล้วรันไม่ได้ ยังไม่ได้ `git add` ต้องการเริ่มใหม่จากของเดิม
2. สั่ง `git add .` แล้วเห็น `password.txt` อยู่ใต้ `Changes to be committed`
3. commit ไป 4 ครั้งในเครื่อง ข้อความเป็น `test` ทั้งหมด ต้องการส่งให้ทีมเป็น commit เดียว
4. commit เมื่อวานทำให้โปรแกรมอ่านผิด push ไปแล้ว และเพื่อนทำงานต่อไปอีก 2 commit
5. กำลังแก้ไฟล์ค้างอยู่ แล้วต้องไปแก้ไขข้อผิดพลาดใน `v1.0` ที่ลูกค้าใช้

<details><summary>เฉลย</summary>

| ข้อ | ไปถึงไหนแล้ว | คำสั่ง |
|---|---|---|
| 1 | อยู่ในไฟล์ | `git diff` ดูก่อน แล้ว `git restore reader.py` |
| 2 | อยู่ใน staging | `git restore --staged password.txt` แล้วใส่ชื่อไฟล์ใน `.gitignore` |
| 3 | commit แล้ว ยังไม่ push | `git reset --soft HEAD~4` แล้ว `git commit` ครั้งเดียว |
| 4 | push แล้ว | `git log` หารหัส แล้ว `git revert รหัส` และ `git push` |
| 5 | version ที่ส่งมอบแล้ว และมีงานค้าง | `git stash` → `git switch --detach v1.0` → `git switch -c fix-v1.0` → แก้และ commit → `git tag -a v1.0.1` → merge เข้า `main` → `git stash pop` |

</details>

## อ่านต่อ

- [git restore](https://git-scm.com/docs/git-restore) · [git reset](https://git-scm.com/docs/git-reset) · [git revert](https://git-scm.com/docs/git-revert) · [git tag](https://git-scm.com/docs/git-tag) · [git stash](https://git-scm.com/docs/git-stash)
- [Pro Git · Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)

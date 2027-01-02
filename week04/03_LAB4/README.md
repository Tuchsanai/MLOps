# LAB 4 · กำหนด version ด้วย git tag แล้วแก้ไขข้อผิดพลาดใน version เก่า

[← LAB 3](../02_LAB3/README.md) · [Week 04](../README.md)

## วัตถุประสงค์

โปรแกรมพร้อมส่งให้ไปรษณีย์ใช้แล้ว ทีมจึงกำหนดเป็น `v1.0` ต่อมาขณะที่มินทำ version ถัดไปอยู่ ไปรษณีย์แจ้งว่าชื่อเขตหนึ่งสะกดผิดใน `v1.0` มินต้องพักงานที่ค้าง กลับไปแก้ version ที่ลูกค้าใช้ แล้วกลับมาทำงานเดิมต่อ

![มินผูกป้าย v1.0 กับกล่อง ก้องถือกล่องที่ติดป้าย v1.0.1](images/lab4-scene.png)

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. กำหนด version ด้วย `git tag` ทั้ง commit ปัจจุบันและ commit เก่า เปรียบเทียบสอง version แล้วส่งขึ้น GitHub
2. พักงานด้วย `git stash` นำกลับมา และลบรายการที่ไม่ต้องการ
3. ย้าย `HEAD` ไป version เก่า แล้ว commit ต่อจากตรงนั้นได้ถูกวิธี
4. ออก version แก้ไข `v1.0.1` และนำการแก้ไขกลับเข้า `main`

## ทฤษฎีที่ใช้ในแล็บนี้

**tag** คือชื่อที่กำกับ commit หนึ่งตัวและ**ไม่เลื่อน** ต่างจาก branch ที่เลื่อนตาม commit ใหม่ จึงเหมาะกับการกำหนด version ที่ส่งมอบแล้ว

ทุกรูปแบบในตารางนี้มีขั้นให้ฝึกครบ

| รูปแบบคำสั่ง | ใช้เมื่อ | สไลด์ | ฝึกในขั้น |
|---|---|---|---|
| `git tag -a <name> -m "<message>"` | กำหนด version ให้ commit ปัจจุบัน | [23](../Week04_Git_Slides.html#23) | 1ข, 6ค |
| `git tag -a <name> -m "<message>" <commit>` | กำหนด version ให้ commit เก่า | [23](../Week04_Git_Slides.html#23) | 1ค |
| `git tag` และ `git tag -n` | แสดงชื่อ tag ทั้งหมด `-n` แสดงข้อความด้วย | [23](../Week04_Git_Slides.html#23) | 1ค, 3ข |
| `git log v0.1..v1.0` และ `git diff v0.1 v1.0` | เปรียบเทียบสอง version | [24](../Week04_Git_Slides.html#24) | 2 |
| `git push origin --tags` | ส่งทุก tag ไปยัง GitHub | [25](../Week04_Git_Slides.html#25) | 3ก |
| `git push origin <name>` | ส่ง tag ที่ระบุ | [25](../Week04_Git_Slides.html#25) | 7ฉ |
| `git stash`, `git stash list`, `git stash pop` | พักงาน ดูรายการ และนำกลับมา | [26](../Week04_Git_Slides.html#26) | 4ค, 7ง |
| `git stash -u` และ `git stash drop` | พักไฟล์ใหม่ด้วย และลบรายการที่พักไว้ | [26](../Week04_Git_Slides.html#26) | 8 |
| `git switch -c <branch>` จาก version เก่า | แก้ไข version ที่ส่งมอบแล้ว | [27](../Week04_Git_Slides.html#27) | 6ก |

| เลขใน `v1.0.1` | เพิ่มเมื่อ |
|---|---|
| ตัวแรก `1` (MAJOR) | เปลี่ยนจนของเดิมใช้ต่อไม่ได้ |
| ตัวกลาง `0` (MINOR) | เพิ่มความสามารถใหม่ |
| ตัวท้าย `1` (PATCH) | แก้ไขข้อผิดพลาด |

## ภาพรวมของแล็บ

![ภาพรวม LAB 4 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 กำหนด version · 3 ลูกค้าแจ้งข้อผิดพลาด · 4 ออก version แก้ไข · 5 กลับ main](images/lab4-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 8 ขั้น ทำต่อในโฟลเดอร์ `/workspace/digit-lab` จาก LAB 3

| ส่วนในภาพ | ทำอะไร | ทำในขั้น |
|---|---|---|
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วเข้าโฟลเดอร์ `digit-lab` | เริ่มแล็บ, 1ก |
| 2 · กำหนด version | กำหนด `v1.0` และ `v0.1` เปรียบเทียบ แล้วส่ง tag | 1–3 |
| 3 · ลูกค้าแจ้งข้อผิดพลาด | มีงานค้างอยู่ จึงพักด้วย `git stash` แล้วไปที่ `v1.0` | 4–5 |
| 4 · ออก version แก้ไข | สร้าง branch จาก version เก่า แก้ แล้วกำหนด `v1.0.1` | 6 |
| 5 · กลับ main | นำการแก้ไขเข้า `main` และจัดการงานที่พักไว้ | 7–8 |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 3 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

## 1. กำหนด version ที่จะส่งมอบ

**สถานการณ์:** ทีมต้องการชื่อที่จำง่ายแทนรหัส commit ทั้งของงานปัจจุบัน และของงานชุดแรกที่ก้องทำไว้

![v0.1 กำกับ commit 6 และ v1.0 กำกับ commit 20 ซึ่งเป็นตำแหน่งเดียวกับ main](images/lab4-graph1.png)

**ก. ตรวจก่อนกำหนด version**

```bash
cd /workspace/digit-lab
git status
python reader.py
python check.py
```

![LAB 4 ขั้น 1ก ตรวจก่อนกำหนด version](images/lab4-01a.gif)

```text
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 5 of 540 digits
$ python check.py
Postcodes OK
11 areas
```

ต้องไม่มีงานค้าง และโปรแกรมต้องทำงานถูกต้อง จึงเป็น version ที่พร้อมส่งมอบ

**ข. กำหนด v1.0 ให้ commit ปัจจุบัน**

`-a` เก็บชื่อผู้กำหนดและวันที่ไว้ด้วย ส่วน `-m` คือข้อความอธิบาย version

```bash
git tag -a v1.0 -m "First version for the post office"
git log --oneline -2
```

![LAB 4 ขั้น 1ข กำหนด v1.0 ให้ commit ปัจจุบัน](images/lab4-01b.gif)

```text
$ git tag -a v1.0 -m "First version for the post office"
$ git log --oneline -2
880d680 (HEAD -> main, tag: v1.0, origin/main, origin/HEAD) Drop only very light ink
ddd3583 Reapply "Keep dark ink only"
```

`tag: v1.0` ขึ้นอยู่ข้าง `main` ที่ commit เดียวกัน

**ค. กำหนด v0.1 ให้ commit เก่าของก้อง**

ใส่รหัส commit ต่อท้าย รหัสนี้เป็นของก้อง จึงตรงกันทุกเครื่อง

```bash
git tag -a v0.1 -m "Version from Kong" e39464d
git tag -n
```

![LAB 4 ขั้น 1ค กำหนด v0.1 ให้ commit เก่าของก้อง](images/lab4-01c.gif)

```text
$ git tag -a v0.1 -m "Version from Kong" e39464d
$ git tag -n
v0.1            Version from Kong
v1.0            First version for the post office
```

**ตรวจผล** `git tag -n` แสดงทั้งสอง version พร้อมข้อความ

**ทบทวนทฤษฎี** [สไลด์หน้า 23](../Week04_Git_Slides.html#23)

## 2. เปรียบเทียบสอง version

**สถานการณ์:** ไปรษณีย์ถามว่า `v1.0` เปลี่ยนจาก `v0.1` อย่างไร

**ก. จาก v0.1 ถึง v1.0 มีอะไรเพิ่ม**

`v0.1..v1.0` หมายถึง commit ที่อยู่ใน `v1.0` แต่ไม่อยู่ใน `v0.1`

```bash
git log --oneline v0.1..v1.0
git diff --stat v0.1 v1.0
```

![LAB 4 ขั้น 2ก จาก v0.1 ถึง v1.0 มีอะไรเพิ่ม](images/lab4-02a.gif)

```text
$ git log --oneline v0.1..v1.0
880d680 (HEAD -> main, tag: v1.0, origin/main, origin/HEAD) Drop only very light ink
ddd3583 Reapply "Keep dark ink only"
b03bc09 Revert "Explain postcodes file"
bacf066 Revert "Keep dark ink only"
f7bd365 Add Bangkok Noi
933f8a6 Add Thung Kru
71b141e Keep dark ink only
cefd48a Count areas in check
fb2dd8b Add Bang Na
35a5f36 Add three more areas
68884da Add postcode check
22034dd Add Phaya Thai
a0b5544 Explain postcodes file
ce1bbec Add Khlong Toei
$ git diff --stat v0.1 v1.0
 README.md     | 1 +
 check.py      | 5 +++++
 clean.py      | 1 +
 postcodes.txt | 8 ++++++++
 4 files changed, 15 insertions(+)
```

**ตรวจผล** `git log` แสดง 14 commit คือ commit 7 ถึง 20 ส่วน `git diff --stat` แสดง 4 ไฟล์ที่ต่างกัน

> ตัวอย่างในสไลด์หน้า 24 แสดง 4 commit และ 1 ไฟล์ เพราะโครงการตัวอย่างในทฤษฎีสั้นกว่า คำสั่งเหมือนกัน

**ทบทวนทฤษฎี** [สไลด์หน้า 24](../Week04_Git_Slides.html#24)

## 3. ส่ง tag ขึ้น GitHub

**สถานการณ์:** tag ที่สร้างไว้ยังอยู่ในเครื่องของมินเท่านั้น

**ก. git push ปกติไม่ส่ง tag**

```bash
git push
git push origin --tags
```

![LAB 4 ขั้น 3ก git push ปกติไม่ส่ง tag](images/lab4-03a.gif)

```text
$ git push
Everything up-to-date
$ git push origin --tags
Enumerating objects: 2, done.
Counting objects: 100% (2/2), done.
Delta compression using up to 32 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (2/2), 317 bytes | 317.00 KiB/s, done.
Total 2 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/OWNER/digit-lab.git
 * [new tag]         v0.1 -> v0.1
 * [new tag]         v1.0 -> v1.0
```

คำสั่งแรกแสดงว่าไม่มีอะไรใหม่ ต้องระบุ tag ด้วยจึงจะส่ง โดย `--tags` ส่งทุก tag ส่วนการส่งเฉพาะ tag ที่ระบุชื่อจะฝึกในขั้น 7ฉ

**ข. ก้องรับ tag**

```bash
cd /workspace/kong/digit-lab
git pull
git tag
```

![LAB 4 ขั้น 3ข ก้องรับ tag](images/lab4-03b.gif)

```text
$ git pull
remote: Enumerating objects: 14, done.
remote: Counting objects: 100% (14/14), done.
remote: Compressing objects: 100% (8/8), done.
remote: Total 11 (delta 3), reused 11 (delta 3), pack-reused 0 (from 0)
Unpacking objects: 100% (11/11), 1.31 KiB | 672.00 KiB/s, done.
From https://github.com/OWNER/digit-lab
   bacf066..880d680  main       -> origin/main
 * [new tag]         v0.1       -> v0.1
 * [new tag]         v1.0       -> v1.0
Updating bacf066..880d680
Fast-forward
 README.md | 1 -
 clean.py  | 1 +
 2 files changed, 1 insertion(+), 1 deletion(-)
$ git tag
v0.1
v1.0
```

**ตรวจผล** ก้องมี `v0.1` และ `v1.0` เหมือนมิน

**ทบทวนทฤษฎี** [สไลด์หน้า 25](../Week04_Git_Slides.html#25)

## 4. พักงานที่ค้างด้วย git stash

**สถานการณ์:** มินกำลังทำ version ถัดไป ไปรษณีย์แจ้งว่า `10140` ใน `v1.0` สะกดผิด แต่มีงานที่ยังไม่ได้ commit ค้างอยู่

![main เลื่อนจาก commit 20 ไป commit 21 ส่วน v1.0 ยังกำกับ commit 20](images/lab4-graph4.png)

**ก. มินทำงานต่อบน main**

```bash
cd /workspace/digit-lab
echo '10240 Bang Kapi' >> postcodes.txt
git add postcodes.txt
git commit -m "Add Bang Kapi"
git log --oneline -2
```

![LAB 4 ขั้น 4ก มินทำงานต่อบน main](images/lab4-04a.gif)

```text
$ echo '10240 Bang Kapi' >> postcodes.txt
$ git add postcodes.txt
$ git commit -m "Add Bang Kapi"
[main 5cd60c7] Add Bang Kapi
 1 file changed, 1 insertion(+)
$ git log --oneline -2
5cd60c7 (HEAD -> main) Add Bang Kapi
880d680 (tag: v1.0, origin/main, origin/HEAD) Drop only very light ink
```

`main` เลื่อนไปแล้ว แต่ `v1.0` **อยู่ที่เดิม**

**ข. ย้ายไป v1.0 ทั้งที่มีงานค้าง**

```bash
echo '10150 Bang Khun Thian' >> postcodes.txt
git switch --detach v1.0
```

![LAB 4 ขั้น 4ข ย้ายไป v1.0 ทั้งที่มีงานค้าง](images/lab4-04b.gif)

```text
$ echo '10150 Bang Khun Thian' >> postcodes.txt
$ git switch --detach v1.0
error: Your local changes to the following files would be overwritten by checkout:
	postcodes.txt
Please commit your changes or stash them before you switch branches.
Aborting
```

Git **ไม่ยอมให้ย้าย** เพราะ `postcodes.txt` ที่แก้ค้างไว้จะถูกเขียนทับ และแนะนำให้ commit หรือ stash ก่อน

**ค. พักงานไว้**

![มินเก็บกระดาษ 10150 ลงในลิ้นชัก git stash โต๊ะทำงานจึงว่าง](images/lab4-stash.jpg)

```bash
git stash
git status
git stash list
```

![LAB 4 ขั้น 4ค พักงานไว้](images/lab4-04c.gif)

```text
$ git stash
Saved working directory and index state WIP on main: 5cd60c7 Add Bang Kapi
$ git status
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
$ git stash list
stash@{0}: WIP on main: 5cd60c7 Add Bang Kapi
```

**ตรวจผล** ขึ้น `working tree clean` ส่วนงานที่ค้างเก็บไว้ที่ `stash@{0}`

**ทบทวนทฤษฎี** [สไลด์หน้า 26 ขั้น 1–4 และ 6](../Week04_Git_Slides.html#26)

## 5. ย้าย HEAD ไป version ที่ลูกค้าใช้

**สถานการณ์:** ไม่มีงานค้างแล้ว จึงย้ายไปดูข้อผิดพลาดใน `v1.0` ได้

![HEAD ชี้ commit 20 ที่มี v1.0 กำกับโดยตรง ไม่ผ่าน branch ส่วน main อยู่ที่ commit 21](images/lab4-graph5.png)

**ก. ไปที่ v1.0 แล้วดูข้อผิดพลาด**

`grep` ค้นหาบรรทัดที่มีข้อความที่ระบุ

```bash
git switch --detach v1.0
git status
grep 10140 postcodes.txt
```

![LAB 4 ขั้น 5ก ไปที่ v1.0 แล้วดูข้อผิดพลาด](images/lab4-05a.gif)

```text
$ git switch --detach v1.0
HEAD is now at 880d680 Drop only very light ink
$ git status
HEAD detached at v1.0
nothing to commit, working tree clean
$ grep 10140 postcodes.txt
10140 Thung Kru
```

**ตรวจผล** `HEAD detached at v1.0` แปลว่า `HEAD` ชี้ commit โดยตรง ไม่ได้อยู่บน branch ใด และชื่อเขตที่ถูกต้องคือ `Thung Khru`

## 6. แก้ไข แล้วออก version ใหม่

**สถานการณ์:** ถ้า commit ใน detached HEAD เลย จะไม่มี branch ใดชี้ commit ใหม่ จึงต้องสร้าง branch ก่อน

![fix-v1.0 แตกจาก commit 20 ไปยัง commit F ที่มี v1.0.1 กำกับ ส่วน main อยู่ที่ commit 21 แยกกัน](images/lab4-graph6.png)

**ก. สร้าง branch**

```bash
git switch -c fix-v1.0
git status
```

![LAB 4 ขั้น 6ก สร้าง branch](images/lab4-06a.gif)

```text
$ git switch -c fix-v1.0
Switched to a new branch 'fix-v1.0'
$ git status
On branch fix-v1.0
nothing to commit, working tree clean
```

ขึ้น `On branch fix-v1.0` แล้ว commit ต่อได้ตามปกติ

**ข. แก้ชื่อเขต แล้ว commit**

`sed -i 's/เดิม/ใหม่/' ไฟล์` แทนที่ข้อความในไฟล์

```bash
sed -i 's/Thung Kru/Thung Khru/' postcodes.txt
git diff
git add postcodes.txt
git commit -m "Fix name of Thung Khru"
```

![LAB 4 ขั้น 6ข แก้ชื่อเขต แล้ว commit](images/lab4-06b.gif)

```text
$ sed -i 's/Thung Kru/Thung Khru/' postcodes.txt
$ git diff
diff --git a/postcodes.txt b/postcodes.txt
index 7c460ed..41b530c 100644
--- a/postcodes.txt
+++ b/postcodes.txt
@@ -7,5 +7,5 @@
 10900 Chatuchak
 10300 Dusit
 10260 Bang Na
-10140 Thung Kru
+10140 Thung Khru
 10700 Bangkok Noi
$ git add postcodes.txt
$ git commit -m "Fix name of Thung Khru"
[fix-v1.0 16bdbb2] Fix name of Thung Khru
 1 file changed, 1 insertion(+), 1 deletion(-)
```

**ค. กำหนด v1.0.1**

```bash
git tag -a v1.0.1 -m "Fix name of Thung Khru"
git tag -n
git log --oneline --graph main fix-v1.0 -4
```

![LAB 4 ขั้น 6ค กำหนด v1.0.1](images/lab4-06c.gif)

```text
$ git tag -a v1.0.1 -m "Fix name of Thung Khru"
$ git tag -n
v0.1            Version from Kong
v1.0            First version for the post office
v1.0.1          Fix name of Thung Khru
$ git log --oneline --graph main fix-v1.0 -4
* 16bdbb2 (HEAD -> fix-v1.0, tag: v1.0.1) Fix name of Thung Khru
| * 5cd60c7 (main) Add Bang Kapi
|/
* 880d680 (tag: v1.0, origin/main, origin/HEAD) Drop only very light ink
* ddd3583 Reapply "Keep dark ink only"
```

**ตรวจผล** version แก้ไขต่อจาก `v1.0` โดยตรง ไม่มีงานของ version ถัดไปอย่าง `Bang Kapi` รวมอยู่ด้วย

**ทบทวนทฤษฎี** [สไลด์หน้า 27 ขั้น 2–5](../Week04_Git_Slides.html#27.2)

## 7. นำการแก้ไขกลับเข้า main แล้วทำงานต่อ

**สถานการณ์:** `v1.0.1` ถูกต้องแล้ว แต่ `main` ยังสะกดผิดอยู่ ถ้าไม่นำกลับมา version ถัดไปจะผิดอีก

![commit M รวม commit 21 กับ F เข้าด้วยกัน แล้ว main เลื่อนไป commit 22 ส่วน v1.0 และ v1.0.1 อยู่ที่เดิม](images/lab4-graph7.png)

**ก. ตรวจ main**

```bash
git switch main
grep 10140 postcodes.txt
```

![LAB 4 ขั้น 7ก ตรวจ main](images/lab4-07a.gif)

```text
$ git switch main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)
$ grep 10140 postcodes.txt
10140 Thung Kru
```

**ข. merge การแก้ไขเข้า main**

ใช้ `git merge` แบบ Week 03 Git จะเปิด nano ให้ดูข้อความ

```bash
git merge fix-v1.0
```

![LAB 4 ขั้น 7ข merge การแก้ไขเข้า main](images/lab4-07b.gif)

**ค. กด Ctrl+X เพื่อใช้ข้อความนี้**

![LAB 4 ขั้น 7ค กด Ctrl+X เพื่อใช้ข้อความนี้](images/lab4-07c.gif)

```text
Auto-merging postcodes.txt
Merge made by the 'ort' strategy.
 postcodes.txt | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

**ง. นำงานที่พักไว้กลับมา**

```bash
git stash pop
git diff
```

![LAB 4 ขั้น 7ง นำงานที่พักไว้กลับมา](images/lab4-07d.gif)

```text
$ git stash pop
Auto-merging postcodes.txt
On branch main
Your branch is ahead of 'origin/main' by 3 commits.
  (use "git push" to publish your local commits)

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   postcodes.txt

no changes added to commit (use "git add" and/or "git commit -a")
Dropped refs/stash@{0} (e24660813c71915c1c79b45b71b3a94527161f89)
$ git diff
diff --git a/postcodes.txt b/postcodes.txt
index 9215f9d..3c67b72 100644
--- a/postcodes.txt
+++ b/postcodes.txt
@@ -10,3 +10,4 @@
 10140 Thung Khru
 10700 Bangkok Noi
 10240 Bang Kapi
+10150 Bang Khun Thian
```

บรรทัด `Bang Khun Thian` ที่พักไว้ในขั้น 4 กลับมาแล้ว และ `Thung Khru` สะกดถูกต้อง

**จ. ทำงานเดิมให้เสร็จ**

```bash
git add postcodes.txt
git commit -m "Add Bang Khun Thian"
git branch -d fix-v1.0
git log --oneline --graph -6
```

![LAB 4 ขั้น 7จ ทำงานเดิมให้เสร็จ](images/lab4-07e.gif)

```text
$ git add postcodes.txt
$ git commit -m "Add Bang Khun Thian"
[main 3794896] Add Bang Khun Thian
 1 file changed, 1 insertion(+)
$ git branch -d fix-v1.0
Deleted branch fix-v1.0 (was 16bdbb2).
$ git log --oneline --graph -6
* 3794896 (HEAD -> main) Add Bang Khun Thian
*   7463f27 Merge branch 'fix-v1.0'
|\
| * 16bdbb2 (tag: v1.0.1) Fix name of Thung Khru
* | 5cd60c7 Add Bang Kapi
|/
* 880d680 (tag: v1.0, origin/main, origin/HEAD) Drop only very light ink
* ddd3583 Reapply "Keep dark ink only"
```

**ฉ. ส่งทั้ง main และ tag ที่ระบุ**

```bash
git push origin main v1.0.1
```

![LAB 4 ขั้น 7ฉ ส่งทั้ง main และ tag ที่ระบุ](images/lab4-07f.gif)

```text
$ git push origin main v1.0.1
Enumerating objects: 15, done.
Counting objects: 100% (15/15), done.
Delta compression using up to 32 threads
Compressing objects: 100% (13/13), done.
Writing objects: 100% (13/13), 1.16 KiB | 1.16 MiB/s, done.
Total 13 (delta 9), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (9/9), completed with 2 local objects.
To https://github.com/OWNER/digit-lab.git
   880d680..3794896  main -> main
 * [new tag]         v1.0.1 -> v1.0.1
```

ระบุได้หลายชื่อต่อท้าย `origin` คำสั่งนี้จึงส่ง `main` พร้อมกับ tag `v1.0.1` ถ้าต้องการส่งเฉพาะ tag ให้ใช้ `git push origin v1.0.1`

**ช. ตรวจทุกอย่างอีกครั้ง**

```bash
python check.py
python reader.py
git tag
```

![LAB 4 ขั้น 7ช ตรวจทุกอย่างอีกครั้ง](images/lab4-07g.gif)

```text
$ python check.py
Postcodes OK
13 areas
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 5 of 540 digits
$ git tag
v0.1
v1.0
v1.0.1
```

**ตรวจผล** มี 3 version คือ `v0.1` `v1.0` `v1.0.1` ส่วน `main` มี 13 เขต อ่านรหัสบนซองถูกต้อง และอ่านตัวเลขทดสอบผิด 5 จาก 540 ตัว

**ทบทวนทฤษฎี** [สไลด์หน้า 27 ขั้น 6–8](../Week04_Git_Slides.html#27.6)

## 8. พักไฟล์ใหม่ และลบรายการที่ไม่ต้องการ

**สถานการณ์:** มินจดความคิดไว้ใน `idea.txt` ซึ่งเป็นไฟล์ใหม่ที่ไม่เคย `git add` ต้องการพักไว้ก่อน แล้วภายหลังตัดสินใจไม่ใช้

![ซ้าย: git stash pop นำกระดาษจากลิ้นชักกลับมาที่โต๊ะ · ขวา: git stash drop ทิ้งกระดาษจากลิ้นชักลงถังขยะ](images/lab4-drop.jpg)

**ก. git stash ไม่พักไฟล์ใหม่**

```bash
echo 'read many letters at once' > idea.txt
git stash
git status
```

![LAB 4 ขั้น 8ก git stash ไม่พักไฟล์ใหม่](images/lab4-08a.gif)

```text
$ echo 'read many letters at once' > idea.txt
$ git stash
No local changes to save
$ git status
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	idea.txt

nothing added to commit but untracked files present (use "git add" to track)
```

`No local changes to save` และ `idea.txt` ยังอยู่ใต้ `Untracked files` เพราะ Git ยังไม่ติดตามไฟล์นี้

**ข. เพิ่ม -u เพื่อพักไฟล์ใหม่ด้วย**

`-u` ย่อมาจาก `--include-untracked`

```bash
git stash -u
git status
git stash list
```

![LAB 4 ขั้น 8ข เพิ่ม -u เพื่อพักไฟล์ใหม่ด้วย](images/lab4-08b.gif)

```text
$ git stash -u
Saved working directory and index state WIP on main: 3794896 Add Bang Khun Thian
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
$ git stash list
stash@{0}: WIP on main: 3794896 Add Bang Khun Thian
```

`idea.txt` ไม่อยู่ใน Working Directory แล้ว และมีรายการ `stash@{0}`

**ค. ลบรายการที่ไม่ต้องการ**

ต่างจาก `git stash pop` ในขั้น 7 ตรงที่ `drop` ลบรายการโดย**ไม่นำงานกลับมา**

> ⚠️ `git stash drop` ไม่ถามยืนยัน และไม่มีคำสั่งนำกลับมาโดยตรง ให้ตรวจด้วย `git stash list` ก่อนว่าเป็นรายการที่ไม่ต้องการจริง

```bash
git stash drop
git stash list
ls
```

![LAB 4 ขั้น 8ค ลบรายการที่ไม่ต้องการ](images/lab4-08c.gif)

```text
$ git stash drop
Dropped refs/stash@{0} (b8e6e1b66d54f8d4551f4a0fbf7ba8a5de82bfb7)
$ git stash list
$ ls
README.md  __pycache__  check.py  clean.py  postcodes.txt  reader.py
```

**ตรวจผล** `git stash list` ไม่แสดงรายการใด และไม่มี `idea.txt`

**ทบทวนทฤษฎี** [สไลด์หน้า 26 ขั้น 5–8](../Week04_Git_Slides.html#26.5)

## โจทย์ฝึก

**ข้อ 1** ถ้าย้ายไป `v1.0` แล้วเผลอ commit โดยไม่ได้สร้าง branch จากนั้นย้ายกลับ `main` แล้ว จะเก็บ commit นั้นไว้ได้อย่างไร

<details><summary>ดูเฉลย</summary>

พิมพ์ 5 บรรทัดแรกก่อน แล้วใช้รหัสที่ Git แสดงหลัง `git switch main` แทน `602b66c`

```bash
git switch --detach v1.0
echo 'Open: Mon-Fri' >> README.md
git add README.md
git commit -m "Add opening days"
git switch main
git branch keep-days 602b66c
git log --oneline -2 keep-days
git branch -D keep-days
```

```text
$ git switch --detach v1.0
HEAD is now at 880d680 Drop only very light ink
$ echo 'Open: Mon-Fri' >> README.md
$ git add README.md
$ git commit -m "Add opening days"
[detached HEAD 602b66c] Add opening days
 1 file changed, 1 insertion(+)
$ git switch main
Warning: you are leaving 1 commit behind, not connected to
any of your branches:

  602b66c Add opening days

If you want to keep it by creating a new branch, this may be a good time
to do so with:

 git branch <new-branch-name> 602b66c

Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ git branch keep-days 602b66c
$ git log --oneline -2 keep-days
602b66c (keep-days) Add opening days
880d680 (tag: v1.0) Drop only very light ink
$ git branch -D keep-days
Deleted branch keep-days (was 602b66c).
```

ตอนย้ายออก Git เตือนว่ามี 1 commit ที่ไม่มี branch ใดชี้ และบอกรหัสไว้ให้ ใช้ `git branch <name> <commit>` สร้าง branch ให้ commit นั้น (บรรทัดสุดท้ายลบทิ้งเพราะเป็นการฝึก)

</details>

## สรุป

- version ที่ส่งมอบแล้ว → `git tag -a` แล้วส่งด้วย `git push origin <name>` หรือ `git push origin --tags`
- มีงานค้างแต่ต้องย้าย `HEAD` → `git stash` แล้วกลับมา `git stash pop`
- มีไฟล์ใหม่ค้างอยู่ → `git stash -u` และลบรายการที่ไม่ต้องการด้วย `git stash drop`
- จะ commit ต่อจาก version เก่า → `git switch -c` สร้าง branch ก่อนเสมอ
- แก้ version เก่าแล้ว ต้อง merge กลับเข้า `main`

tag ระบุได้ว่า**โค้ด**ของ version นั้นเป็นอย่างไร แต่ยังไม่ได้เก็บข้อมูลและไฟล์โมเดล ซึ่งเป็นเรื่องของ DVC และ MLflow ในสัปดาห์ถัดไป

กลับไปที่ [Week 04](../README.md)

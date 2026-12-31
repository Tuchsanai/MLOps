# LAB 4 · ตั้งชื่อรุ่นด้วย git tag แล้วแก้บั๊กในรุ่นเก่า

[← LAB 3](../02_LAB3/README.md) · [Week 04](../README.md)

## วัตถุประสงค์

โปรแกรมพร้อมส่งให้ไปรษณีย์ใช้แล้ว ทีมจึงตั้งชื่อรุ่นนี้ว่า `v1.0` ต่อมามินทำงานรุ่นถัดไปอยู่ ไปรษณีย์แจ้งว่าชื่อเขตหนึ่งสะกดผิดใน `v1.0` มินต้องพักงานที่ค้าง กลับไปแก้รุ่นที่ลูกค้าใช้ แล้วกลับมาทำงานเดิมต่อ

![มินผูกป้าย v1.0 กับกล่อง ก้องถือกล่องที่ติดป้าย v1.0.1](images/lab4-scene.png)

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. ตั้งชื่อรุ่นด้วย `git tag` ทั้งรุ่นปัจจุบันและรุ่นเก่า แล้วส่งขึ้น GitHub
2. พักงานที่ค้างไว้ด้วย `git stash` แล้วเอากลับมา
3. ย้าย HEAD ไปรุ่นเก่า แล้ว commit ต่อจากตรงนั้นได้ถูกวิธี
4. ออกรุ่นแก้ไข `v1.0.1` และนำการแก้กลับเข้า `main`

## ทฤษฎีที่ใช้ในแล็บนี้

**tag** คือป้ายชื่อที่ติดกับ commit หนึ่งตัวแล้ว**ไม่เลื่อน** ต่างจาก branch ที่เลื่อนตาม commit ใหม่ จึงเหมาะกับการตั้งชื่อรุ่นที่ส่งมอบแล้ว

| เลขใน `v1.0.1` | เพิ่มเมื่อ |
|---|---|
| ตัวแรก `1` | เปลี่ยนจนของเดิมใช้ต่อไม่ได้ |
| ตัวกลาง `0` | เพิ่มความสามารถใหม่ |
| ตัวท้าย `1` | แก้บั๊ก |

**จะ commit ต่อจากรุ่นเก่าต้องทำอย่างไร** เมื่อย้าย HEAD ไปรุ่นเก่า HEAD จะชี้ commit โดยตรง ไม่ผ่านชื่อ branch (detached HEAD) ถ้า commit ตรงนั้นเลย จะไม่มีชื่อไหนจำ commit ใหม่ไว้

| อยากทำอะไร | คำสั่ง | ฝึกในขั้น |
|---|---|---|
| ไปดูรุ่นเก่าเฉย ๆ | `git switch --detach v1.0` แล้วกลับด้วย `git switch main` | 5 |
| ทำงานต่อจากรุ่นเก่า | `git switch -c ชื่อใหม่` **ก่อน** แล้วค่อย commit | 6 |

## ภาพรวมของแล็บ

![ภาพรวม LAB 4 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 ตั้งชื่อรุ่น · 3 ลูกค้าแจ้งบั๊ก · 4 แก้แล้วออกรุ่น · 5 กลับ main](images/lab4-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 7 ขั้น ทำต่อในโฟลเดอร์ `/workspace/digit-lab` จาก LAB 3

| ส่วนในภาพ | ทำอะไร | ทำในขั้น |
|---|---|---|
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วเข้าโฟลเดอร์ `digit-lab` | เริ่มแล็บ |
| 2 · ตั้งชื่อรุ่น | ติด `v1.0` และ `v0.1` เทียบสองรุ่น แล้วส่ง tag | 1–3 |
| 3 · ลูกค้าแจ้งบั๊ก | มีงานค้างอยู่ จึงพักด้วย `git stash` แล้วไปที่ `v1.0` | 4–5 |
| 4 · แก้แล้วออกรุ่น | สร้าง branch จากรุ่นเก่า แก้ แล้วติด `v1.0.1` | 6 |
| 5 · กลับ main | นำการแก้เข้า `main` แล้วเอางานที่พักไว้กลับมา | 7 |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 3 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

## 1. ตั้งชื่อรุ่นที่จะส่งมอบ

**ก. ตรวจก่อนตั้งชื่อ**

```bash
cd /workspace/digit-lab
git status
python reader.py
python check.py
```

![LAB 4 ขั้น 1ก ตรวจก่อนตั้งชื่อ](images/lab4-01a.gif)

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

ต้องไม่มีงานค้าง และโปรแกรมต้องทำงานถูก จึงจะเรียกว่าเป็นรุ่นที่พร้อมส่ง

**ข. ติดป้าย v1.0**

`-a` เก็บชื่อคนติดและวันที่ไว้ด้วย ส่วน `-m` คือข้อความอธิบายรุ่น

```bash
git tag -a v1.0 -m "First version for the post office"
git log --oneline -2
```

![LAB 4 ขั้น 1ข ติดป้าย v1.0](images/lab4-01b.gif)

```text
$ git tag -a v1.0 -m "First version for the post office"
$ git log --oneline -2
880d680 (HEAD -> main, tag: v1.0, origin/main, origin/HEAD) Drop only very light ink
ddd3583 Reapply "Keep dark ink only"
```

`tag: v1.0` ขึ้นอยู่ข้าง `main` ที่ commit เดียวกัน

**ค. ติดป้ายย้อนหลังให้รุ่นของก้อง**

ใส่รหัส commit ต่อท้าย รหัสนี้เป็นของก้อง จึงตรงกันทุกเครื่อง

```bash
git tag -a v0.1 -m "Version from Kong" e39464d
git tag -n
```

![LAB 4 ขั้น 1ค ติดป้ายย้อนหลังให้รุ่นของก้อง](images/lab4-01c.gif)

```text
$ git tag -a v0.1 -m "Version from Kong" e39464d
$ git tag -n
v0.1            Version from Kong
v1.0            First version for the post office
```

`git tag -n` แสดงรายชื่อรุ่นพร้อมข้อความ

## 2. เทียบสองรุ่น

**ก. จาก v0.1 ถึง v1.0 มีอะไรเพิ่ม**

`v0.1..v1.0` แปลว่า commit ที่อยู่ใน `v1.0` แต่ยังไม่อยู่ใน `v0.1`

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

มีชื่อรุ่นแล้วไม่ต้องจำรหัส ใช้สองบรรทัดนี้ตอบทีมได้ว่ารุ่นใหม่ต่างจากเดิมตรงไหน

## 3. ส่ง tag ขึ้น GitHub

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

บรรทัดแรกบอกว่าไม่มีอะไรใหม่ ต้องใส่ `--tags` จึงจะส่งป้ายทั้งหมด หรือส่งทีละป้ายด้วย `git push origin v1.0`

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

## 4. ทำงานรุ่นถัดไป แล้วลูกค้าแจ้งบั๊ก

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

**ข. กำลังแก้ไฟล์ค้างอยู่ แล้วต้องไปดู v1.0**

ไปรษณีย์แจ้งว่า `10140` ใน `v1.0` สะกดผิด แต่มินเพิ่งเพิ่มเขตใหม่และยังไม่ได้ commit

```bash
echo '10150 Bang Khun Thian' >> postcodes.txt
git switch --detach v1.0
```

![LAB 4 ขั้น 4ข กำลังแก้ไฟล์ค้างอยู่ แล้วต้องไปดู v1.0](images/lab4-04b.gif)

```text
$ echo '10150 Bang Khun Thian' >> postcodes.txt
$ git switch --detach v1.0
error: Your local changes to the following files would be overwritten by checkout:
	postcodes.txt
Please commit your changes or stash them before you switch branches.
Aborting
```

Git **ไม่ยอมให้ย้าย** เพราะ `postcodes.txt` ที่แก้ค้างไว้จะถูกเขียนทับ และแนะนำให้ commit หรือ stash ก่อน

**ค. พักงานไว้ด้วย git stash**

```bash
git stash
git status
git stash list
```

![LAB 4 ขั้น 4ค พักงานไว้ด้วย git stash](images/lab4-04c.gif)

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

โฟลเดอร์สะอาดแล้ว ส่วนงานที่ค้างถูกเก็บไว้ที่ `stash@{0}`

## 5. ย้าย HEAD ไปรุ่นที่ลูกค้าใช้

**ก. ไปที่ v1.0 แล้วดูบั๊ก**

`grep` ค้นหาบรรทัดที่มีข้อความที่ระบุ

```bash
git switch --detach v1.0
git status
grep 10140 postcodes.txt
```

![LAB 4 ขั้น 5ก ไปที่ v1.0 แล้วดูบั๊ก](images/lab4-05a.gif)

```text
$ git switch --detach v1.0
HEAD is now at 880d680 Drop only very light ink
$ git status
HEAD detached at v1.0
nothing to commit, working tree clean
$ grep 10140 postcodes.txt
10140 Thung Kru
```

`HEAD detached at v1.0` แปลว่าเราไม่ได้อยู่บน branch ไหน และชื่อเขตที่ถูกคือ `Thung Khru`

## 6. commit ต่อจากรุ่นเก่า

**ก. สร้าง branch ก่อน**

ถ้า commit ตรงนี้เลย จะไม่มีชื่อไหนจำ commit ใหม่ไว้ จึงต้องสร้าง branch ก่อน

```bash
git switch -c fix-v1.0
git status
```

![LAB 4 ขั้น 6ก สร้าง branch ก่อน](images/lab4-06a.gif)

```text
$ git switch -c fix-v1.0
Switched to a new branch 'fix-v1.0'
$ git status
On branch fix-v1.0
nothing to commit, working tree clean
```

ตอนนี้ขึ้น `On branch fix-v1.0` แล้ว commit ต่อได้ตามปกติ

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

**ค. ออกรุ่น v1.0.1**

```bash
git tag -a v1.0.1 -m "Fix name of Thung Khru"
git tag -n
git log --oneline --graph main fix-v1.0 -4
```

![LAB 4 ขั้น 6ค ออกรุ่น v1.0.1](images/lab4-06c.gif)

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

รุ่นแก้ไขแตกออกจาก `v1.0` โดยไม่มีงานรุ่นถัดไปอย่าง `Bang Kapi` ปนไปด้วย

## 7. นำการแก้กลับ main แล้วทำงานต่อ

**ก. main ยังมีบั๊กเดิมอยู่**

```bash
git switch main
grep 10140 postcodes.txt
```

![LAB 4 ขั้น 7ก main ยังมีบั๊กเดิมอยู่](images/lab4-07a.gif)

```text
$ git switch main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)
$ grep 10140 postcodes.txt
10140 Thung Kru
```

แก้แค่ใน `v1.0.1` ยังไม่พอ ถ้าไม่นำกลับมา รุ่นถัดไปจะสะกดผิดอีก

**ข. merge การแก้เข้า main**

ใช้ `git merge` แบบ Week 03 Git จะเปิด nano ให้ดูข้อความ

```bash
git merge fix-v1.0
```

![LAB 4 ขั้น 7ข merge การแก้เข้า main](images/lab4-07b.gif)

**ค. กด Ctrl+X เพื่อใช้ข้อความนี้**

![LAB 4 ขั้น 7ค กด Ctrl+X เพื่อใช้ข้อความนี้](images/lab4-07c.gif)

```text
Auto-merging postcodes.txt
Merge made by the 'ort' strategy.
 postcodes.txt | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

**ง. เอางานที่พักไว้กลับมา**

```bash
git stash pop
git diff
```

![LAB 4 ขั้น 7ง เอางานที่พักไว้กลับมา](images/lab4-07d.gif)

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

บรรทัด `Bang Khun Thian` ที่ค้างไว้กลับมาแล้ว และ `Thung Khru` ก็สะกดถูก

**จ. ทำงานเดิมให้จบ**

```bash
git add postcodes.txt
git commit -m "Add Bang Khun Thian"
git branch -d fix-v1.0
git log --oneline --graph -6
```

![LAB 4 ขั้น 7จ ทำงานเดิมให้จบ](images/lab4-07e.gif)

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

**ฉ. ส่งทั้ง main และรุ่นใหม่**

```bash
git push origin main v1.0.1
```

![LAB 4 ขั้น 7ฉ ส่งทั้ง main และรุ่นใหม่](images/lab4-07f.gif)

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

**ช. ตรวจครั้งสุดท้าย**

```bash
python check.py
python reader.py
git tag
```

![LAB 4 ขั้น 7ช ตรวจครั้งสุดท้าย](images/lab4-07g.gif)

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

**ตรวจผล** มี 3 รุ่น คือ `v0.1` `v1.0` `v1.0.1` ส่วน `main` มี 13 เขต อ่านถูกและผิด 5 ตัว

## โจทย์ฝึก

**ข้อ 1** ถ้าย้ายไป `v1.0` แล้วเผลอ commit โดยไม่ได้สร้าง branch จากนั้นย้ายกลับ `main` แล้ว จะเก็บ commit นั้นไว้ได้อย่างไร

<details><summary>ดูเฉลย</summary>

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

ตอนย้ายออก Git เตือนว่ากำลังทิ้ง 1 commit และบอกรหัสไว้ให้ ใช้ `git branch ชื่อ รหัส` ตั้งชื่อให้ commit นั้น (บรรทัดสุดท้ายลบทิ้งเพราะเป็นแค่การฝึก)

</details>

**ข้อ 2** ไฟล์ใหม่ที่ยังไม่เคย `add` จะถูก `git stash` พักไปด้วยไหม

<details><summary>ดูเฉลย</summary>

```bash
echo 'idea' > idea.txt
git stash
ls
git stash -u
ls
git stash pop
rm idea.txt
```

```text
$ echo 'idea' > idea.txt
$ git stash
No local changes to save
$ ls
README.md  __pycache__  check.py  clean.py  idea.txt  postcodes.txt  reader.py
$ git stash -u
Saved working directory and index state WIP on main: 3794896 Add Bang Khun Thian
$ ls
README.md  __pycache__  check.py  clean.py  postcodes.txt  reader.py
$ git stash pop
Already up to date.
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	idea.txt

nothing added to commit but untracked files present (use "git add" to track)
Dropped refs/stash@{0} (5467cbb5ad2aa51e365c4993717e37d4857fc6d1)
$ rm idea.txt
```

ไม่ถูกพัก ต้องใส่ `-u` จึงจะพักไฟล์ใหม่ด้วย

</details>

## สรุป

- รุ่นที่ส่งมอบแล้ว → `git tag -a` และต้องส่งด้วย `git push origin --tags`
- มีงานค้างแต่ต้องย้าย HEAD → `git stash` แล้วกลับมา `git stash pop`
- จะ commit ต่อจากรุ่นเก่า → `git switch -c` สร้าง branch ก่อนเสมอ
- แก้รุ่นเก่าแล้ว อย่าลืม merge กลับเข้า `main`

tag จำได้ว่า**โค้ด**รุ่นนั้นเป็นอย่างไร แต่ยังไม่ได้เก็บข้อมูลและไฟล์โมเดล ซึ่งเป็นเรื่องของ DVC และ MLflow ในสัปดาห์ถัดไป

กลับไปที่ [Week 04](../README.md)

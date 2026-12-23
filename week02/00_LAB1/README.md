# LAB 1 · จาก PowerShell สู่ 5 commit แรกด้วย Git

## วัตถุประสงค์

โปรเจกต์ Machine Learning มีโค้ด การตั้งค่า และเอกสารที่เปลี่ยนไปเรื่อย ๆ ระหว่างทดลอง หากไม่เก็บประวัติไว้ จะย้อนกลับไปหารุ่นที่ใช้ได้หรือบอกว่าใครแก้อะไรได้ยาก Git แก้ปัญหานี้ด้วยการบันทึกแต่ละรุ่นเป็น commit แล็บนี้ฝึกใช้ Git ในคอนเทนเนอร์ `devtools` ตั้งแต่ล็อกอินจนได้โปรเจกต์ Iris ที่มีประวัติ 5 commit บนสาขา `main` โดยทำในเครื่องทั้งหมดและยังไม่ต้องใช้บัญชี GitHub

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. ล็อกอินเข้า `devtools` ผ่าน SSH และทำงานในโฟลเดอร์ `/workspace`
2. ตรวจและตั้งชื่อ อีเมล และสาขาเริ่มต้นของ Git ให้ถูกต้องก่อนสร้าง commit
3. สร้าง repository ด้วย `git init` แล้วเลือกไฟล์ด้วย `git add` และบันทึกด้วย `git commit`
4. อ่านสถานะและประวัติด้วย `git status` และ `git log` เพื่อตรวจผลงานของตัวเอง

## ภาพรวมของแล็บ

![ภาพรวม LAB 1 แบ่งเป็น 5 ส่วน: 1 เข้า devtools · 2 ตั้งค่า Git · 3 ฝึกเขียนไฟล์ · 4 บันทึก 5 commit · 5 ตรวจผลว่า main มี 5 commit](images/lab1-00-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 13 ขั้นให้ลงมือทำตาม ถ้าติดตรงไหนให้กลับไปอ่านสไลด์ Week 02 หน้านั้นได้

| ส่วนในภาพ | ทำอะไร | ทำในขั้น | สไลด์หน้า |
| --- | --- | --- | --- |
| 1 · เข้า devtools | ล็อกอินผ่าน SSH แล้วตรวจ Git และค่าเดิม | 1–2 | [10–11](../Week02_Git_Slides.html#10) |
| 2 · ตั้งค่า Git | ตั้งชื่อและอีเมล แล้วเริ่มเก็บประวัติด้วย `git init` | 3–4 | [15–22](../Week02_Git_Slides.html#15) |
| 3 · ฝึกเขียนไฟล์ | ดูตัวอย่างการบันทึก ฝึกใช้ `echo` แล้วสร้าง 3 ไฟล์ของโปรเจกต์ | 5–7 | [23–27](../Week02_Git_Slides.html#23) |
| 4 · บันทึก 5 commit | เลือกไฟล์ด้วย `git add` แล้วบันทึกด้วย `git commit` ทีละรุ่น จากสคริปต์แรกจนฝึกโมเดลได้ | 8–12 | [28–34](../Week02_Git_Slides.html#28) |
| 5 · ตรวจผล | ตรวจว่า `main` มีครบ 5 commit และชื่อผู้เขียนเป็นของคุณ | 13 | [35](../Week02_Git_Slides.html#35) |

<a id="setup"></a>

## 1. ล็อกอินเข้า devtools ผ่าน SSH

![ขั้นที่ 1 · ล็อกอินผ่าน SSH โดยซ่อนรหัสผ่าน](images/lab1-01.gif)

คลิปเป็นภาพเคลื่อนไหวสาธิตการพิมพ์ตามผลรันใน devtools เมื่อเห็น **ENTER** ให้กด Enter แล้วรออ่านผล คัดลอกคำสั่งจากกรอบด้านล่างได้เลย ไม่ต้องพิมพ์เครื่องหมาย `PS>` หรือ `$`

เปิด **Windows PowerShell** แล้วล็อกอินเข้า `devtools` ด้วยคำสั่งเดิมจาก Week 01 ขณะที่คอนเทนเนอร์ `devtools` กำลังทำงานอยู่

```powershell
ssh -p 2222 root@localhost
```

หาก SSH ขอให้ยืนยันเครื่องครั้งแรก ให้ตรวจลายนิ้วมือของคอนเทนเนอร์ก่อนตอบ `yes` เมื่อเห็น `password:` ให้พิมพ์รหัสผ่านที่ตั้งไว้ตาม Week 01 แล้วกด Enter ระหว่างพิมพ์จะไม่มีตัวอักษรแสดงบนจอ

**ตัวอย่างหน้าจอเมื่อล็อกอิน**

```text
root@localhost's password:
root@devtools:~#
```

เมื่อเห็น `root@devtools` หรือ `root@<container-id>` แปลว่าอยู่ใน devtools แล้ว ให้ใช้หน้าต่างเดิมต่อในขั้นที่ 2

## 2. เข้าโฟลเดอร์งานและตรวจค่าเดิม

![ขั้นที่ 2 · เข้า /workspace แล้วตรวจ Git และค่าผู้เขียนเดิม](images/lab1-02.gif)

รันใน **Bash ภายใน devtools** ผ่านหน้าต่าง SSH ที่เพิ่งล็อกอิน ไปที่โฟลเดอร์งาน `/workspace` ด้วย `cd /workspace` แล้วลองพิมพ์คำสั่งตรวจตามตัวอย่าง แล็บนี้จะสร้างโปรเจกต์ Iris ในเครื่องจนได้ 5 commit บนสาขา `main` โดยยังไม่ต้องใช้บัญชี GitHub

```bash
cd /workspace
pwd
whoami
git --version
```

**ผลรันจริง** ตำแหน่ง บัญชี Linux และรุ่น Git

```text
/workspace
root
git version 2.56.1
```

ก่อนเริ่มเก็บประวัติ ให้ตรวจว่า Git ในเครื่องนี้ตั้งค่าอะไรไว้แล้วบ้าง ทุก commit ที่สร้างต่อจากนี้จะติดชื่อและอีเมลผู้เขียนไปด้วยตลอด จึงต้องรู้ก่อนว่า Git จะบันทึกเราเป็นใคร ด้วยอีเมลไหน และ repo ใหม่จะเริ่มที่สาขาชื่ออะไร

| คำสั่ง | ถามอะไร |
|---|---|
| `git var GIT_DEFAULT_BRANCH` | repo ใหม่จะเริ่มที่สาขาชื่ออะไร |
| `git config --global --get user.name` | ชื่อผู้เขียนที่จะติดไปกับทุก commit คือชื่ออะไร |
| `git config --global --get user.email` | อีเมลผู้เขียนที่จะติดไปกับทุก commit คืออีเมลไหน |

```bash
git var GIT_DEFAULT_BRANCH
git config --global --get user.name
git config --global --get user.email
```

**ผลรันจริง** ค่าเดิมก่อนตั้งค่า

```text
master
```

รอบนี้เห็นเพียง `master` เพราะยังไม่มีค่า `user.name` และ `user.email` ระดับ global สองคำสั่งหลังจึงกลับมาที่พรอมต์โดยไม่มีข้อความ ซึ่งไม่ใช่ error

**อ่านผลของเครื่องคุณ**

| ผลที่เห็น | แปลว่า | ทำอะไรต่อ |
|---|---|---|
| บรรทัดแรกเป็น `master` | repo ใหม่จะเริ่มที่สาขา `master` | ขั้นที่ 3 จะเปลี่ยนเป็น `main` |
| บรรทัดแรกเป็น `main` | ตั้งไว้แล้ว | ข้ามบรรทัด `init.defaultBranch` ในขั้นที่ 3 ได้ |
| ไม่มีชื่อหรืออีเมลขึ้นมา | ยังไม่เคยตั้ง | กรอกชื่อและอีเมลจริงของคุณในขั้นที่ 3 |
| มีชื่อหรืออีเมลขึ้นมา | เคยตั้งไว้แล้ว | ตรวจว่าเป็นของคุณจริงไหม ถ้าไม่ใช่หรือสะกดผิดให้แก้ในขั้นที่ 3 |

`whoami` ตอบ `root` ซึ่งเป็นชื่อบัญชี Linux ที่ใช้ล็อกอินเข้า devtools ไม่ใช่ชื่อที่ Git ใช้บันทึก commit ผู้เขียนใน commit มาจาก `user.name` และ `user.email` เท่านั้น

## 3. กรอกชื่อและอีเมล แล้วตรวจผล

![ขั้นที่ 3 · ตั้งสาขา ชื่อ และอีเมล แล้วอ่านค่ากลับ](images/lab1-03.gif)

ขั้นนี้บอก Git ว่าเราเป็นใคร ทุก commit ต่อจากนี้จะติดชื่อและอีเมลนี้ไปตลอด และเปลี่ยนสาขาเริ่มต้นของ repo ใหม่เป็น `main`

> ⚠️ **`Somchai Student` และ `student@example.com` เป็นแค่ตัวอย่าง** ก่อนกด Enter ให้แก้ข้อความในเครื่องหมายคำพูดเป็น**ชื่อและอีเมลจริงของคุณ**
> - **ชื่อ** ใช้ชื่อที่อยากให้คนอื่นเห็นในประวัติ commit เช่น ชื่อภาษาอังกฤษ หรือ username บน GitHub
> - **อีเมล** ใช้อีเมลเดียวกับบัญชี GitHub ที่จะใช้ใน LAB 2 GitHub จะได้แสดงว่า commit เป็นของบัญชีคุณ ถ้าใช้อีเมลตัวอย่าง commit บน GitHub จะไม่ผูกกับใคร
> - เก็บเครื่องหมายคำพูด `" "` ไว้ เพราะชื่อมีเว้นวรรคได้

`--global` คือตั้งครั้งเดียวใช้กับทุก repo ของผู้ใช้คนนี้ใน devtools ถ้าในขั้นที่ 2 เห็นค่าที่ถูกต้องอยู่แล้ว ให้ข้ามบรรทัดนั้นได้

```bash
git config --global init.defaultBranch main
git config --global user.name "Somchai Student"
git config --global user.email "student@example.com"
```

**ผลรันจริง** ทั้งสามคำสั่งสำเร็จและกลับมาที่พรอมต์โดยไม่มีข้อความ

ตรวจค่าที่บันทึกโดยอ่านกลับทั้งสามรายการ

```bash
git var GIT_DEFAULT_BRANCH
git config --global --get user.name
git config --global --get user.email
```

**ผลรันจริง** สาขา ชื่อ และอีเมลหลังตั้งค่า

```text
main
Somchai Student
student@example.com
```

ผลข้างบนเป็นของเครื่องตัวอย่าง เครื่องคุณต้องเห็น**ชื่อและอีเมลที่คุณเพิ่งกรอก**แทนสองบรรทัดหลัง ตรวจตัวสะกดให้ถูกก่อนเริ่ม commit ถ้าผิด ให้รันบรรทัด `git config --global user.name "..."` หรือ `user.email "..."` ใหม่ด้วยค่าที่ถูก ค่าใหม่จะแทนค่าเดิม

การตั้ง `init.defaultBranch` มีผลกับ repo ที่สร้างใหม่เท่านั้น repo ที่สร้างไว้ก่อนแล้วยังใช้สาขาเดิม

<a id="offline"></a>

## 4. สร้างโฟลเดอร์ว่างแล้วให้ Git เริ่มเก็บประวัติ

![ขั้นที่ 4 · สร้าง git-local และตรวจสถานะหลัง git init](images/lab1-04.gif)

ขั้นนี้สร้างโฟลเดอร์โปรเจกต์ `git-local` แล้วสั่งให้ Git เริ่มเก็บประวัติของโฟลเดอร์นี้ ตอนจบขั้นยังไม่มีไฟล์งานและยังไม่มี commit

`git init` สร้างโฟลเดอร์ซ่อน `.git` ที่รากโปรเจกต์ ประวัติทุกรุ่นจะเก็บอยู่ในโฟลเดอร์นี้ ใช้ครั้งเดียวที่นี่ ไฟล์ในโฟลเดอร์ย่อยอยู่ในขอบเขตเดียวกันและต้องเลือกด้วย `git add` ก่อนบันทึก

สร้างโฟลเดอร์ว่างใน `/workspace` หากมี `git-local` อยู่แล้ว ให้หยุดตรวจงานเดิมก่อน และใช้ชื่อใหม่ทั้งตอนสร้างและตอนเข้าโฟลเดอร์

```bash
mkdir git-local && cd git-local
pwd
```

**ผลรันจริง** ตำแหน่งโปรเจกต์ใหม่

```text
/workspace/git-local
```

เมื่อเห็น `/workspace/git-local` และแน่ใจว่าเป็นโฟลเดอร์ใหม่ ให้เริ่มเก็บประวัติและตรวจสถานะ

```bash
git init
ls -la
git status
git branch
git branch --show-current
```

**ผลรันจริง** โฟลเดอร์ .git และสถานะก่อน commit แรก

```text
Initialized empty Git repository in /workspace/git-local/.git/
total 12
drwxr-xr-x 3 root root 4096 Dec 16 11:09 .
drwxr-xr-x 3 root root 4096 Dec 16 11:09 ..
drwxr-xr-x 6 root root 4096 Dec 16 11:09 .git
On branch main

No commits yet

nothing to commit (create/copy files and use "git add" to track)
main
```

ก่อนมี commit แรก `git branch` ยังไม่แสดงรายการ คำว่า `main` บรรทัดสุดท้ายมาจาก `git branch --show-current`

`ls -la` แสดงไฟล์ซ่อนรวมถึง `.git` ส่วน `git status` ควรขึ้น `On branch main` และ `No commits yet`

<a id="local-sequence"></a>

## 5. อ่านคำสั่งก่อนลงมือ

**ดูตัวอย่างเท่านั้น** คลิปนี้ใช้โปรเจกต์แยกเพื่อให้เห็นว่า `??` เปลี่ยนเป็น `A` หลังเลือกไฟล์ ข้ามไปลงมือในขั้นที่ 6 เพื่อให้โปรเจกต์หลักมี 5 commit ตามลำดับ

![ขั้นที่ 5 · ตัวอย่างแยกของการเลือกไฟล์และสร้าง commit](images/lab1-05.gif)

`git add train.py` เลือกเนื้อหาของไฟล์เดียว ณ เวลานั้น ส่วน `git add .` เลือกการเปลี่ยนแปลงในโฟลเดอร์ปัจจุบันและโฟลเดอร์ย่อย ตรวจด้วย `git status` ก่อนเลือกเสมอ จากนั้น `git commit -m "ข้อความ"` บันทึกสิ่งที่เลือกเป็นหนึ่งรุ่นในเครื่อง

## 6. ฝึกเขียน train.py ใน Bash

![ขั้นที่ 6 · เขียนไฟล์ทีละบรรทัดและหลายบรรทัดแล้วรัน Python](images/lab1-06.gif)

ขั้นนี้ฝึกใช้ `echo` เขียนโค้ด Python ลงไฟล์จาก Terminal ซึ่งจะใช้สร้างไฟล์ทุกขั้นต่อจากนี้ ยังไม่เกี่ยวกับ Git

| เครื่องหมาย | ผล |
|---|---|
| `echo '...'` ไม่มี `>` | แสดงข้อความบนจอเท่านั้น |
| `> train.py` | สร้างไฟล์ใหม่ หรือ**เขียนทับ**ทั้งไฟล์ถ้ามีอยู่แล้ว |
| `>> train.py` | **ต่อท้าย**ไฟล์เดิม เนื้อหาเก่ายังอยู่ |

ทำในโฟลเดอร์ `git-local` ที่เพิ่งสร้างเท่านั้น คำสั่งแรกแสดง Iris บนจอ สองคำสั่งต่อมาเขียนลงไฟล์เดียวกัน

```bash
echo 'Iris'
echo 'print("Iris")' > train.py
echo 'print("Rose")' >> train.py
cat train.py
```

**ผลรันจริง** บรรทัดแรกมาจาก echo อีกสองบรรทัดมาจาก cat train.py

```text
Iris
print("Iris")
print("Rose")
```

ลองวางบล็อกหลายบรรทัดให้ครบจนถึงอัญประกาศปิด ชุดนี้เขียนทับตัวอย่างก่อนหน้าแล้วต่อท้ายอีกสองบรรทัด ผลที่คาดคือ `Mean: 90.0`

```bash
echo 'scores = [80, 90, 100]
total = sum(scores)' > train.py
echo 'mean = total / len(scores)
print("Mean:", mean)' >> train.py
python train.py
```

**ผลรันจริง** ค่าเฉลี่ย

```text
Mean: 90.0
```

## 7. เตรียมสามไฟล์สำหรับโปรเจกต์ Iris

![ขั้นที่ 7 · สร้างสามไฟล์แล้วตรวจ Untracked files](images/lab1-07.gif)

คำสั่งชุดนี้แทนที่ตัวอย่างคำนวณค่าเฉลี่ยด้วยโค้ดเริ่มต้นของโปรเจกต์ และสร้างอีกสองไฟล์ ควรเห็นทั้งสามชื่อใต้ `Untracked files` ซึ่งแปลว่า Git เห็นไฟล์แล้ว แต่ยังไม่ได้เก็บไว้ในประวัติ

```bash
echo 'dataset = "Iris"
print(dataset)' > train.py
echo 'SEED = 42
MAX_DEPTH = 3' > config.py
echo '# Iris
Train a decision tree.' > README.md
ls -1
git status
```

**ผลรันจริง** รายชื่อไฟล์และสถานะก่อน git add

```text
README.md
config.py
train.py
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md
	config.py
	train.py

nothing added to commit but untracked files present (use "git add" to track)
```

<a id="commits"></a>

**ตั้งแต่ขั้นนี้ให้รันแต่ละบล็อกครั้งเดียวตามลำดับ** หลัง commit ให้เทียบผลใน Terminal กับผลรันจริงของขั้นนั้น อย่ารันคำสั่งที่ใช้ `>>` ซ้ำ เพราะจะเพิ่มข้อความเดิมต่อท้ายไฟล์อีกครั้ง

## 8. Commit 1 · เลือกเฉพาะ train.py

![ขั้นที่ 8 · เลือก train.py และตรวจประวัติรุ่นแรก](images/lab1-08.gif)

commit คือการบันทึกไฟล์ที่เลือกไว้เป็นหนึ่งรุ่น พร้อมข้อความว่าเปลี่ยนอะไร ทำเป็นสองจังหวะ: `git add` เลือกไฟล์ แล้ว `git commit` บันทึก ขั้นนี้เลือกไฟล์เดียว เพื่อให้เห็นว่าไม่จำเป็นต้องบันทึกทุกไฟล์พร้อมกัน

เลือกเฉพาะ `train.py` แล้วตรวจสถานะ

```bash
git add train.py
git status
```

**ผลรันจริง** เลือกเฉพาะ train.py

```text
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
	new file:   train.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md
	config.py
```

เมื่อเห็นเฉพาะ `train.py` ใน Changes to be committed และอีกสองไฟล์ใน Untracked files ให้บันทึก commit แรก หากผล `git log` เปิดแบบเต็มหน้าจอ ให้กด `q` เพื่อกลับมาที่พรอมต์

```bash
git commit -m "Add Iris script"
git status
git log --oneline
```

**ผลรันจริง** ประวัติ 1 commit

```text
[main (root-commit) d2d0420] Add Iris script
 1 file changed, 2 insertions(+)
 create mode 100644 train.py
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md
	config.py

nothing added to commit but untracked files present (use "git add" to track)
d2d0420 (HEAD -> main) Add Iris script
```

`(HEAD -> main)` ท้ายรหัสบอกว่าตอนนี้เราอยู่ที่ commit นี้บนสาขา `main` และจะเลื่อนไปอยู่ที่ commit ใหม่ทุกครั้ง (ในคลิปของแล็บนี้ไม่ได้แสดงส่วนนี้)

**ตรวจผล** เหลือ README.md กับ config.py ใต้ Untracked files บรรทัดแรกของ `git log --oneline` ต้องมีข้อความ `Add Iris script` รวมทั้งหมด 1 รายการ

## 9. Commit 2 · บันทึกสองไฟล์พร้อมกัน

![ขั้นที่ 9 · เลือกไฟล์ที่เหลือแล้วตรวจประวัติสองรุ่น](images/lab1-09.gif)

ตรวจว่าเหลือเฉพาะ README.md และ config.py ก่อนใช้ git add . ถ้าเห็นไฟล์อื่นให้เลือกสองชื่อนี้โดยตรงด้วย `git add README.md config.py` แทน

```bash
git add .
git status
```

**ผลรันจริง** รายการที่พร้อมบันทึก

```text
On branch main
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	new file:   README.md
	new file:   config.py
```

```bash
git commit -m "Add config and README"
git status
git log --oneline
```

**ผลรันจริง** ประวัติ 2 commit

```text
[main 4d173de] Add config and README
 2 files changed, 4 insertions(+)
 create mode 100644 README.md
 create mode 100644 config.py
On branch main
nothing to commit, working tree clean
4d173de (HEAD -> main) Add config and README
d2d0420 Add Iris script
```

**ตรวจผล** เห็น working tree clean และประวัติสองรายการ แม้มีสามไฟล์ บรรทัดแรกของ `git log --oneline` ต้องมีข้อความ `Add config and README` รวมทั้งหมด 2 รายการ

## 10. Commit 3 · เพิ่มวิธีรันใน README.md

![ขั้นที่ 10 · เพิ่มวิธีรันใน README.md แล้วตรวจประวัติสามรุ่น](images/lab1-10.gif)

เพิ่มข้อความหนึ่งบรรทัดในไฟล์เดิมแล้วเลือกเนื้อหาอีกครั้ง

```bash
echo 'Run python train.py' >> README.md
cat README.md
git add README.md
git commit -m "Add run instructions"
git status
git log --oneline
```

**ผลรันจริง** เนื้อหา README.md และประวัติ 3 commit

```text
# Iris
Train a decision tree.
Run python train.py
[main f7c0d06] Add run instructions
 1 file changed, 1 insertion(+)
On branch main
nothing to commit, working tree clean
f7c0d06 (HEAD -> main) Add run instructions
4d173de Add config and README
d2d0420 Add Iris script
```

**ตรวจผล** ชื่อไฟล์ยังเหมือนเดิม แต่มีรหัส commit ใหม่ บรรทัดแรกของ `git log --oneline` ต้องมีข้อความ `Add run instructions` รวมทั้งหมด 3 รายการ

## 11. Commit 4 · โหลดข้อมูล Iris

![ขั้นที่ 11 · โหลดข้อมูล Iris แล้วตรวจประวัติสี่รุ่น](images/lab1-11.gif)

รัน Python ก่อนบันทึก ตรวจว่าได้ `Iris` และ `(150, 4)` ซึ่งหมายถึง 150 ตัวอย่าง ตัวอย่างละ 4 คุณลักษณะ

```bash
echo 'from sklearn.datasets import load_iris
X, y = load_iris(return_X_y=True)
print(X.shape)' >> train.py
python train.py
```

**ผลรันจริง** จำนวนตัวอย่างและคุณลักษณะ

```text
Iris
(150, 4)
```

หากผลถูกต้อง ให้เลือกและบันทึกโค้ด

```bash
git add train.py
git commit -m "Load Iris data"
git status
git log --oneline
```

**ผลรันจริง** ประวัติ 4 commit

```text
[main 98fa5c9] Load Iris data
 1 file changed, 3 insertions(+)
On branch main
nothing to commit, working tree clean
98fa5c9 (HEAD -> main) Load Iris data
f7c0d06 Add run instructions
4d173de Add config and README
d2d0420 Add Iris script
```

**ตรวจผล** มีโค้ดโหลดข้อมูลแล้ว ยังไม่ได้ฝึกโมเดล บรรทัดแรกของ `git log --oneline` ต้องมีข้อความ `Load Iris data` รวมทั้งหมด 4 รายการ

## 12. Commit 5 · ฝึกต้นไม้ตัดสินใจ

![ขั้นที่ 12 · ฝึกโมเดลและตรวจประวัติห้ารุ่น](images/lab1-12.gif)

ต่อท้ายโค้ดฝึกโมเดลใน train.py จากเดิม ตรวจว่าได้ `3` จาก get_depth() ค่านี้คือความลึกของต้นไม้

```bash
echo 'from sklearn import tree
model = tree.DecisionTreeClassifier(
    max_depth=3, random_state=42)
model.fit(X, y)
print(model.get_depth())' >> train.py
python train.py
```

**ผลรันจริง** ความลึกของต้นไม้แสดงในบรรทัดสุดท้าย

```text
Iris
(150, 4)
3
```

หากผลถูกต้อง ให้เลือกและบันทึกโค้ด

```bash
git add train.py
git commit -m "Train Iris tree"
git status
git log --oneline
```

**ผลรันจริง** ประวัติ 5 commit

```text
[main 6f3696c] Train Iris tree
 1 file changed, 5 insertions(+)
On branch main
nothing to commit, working tree clean
6f3696c (HEAD -> main) Train Iris tree
98fa5c9 Load Iris data
f7c0d06 Add run instructions
4d173de Add config and README
d2d0420 Add Iris script
```

**ตรวจผล** บันทึกโค้ดฝึกโมเดลครบห้ารุ่น บรรทัดแรกของ `git log --oneline` ต้องมีข้อความ `Train Iris tree` รวมทั้งหมด 5 รายการ

<a id="check"></a>

## 13. ตรวจประวัติบน main

![ขั้นที่ 13 · ตรวจสาขา จำนวน commit และผู้เขียน แล้วออกจาก SSH](images/lab1-13.gif)

ขั้นสุดท้ายตรวจภาพรวมของงาน: อยู่ถูกโฟลเดอร์และสาขา ไม่มีไฟล์ค้างที่ยังไม่บันทึก มีประวัติครบ 5 รุ่น และผู้เขียนเป็นชื่อกับอีเมลที่ตั้งในขั้นที่ 3

```bash
pwd
git branch --show-current
git status
git log --oneline
git rev-list --count HEAD
git log -1 --format="%an <%ae>"
```

**ผลรันจริง** ตำแหน่ง สาขา สถานะ ประวัติ จำนวน commit และผู้เขียนล่าสุด

```text
/workspace/git-local
main
On branch main
nothing to commit, working tree clean
6f3696c (HEAD -> main) Train Iris tree
98fa5c9 Load Iris data
f7c0d06 Add run instructions
4d173de Add config and README
d2d0420 Add Iris script
5
Somchai Student <student@example.com>
```

ควรอยู่ใน `/workspace/git-local` บนสาขา `main` มีสถานะ `working tree clean` และนับได้ `5` รายการ บรรทัดสุดท้ายต้องเป็นชื่อและอีเมลของคุณเอง ไม่ใช่ `Somchai Student <student@example.com>` ของตัวอย่าง อ่านภาพจากซ้ายไปขวา ส่วนผล log แสดงรุ่นล่าสุดก่อน รหัสในเครื่องของคุณอาจต่างจากภาพเพราะข้อมูลผู้เขียนและเวลาบันทึกต่างกัน ให้เทียบข้อความและลำดับ

| โหนด | ข้อความ | ไฟล์ที่เปลี่ยน |
|---|---|---|
| 1 | Add Iris script | train.py |
| 2 | Add config and README | config.py และ README.md |
| 3 | Add run instructions | README.md |
| 4 | Load Iris data | train.py |
| 5 | Train Iris tree | train.py |

**ก่อนเริ่ม LAB 2** เก็บ `git-local` ไว้สำหรับทบทวน [LAB 2 · สร้าง Private Repository](../01_LAB2/README.md) จะเริ่มโปรเจกต์ใหม่ชื่อ `complaint-urgency` ในอีกโฟลเดอร์หนึ่ง

กลับไปที่โฟลเดอร์หลักก่อนเริ่มโปรเจกต์ถัดไป

```bash
cd /workspace
pwd
```

**ผลรันจริง**

```text
/workspace
```

หากจบการฝึกแล้วให้ออกจาก SSH

```bash
exit
```

**ผลรันจริง** หลังจากนี้จะกลับไปที่ PowerShell และคอนเทนเนอร์ยังทำงานอยู่

```text
logout
Connection to localhost closed.
```

---

[Week 02](../README.md) · [LAB 2 →](../01_LAB2/README.md)

# LAB 1 · กู้ไฟล์ที่พังด้วย git restore

[Week 04](../README.md) · [LAB 2 →](../01_LAB2/README.md)

## วัตถุประสงค์

มินรับช่วงโปรแกรมอ่านรหัสไปรษณีย์จากลายมือต่อจากก้อง วันแรกก็เผลอลบไฟล์ เขียนทับไฟล์ และเลือกไฟล์ผิดเข้า commit ทุกเรื่องนี้เกิดขึ้น**ก่อน commit** จึงแก้ได้ด้วยคำสั่งเดียวคือ `git restore`

![มินตกใจที่ postcodes.txt ตกลงถังขยะ ก้องชี้ให้ดูว่ากู้กลับมาได้](images/lab1-scene.png)

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. กู้ไฟล์ที่ลบหรือเขียนทับกลับมาได้ ทั้งไฟล์เดียวและทุกไฟล์
2. ถอนไฟล์ที่ `git add` ผิด โดยไม่เสียสิ่งที่แก้ไว้
3. บอกได้ว่า `git restore` คืนไฟล์จาก staging ไม่ใช่จาก commit ล่าสุดเสมอไป
4. ดึงไฟล์เดียวจากรุ่นเก่ามาดู โดยไฟล์อื่นไม่เปลี่ยน

## ทฤษฎีที่ใช้ในแล็บนี้

ไฟล์หนึ่งไฟล์มีได้ถึง 3 รุ่นในเวลาเดียวกัน คือรุ่นใน**โฟลเดอร์** รุ่นใน **staging** (หลัง `git add`) และรุ่นใน **commit** `git restore` คือการหยิบรุ่นหนึ่งมาทับอีกรุ่นหนึ่ง

| คำสั่ง | หยิบจาก | ไปทับที่ | ใช้เมื่อ | ฝึกในขั้น |
|---|---|---|---|---|
| `git restore ไฟล์` | staging | โฟลเดอร์ | แก้หรือลบไฟล์ผิด ยังไม่ `add` | 2, 5 |
| `git restore .` | staging | ทุกไฟล์ในโฟลเดอร์ | พังหลายไฟล์พร้อมกัน | 3 |
| `git restore --staged ไฟล์` | commit ล่าสุด | staging | `add` ผิดไฟล์ | 4 |
| `git restore --source=HEAD~3 ไฟล์` | commit ที่ระบุ | โฟลเดอร์ | อยากได้ไฟล์เดียวจากรุ่นเก่า | 6 |

ถ้ายังไม่ได้ `add` อะไรเลย รุ่นใน staging จะเหมือน commit ล่าสุด จึงดูเหมือนว่าไฟล์กลับไปเป็น commit ล่าสุด

> ⚠️ สิ่งที่แก้ไว้แต่ยังไม่เคย `add` หรือ commit เมื่อถูก `git restore` ทับแล้ว**กู้คืนไม่ได้** ก่อนสั่งให้ดูด้วย `git status` หรือ `git diff` ทุกครั้ง

## ภาพรวมของแล็บ

![ภาพรวม LAB 1 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 ไฟล์หายและถูกทับ · 3 กู้และถอนไฟล์ · 4 เลือกรุ่นที่จะคืน · 5 ตรวจผล](images/lab1-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 6 ขั้น

| ส่วนในภาพ | ทำอะไร | ทำในขั้น |
|---|---|---|
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วรับโปรเจกต์จากก้อง | เริ่มแล็บ, 1 |
| 2 · ไฟล์หายและถูกทับ | เผลอลบไฟล์ และพิมพ์ `>` แทน `>>` | 2ก, 3ก |
| 3 · กู้และถอนไฟล์ | กู้ด้วย `git restore` และถอนไฟล์ที่ `add` ผิด | 2ข–4 |
| 4 · เลือกรุ่นที่จะคืน | `add` แล้วแก้ต่อ และดึงไฟล์จากรุ่นเก่า | 5–6 |
| 5 · ตรวจผล | ประวัติมี 9 commit และไม่มีงานค้าง | 6ค |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้

```powershell
ssh -p 2222 root@localhost
```

![หน้าต่าง PowerShell จริง พิมพ์ ssh -p 2222 root@localhost ใส่รหัสผ่าน แล้วเข้าโฟลเดอร์ /workspace](../assets/login.gif)

ใส่รหัสผ่าน `passwd` (พิมพ์แล้วไม่ขึ้นบนจอ) เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว ถ้าขึ้น `Connection refused` ให้พิมพ์ `docker start devtools` ใน PowerShell ก่อน คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

ในบทนี้**คุณคือมิน** commit ที่คุณทำจะขึ้นชื่อที่ตั้งไว้ตั้งแต่ Week 02 ตรวจได้ด้วย `git config --get user.name` ถ้าไม่ขึ้นอะไร ให้ตั้งด้วย `git config --global user.name "ชื่อของคุณ"` และ `git config --global user.email "อีเมลของคุณ"` ก่อน

> รหัส commit ของคุณจะตรงกับคู่มือเฉพาะ 6 commit แรกที่ก้องทำไว้ ส่วน commit ที่คุณทำเองจะได้รหัสต่างจากคู่มือ ให้เทียบ**ข้อความและลำดับ**แทน และเวลาคำสั่งมีรหัส commit ให้ใช้รหัสจากเครื่องของคุณ

## 1. รับโปรเจกต์ต่อจากก้อง

**ก. ดาวน์โหลดโปรเจกต์**

โปรเจกต์นี้มีประวัติติดมาแล้ว จึงไม่ต้องสั่ง `git init` คำสั่ง `curl` ดาวน์โหลดไฟล์ และ `tar xz` แตกไฟล์ออกเป็นโฟลเดอร์ `digit-lab`

```bash
cd /workspace
curl -sL https://github.com/Tuchsanai/MLOps/raw/main/week04/starter/digit-lab.tar.gz | tar xz
ls
```

![LAB 1 ขั้น 1ก ดาวน์โหลดโปรเจกต์](images/lab1-01a.gif)

```text
$ curl -sL https://github.com/Tuchsanai/MLOps/raw/main/week04/starter/digit-lab.tar.gz | tar xz
$ ls
digit-lab
```

> ⚠️ ถ้ามีโฟลเดอร์ `digit-lab` อยู่แล้ว ให้เปลี่ยนชื่อเก็บไว้ก่อนด้วย `mv digit-lab digit-lab-old`

**ข. ดูไฟล์และประวัติ**

```bash
cd digit-lab
ls
git log --oneline
```

![LAB 1 ขั้น 1ข ดูไฟล์และประวัติ](images/lab1-01b.gif)

```text
$ ls
README.md  clean.py  postcodes.txt  reader.py
$ git log --oneline
e39464d (HEAD -> main) Explain how to run
5687d52 Add Bang Rak
fb272e4 Add README
e2c0658 Scale pixels to 0-1
2be8021 Read postcode from a letter
c52faaa Add digit reader
```

ก้องทำไว้ 6 commit ภาพนี้คือประวัติชุดเดียวกับที่เห็นในหน้าจอ แต่ละโนดคือ commit หนึ่งตัว ใต้โนดบอกว่าทำอะไรและแก้ไฟล์ไหน

![ประวัติ 6 commit ของก้อง เรียงจากเก่าไปใหม่: 1 c52faaa Add digit reader สร้างโปรแกรมอ่านตัวเลข · 2 2be8021 Read postcode from a letter อ่านรหัสจากซองแล้วบอกเขต · 3 e2c0658 Scale pixels to 0-1 ปรับความเข้มของภาพ · 4 fb272e4 Add README เพิ่มไฟล์อธิบายโปรเจกต์ · 5 5687d52 Add Bang Rak เพิ่มเขตบางรัก · 6 e39464d Explain how to run เพิ่มวิธีรันโปรแกรม โดย HEAD ชี้ main และ main ชี้ commit 6](images/lab1-history.png)

- ในภาพเรียงจาก**เก่าไปใหม่** (1 → 6) แต่ `git log` แสดง**ตัวใหม่สุดไว้บรรทัดแรก** ให้เทียบด้วยรหัส เช่น `e39464d` บรรทัดแรกคือโนด 6
- `HEAD -> main` ในหน้าจอ คือป้าย `HEAD` กับ `main` ในภาพ แปลว่าตอนนี้เราอยู่ที่ commit 6

ตอนนี้ในโฟลเดอร์มี 4 ไฟล์

| ไฟล์ | หน้าที่ |
|---|---|
| `reader.py` | อ่านตัวเลขลายมือ แล้วบอกว่าจดหมายต้องไปเขตไหน |
| `clean.py` | ปรับภาพก่อนอ่าน |
| `postcodes.txt` | รหัสไปรษณีย์กับชื่อเขต |
| `README.md` | วิธีใช้ |

**ค. ลองรัน**

```bash
python reader.py
```

![LAB 1 ขั้น 1ค ลองรัน](images/lab1-01c.gif)

```text
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 6 of 540 digits
```

บรรทัดแรกคือจดหมายหนึ่งซอง อ่านได้ `10520` ต้องส่งไป**ลาดกระบัง** บรรทัดที่สองคือการทดสอบกับตัวเลขอีก 540 ตัว อ่านผิด 6 ตัว จำสองบรรทัดนี้ไว้ เพราะใช้ตรวจว่าโปรแกรมยังดีอยู่ไหมตลอดทั้งบท

หลังรันครั้งแรกจะมีโฟลเดอร์ `__pycache__` เพิ่มขึ้นมา Python สร้างไว้เอง และก้องใส่ใน `.gitignore` แล้ว Git จึงไม่สนใจ

## 2. เผลอลบไฟล์

**ก. ลบไฟล์ผิด แล้วโปรแกรมพัง**

มินตั้งใจจะลบไฟล์อื่น แต่พิมพ์ชื่อผิด

```bash
rm postcodes.txt
python reader.py
```

![LAB 1 ขั้น 2ก ลบไฟล์ผิด แล้วโปรแกรมพัง](images/lab1-02a.gif)

```text
$ rm postcodes.txt
$ python reader.py
Traceback (most recent call last):
  File "/workspace/digit-lab/reader.py", line 16, in <module>
    areas = dict(line.split(maxsplit=1) for line in open("postcodes.txt"))
                                                    ^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'postcodes.txt'
```

บรรทัดสุดท้ายบอกสาเหตุ คือหา `postcodes.txt` ไม่เจอ

**ข. ถาม Git ว่าอะไรหายไป**

```bash
git status
```

![LAB 1 ขั้น 2ข ถาม Git ว่าอะไรหายไป](images/lab1-02b.gif)

```text
$ git status
On branch main
Changes not staged for commit:
  (use "git add/rm <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	deleted:    postcodes.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

`deleted: postcodes.txt` แปลว่าไฟล์หายจากโฟลเดอร์ แต่ Git ยังมีรุ่นที่เก็บไว้ และบอกคำสั่งกู้ให้ในวงเล็บด้วย

**ค. กู้ไฟล์กลับมา**

```bash
git restore postcodes.txt
ls
python reader.py
```

![LAB 1 ขั้น 2ค กู้ไฟล์กลับมา](images/lab1-02c.gif)

```text
$ git restore postcodes.txt
$ ls
README.md  __pycache__  clean.py  postcodes.txt  reader.py
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 6 of 540 digits
```

`git restore` สำเร็จแล้วไม่พิมพ์อะไร ให้ดูผลจาก `ls` และการรัน

**ตรวจผล** `postcodes.txt` กลับมา และโปรแกรมอ่านได้ `10520 Lat Krabang` เหมือนเดิม

## 3. เขียนทับสองไฟล์พร้อมกัน

**ก. พิมพ์ > แทน >>**

มินจะเพิ่มเขตคลองเตย และเพิ่มคำอธิบายใน README แต่พิมพ์ `>` ตัวเดียว ซึ่งแปลว่า**เขียนทับทั้งไฟล์** (ต้องใช้ `>>` จึงจะต่อท้าย)

```bash
echo '10110 Khlong Toei' > postcodes.txt
echo 'Area names: postcodes.txt' > README.md
python reader.py
git diff --stat
```

![LAB 1 ขั้น 3ก พิมพ์ > แทน >>](images/lab1-03a.gif)

```text
$ echo '10110 Khlong Toei' > postcodes.txt
$ echo 'Area names: postcodes.txt' > README.md
$ python reader.py
Letter: 10520 unknown
Wrong: 6 of 540 digits
$ git diff --stat
 README.md     | 3 +--
 postcodes.txt | 4 +---
 2 files changed, 2 insertions(+), 5 deletions(-)
```

จดหมายกลายเป็น `unknown` เพราะรายชื่อเขตเดิมหายหมด และ `git diff --stat` บอกว่าพังสองไฟล์

**ข. กู้ทุกไฟล์ในครั้งเดียว**

จุด `.` แปลว่าทุกไฟล์ในโฟลเดอร์นี้

```bash
git restore .
git status
cat postcodes.txt
```

![LAB 1 ขั้น 3ข กู้ทุกไฟล์ในครั้งเดียว](images/lab1-03b.gif)

```text
$ git restore .
$ git status
On branch main
nothing to commit, working tree clean
$ cat postcodes.txt
10520 Lat Krabang
10530 Nong Chok
10500 Bang Rak
```

ทั้งสองไฟล์กลับมา และขึ้น `working tree clean`

**ค. ทำใหม่ให้ถูก แล้ว commit**

```bash
echo '10110 Khlong Toei' >> postcodes.txt
git add postcodes.txt
git commit -m "Add Khlong Toei"
```

![LAB 1 ขั้น 3ค ทำใหม่ให้ถูก แล้ว commit](images/lab1-03c.gif)

```text
$ echo '10110 Khlong Toei' >> postcodes.txt
$ git add postcodes.txt
$ git commit -m "Add Khlong Toei"
[main ce1bbec] Add Khlong Toei
 1 file changed, 1 insertion(+)
```

`1 insertion(+)` แปลว่าเพิ่มหนึ่งบรรทัด ไม่มีบรรทัดไหนถูกลบ

## 4. add ไฟล์ผิด

**ก. เลือกทั้งโฟลเดอร์ แล้วมีไฟล์ส่วนตัวติดมา**

`memo.txt` เป็นโน้ตของมินเอง ไม่ควรอยู่ในโปรเจกต์ แต่ `git add .` เลือกมาทั้งหมด

```bash
echo 'call the post office on Monday' > memo.txt
echo 'Area names: postcodes.txt' >> README.md
git add .
git status
```

![LAB 1 ขั้น 4ก เลือกทั้งโฟลเดอร์ แล้วมีไฟล์ส่วนตัวติดมา](images/lab1-04a.gif)

```text
$ echo 'call the post office on Monday' > memo.txt
$ echo 'Area names: postcodes.txt' >> README.md
$ git add .
$ git status
On branch main
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   README.md
	new file:   memo.txt

```

ใต้ `Changes to be committed` มีทั้ง `README.md` ที่ตั้งใจ และ `memo.txt` ที่ไม่ได้ตั้งใจ

**ข. ถอนเฉพาะ memo.txt**

```bash
git restore --staged memo.txt
git status
cat memo.txt
```

![LAB 1 ขั้น 4ข ถอนเฉพาะ memo.txt](images/lab1-04b.gif)

```text
$ git restore --staged memo.txt
$ git status
On branch main
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   README.md

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	memo.txt

$ cat memo.txt
call the post office on Monday
```

`memo.txt` ย้ายไปอยู่ใต้ `Untracked files` แต่ตัวไฟล์และข้อความข้างในยังอยู่ครบ `--staged` ถอนออกจากรายการที่จะ commit เท่านั้น

**ค. commit เฉพาะที่ต้องการ**

```bash
git commit -m "Explain postcodes file"
rm memo.txt
git status
```

![LAB 1 ขั้น 4ค commit เฉพาะที่ต้องการ](images/lab1-04c.gif)

```text
$ git commit -m "Explain postcodes file"
[main a0b5544] Explain postcodes file
 1 file changed, 1 insertion(+)
$ rm memo.txt
$ git status
On branch main
nothing to commit, working tree clean
```

commit นี้มีไฟล์เดียวคือ `README.md`

## 5. add แล้วแก้ต่อ: restore คืนจากไหน

**ก. add หนึ่งบรรทัด แล้วเพิ่มอีกบรรทัดที่ผิด**

```bash
echo '10400 Phaya Thai' >> postcodes.txt
git add postcodes.txt
echo '99999 Test' >> postcodes.txt
git status
```

![LAB 1 ขั้น 5ก add หนึ่งบรรทัด แล้วเพิ่มอีกบรรทัดที่ผิด](images/lab1-05a.gif)

```text
$ echo '10400 Phaya Thai' >> postcodes.txt
$ git add postcodes.txt
$ echo '99999 Test' >> postcodes.txt
$ git status
On branch main
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   postcodes.txt

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   postcodes.txt

```

`postcodes.txt` ขึ้น**สองที่** ใน staging มีบรรทัดพญาไท ส่วนในโฟลเดอร์มีทั้งพญาไทและ `99999 Test`

**ข. คืนไฟล์ แล้วดูว่าได้รุ่นไหน**

ลองทายก่อนกด Enter ว่าบรรทัดพญาไทจะหายไปด้วยไหม

```bash
git restore postcodes.txt
cat postcodes.txt
```

![LAB 1 ขั้น 5ข คืนไฟล์ แล้วดูว่าได้รุ่นไหน](images/lab1-05b.gif)

```text
$ git restore postcodes.txt
$ cat postcodes.txt
10520 Lat Krabang
10530 Nong Chok
10500 Bang Rak
10110 Khlong Toei
10400 Phaya Thai
```

`99999 Test` หายไป แต่**พญาไทยังอยู่** เพราะ `git restore` คืนจาก staging ซึ่งเป็นรุ่นที่ `add` ไว้ ไม่ใช่จาก commit ล่าสุด

**ค. commit งานที่ถูกต้อง**

```bash
git commit -m "Add Phaya Thai"
git log --oneline
```

![LAB 1 ขั้น 5ค commit งานที่ถูกต้อง](images/lab1-05c.gif)

```text
$ git commit -m "Add Phaya Thai"
[main 22034dd] Add Phaya Thai
 1 file changed, 1 insertion(+)
$ git log --oneline
22034dd (HEAD -> main) Add Phaya Thai
a0b5544 Explain postcodes file
ce1bbec Add Khlong Toei
e39464d Explain how to run
5687d52 Add Bang Rak
fb272e4 Add README
e2c0658 Scale pixels to 0-1
2be8021 Read postcode from a letter
c52faaa Add digit reader
```

## 6. ดึงไฟล์เดียวจากรุ่นเก่า

**ก. ย้อนเฉพาะ postcodes.txt ไป 3 commit**

ก้องอยากดูว่าก่อนมินมาแก้ มีเขตอะไรบ้าง `HEAD~3` แปลว่านับถอยหลังจาก commit ล่าสุดไป 3 ตัว คือ `Explain how to run`

```bash
git restore --source=HEAD~3 postcodes.txt
cat postcodes.txt
cat README.md
```

![LAB 1 ขั้น 6ก ย้อนเฉพาะ postcodes.txt ไป 3 commit](images/lab1-06a.gif)

```text
$ git restore --source=HEAD~3 postcodes.txt
$ cat postcodes.txt
10520 Lat Krabang
10530 Nong Chok
10500 Bang Rak
$ cat README.md
# Digit reader
Run: python reader.py
Area names: postcodes.txt
```

`postcodes.txt` เหลือ 3 เขตเหมือนตอนที่ก้องส่งงาน แต่ `README.md` ยังเป็นรุ่นล่าสุด เพราะเราระบุแค่ไฟล์เดียว

**ข. ตรวจว่าประวัติไม่เปลี่ยน**

```bash
git status
git log --oneline -3
```

![LAB 1 ขั้น 6ข ตรวจว่าประวัติไม่เปลี่ยน](images/lab1-06b.gif)

```text
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   postcodes.txt

no changes added to commit (use "git add" and/or "git commit -a")
$ git log --oneline -3
22034dd (HEAD -> main) Add Phaya Thai
a0b5544 Explain postcodes file
ce1bbec Add Khlong Toei
```

Git มองว่าไฟล์ถูก**แก้** (`modified`) ส่วนประวัติยังอยู่ครบ ถ้าอยากใช้รุ่นนี้จริงก็ `add` แล้ว commit ได้

**ค. ดูเสร็จแล้ว กลับมารุ่นล่าสุด**

```bash
git restore postcodes.txt
git status
python reader.py
```

![LAB 1 ขั้น 6ค ดูเสร็จแล้ว กลับมารุ่นล่าสุด](images/lab1-06c.gif)

```text
$ git restore postcodes.txt
$ git status
On branch main
nothing to commit, working tree clean
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 6 of 540 digits
```

**ตรวจผล** ขึ้น `working tree clean` และอ่านได้ `10520 Lat Krabang` อ่านผิด 6 ตัวเท่าเดิม

## โจทย์ฝึก

ลองตอบเองก่อนเปิดเฉลย

**ข้อ 1** แก้ `clean.py` ผิด แล้ว `git add clean.py` ไปแล้ว อยากให้ไฟล์กลับเป็นรุ่นของ commit ล่าสุด ต้องพิมพ์อะไรบ้าง

<details><summary>ดูเฉลย</summary>

```bash
echo 'oops' >> clean.py
git add clean.py
git restore --staged clean.py
git restore clean.py
git status
```

```text
$ echo 'oops' >> clean.py
$ git add clean.py
$ git restore --staged clean.py
$ git restore clean.py
$ git status
On branch main
nothing to commit, working tree clean
```

ถ้าสั่ง `git restore clean.py` อย่างเดียวจะไม่เปลี่ยน เพราะรุ่นใน staging ก็ผิดเหมือนกัน ต้องถอนออกจาก staging ก่อน แล้วค่อยคืนไฟล์

</details>

**ข้อ 2** สร้างไฟล์ใหม่ `draft.txt` ที่ยังไม่เคย `add` แล้วสั่ง `git restore .` ไฟล์นี้จะหายไปไหม

<details><summary>ดูเฉลย</summary>

```bash
echo 'draft' > draft.txt
git restore .
ls
rm draft.txt
```

```text
$ echo 'draft' > draft.txt
$ git restore .
$ ls
README.md  __pycache__  clean.py  draft.txt  postcodes.txt  reader.py
$ rm draft.txt
```

ไม่หาย เพราะ Git ยังไม่เคยรู้จักไฟล์นี้ `git restore` จึงไม่แตะ

</details>

## สรุป

- แก้หรือลบผิด ยังไม่ `add` → `git restore ไฟล์` หรือ `git restore .`
- `add` ผิดไฟล์ → `git restore --staged ไฟล์` ตัวไฟล์ไม่เปลี่ยน
- อยากได้ไฟล์เดียวจากรุ่นเก่า → `git restore --source=รุ่น ไฟล์`
- ทั้งหมดนี้**ไม่เปลี่ยนประวัติ** แต่งานที่ยังไม่เคย `add` หรือ commit เมื่อถูกทับแล้วกู้ไม่ได้

[LAB 2 · จัด commit ให้เรียบร้อยด้วย git reset →](../01_LAB2/README.md)

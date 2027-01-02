# LAB 1 · กู้คืนไฟล์ด้วย git restore

[Week 04](../README.md) · [LAB 2 →](../01_LAB2/README.md)

## วัตถุประสงค์

มินรับช่วงโปรแกรมอ่านรหัสไปรษณีย์จากลายมือต่อจากก้อง วันแรกก็เผลอลบไฟล์ เขียนทับไฟล์ และเลือกไฟล์ผิด ทุกเรื่องนี้เกิดขึ้น**ก่อน commit** จึงแก้ได้ด้วยคำสั่งเดียวคือ `git restore`

![มินตกใจที่ postcodes.txt ตกลงถังขยะ ก้องชี้ให้ดูว่ากู้กลับมาได้](images/lab1-scene.png)

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. กู้คืนไฟล์ที่ลบหรือเขียนทับ ทั้งไฟล์เดียวและทุกไฟล์
2. นำไฟล์ที่ `git add` ผิดออกจาก Staging Area โดยตัวไฟล์ไม่หาย
3. อธิบายได้ว่า `git restore` คืนไฟล์จาก Staging Area ไม่ใช่จาก commit ล่าสุดเสมอไป
4. นำไฟล์จาก commit เก่ามาดู ทั้งไฟล์เดียวและทุกไฟล์ โดย history ไม่เปลี่ยน

## ทฤษฎีที่ใช้ในแล็บนี้

ไฟล์หนึ่งไฟล์มีได้ถึง 3 ฉบับในเวลาเดียวกัน คือฉบับใน **Working Directory** (ไฟล์ที่เห็นในโฟลเดอร์) ฉบับใน **Staging Area** (หลัง `git add`) และฉบับใน **commit** ส่วน `git restore` คือการหยิบฉบับหนึ่งไปแทนอีกฉบับหนึ่ง

ทุกรูปแบบในตารางนี้มีขั้นให้ฝึกครบ

| รูปแบบคำสั่ง | หยิบจาก | ไปแทนที่ | ใช้เมื่อ | สไลด์ | ฝึกในขั้น |
|---|---|---|---|---|---|
| `git restore <file>` | Staging Area | Working Directory | แก้หรือลบไฟล์ผิด ยังไม่ `git add` | [6](../Week04_Git_Slides.html#6) | 2, 5 |
| `git restore .` | Staging Area | ทุกไฟล์ใน Working Directory | ผิดหลายไฟล์พร้อมกัน | [6](../Week04_Git_Slides.html#6) | 3 |
| `git restore --staged <file>` | `HEAD` | Staging Area | `git add` ผิดไฟล์ | [7](../Week04_Git_Slides.html#7) | 4 |
| `git restore --source=HEAD~N <file>` | commit ที่ระบุ | ไฟล์เดียวใน Working Directory | ต้องการไฟล์เดียวจาก commit เก่า | [8](../Week04_Git_Slides.html#8) | 6ก |
| `git restore --source=HEAD~N .` | commit ที่ระบุ | ทุกไฟล์ใน Working Directory | ต้องการทุกไฟล์จาก commit เก่า | [8](../Week04_Git_Slides.html#8) | 6ง |

ถ้ายังไม่ได้ `git add` อะไรเลย ฉบับใน Staging Area จะเหมือน commit ล่าสุด จึงดูเหมือนว่าไฟล์กลับไปเป็น commit ล่าสุด

> ⚠️ การแก้ไขที่ไม่เคย `git add` หรือ commit เมื่อถูก `git restore` แทนที่แล้ว**กู้คืนไม่ได้** ให้ตรวจด้วย `git status` หรือ `git diff` ก่อนทุกครั้ง

## ภาพรวมของแล็บ

![ภาพรวม LAB 1 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 ไฟล์หายและถูกทับ · 3 นำออกจาก Staging Area · 4 เลือก version ที่จะคืน · 5 ตรวจผล](images/lab1-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 6 ขั้น

| ส่วนในภาพ | ทำอะไร | ทำในขั้น |
|---|---|---|
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วรับโครงการจากก้อง | เริ่มแล็บ, 1 |
| 2 · ไฟล์หายและถูกทับ | กู้คืนไฟล์เดียว แล้วกู้คืนทุกไฟล์ | 2–3 |
| 3 · นำออกจาก Staging Area | `git add` ผิดไฟล์ แล้วนำออกด้วย `--staged` | 4 |
| 4 · เลือก version ที่จะคืน | แก้ต่อหลัง `git add` และนำไฟล์มาจาก commit เก่า | 5–6 |
| 5 · ตรวจผล | `HEAD` ยังอยู่ที่ commit 9 และไม่มีงานค้าง | 6จ |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้

```powershell
ssh -p 2222 root@localhost
```

![หน้าต่าง PowerShell จริง พิมพ์ ssh -p 2222 root@localhost ใส่รหัสผ่าน แล้วเข้าโฟลเดอร์ /workspace](../assets/login.gif)

ใส่รหัสผ่าน `passwd` (พิมพ์แล้วไม่ขึ้นบนจอ) เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว ถ้าขึ้น `Connection refused` ให้พิมพ์ `docker start devtools` ใน PowerShell ก่อน คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

ในบทนี้**คุณคือมิน** commit ที่คุณทำจะขึ้นชื่อที่ตั้งไว้ตั้งแต่ Week 02 ตรวจได้ด้วย `git config --get user.name` ถ้าไม่ขึ้นอะไร ให้ตั้งด้วย `git config --global user.name "ชื่อของคุณ"` และ `git config --global user.email "อีเมลของคุณ"` ก่อน

> รหัส commit ของคุณจะตรงกับคู่มือเฉพาะ 6 commit แรกที่ก้องทำไว้ ส่วน commit ที่คุณทำเองจะได้รหัสต่างจากคู่มือ ให้เทียบ**ข้อความและลำดับ**แทน และเมื่อคำสั่งมีรหัส commit ให้ใช้รหัสจากเครื่องของคุณ

## 1. รับโครงการต่อจากก้อง

**ก. ดาวน์โหลดโครงการ**

> ⚠️ ถ้ามีโฟลเดอร์ `/workspace/digit-lab` อยู่แล้ว ให้เปลี่ยนชื่อเก็บไว้ก่อนด้วย `mv /workspace/digit-lab /workspace/digit-lab-old` มิฉะนั้นไฟล์เดิมจะถูกเขียนทับ

โครงการนี้มี history ติดมาแล้ว จึงไม่ต้องใช้ `git init` คำสั่ง `curl` ดาวน์โหลดไฟล์ และ `tar xz` แตกไฟล์ออกเป็นโฟลเดอร์ `digit-lab`

```bash
cd /workspace
curl -sL https://github.com/Tuchsanai/MLOps/raw/main/week04/starter/digit-lab.tar.gz | tar xz
ls
```

![LAB 1 ขั้น 1ก ดาวน์โหลดโครงการ](images/lab1-01a.gif)

```text
$ curl -sL https://github.com/Tuchsanai/MLOps/raw/main/week04/starter/digit-lab.tar.gz | tar xz
$ ls
digit-lab
```

**ข. ดูไฟล์และ history**

```bash
cd digit-lab
ls
git log --oneline
```

![LAB 1 ขั้น 1ข ดูไฟล์และ history](images/lab1-01b.gif)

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

ก้องทำไว้ 6 commit ภาพนี้คือ history ชุดเดียวกับที่เห็นในหน้าจอ แต่ละโหนดคือ commit หนึ่งตัว ใต้โหนดบอกว่าทำอะไรและแก้ไฟล์ใด

![history 6 commit ของก้อง เรียงจากเก่าไปใหม่: 1 c52faaa Add digit reader สร้างโปรแกรมอ่านตัวเลข · 2 2be8021 Read postcode from a letter อ่านรหัสจากซองแล้วบอกเขต · 3 e2c0658 Scale pixels to 0-1 ปรับความเข้มของภาพ · 4 fb272e4 Add README เพิ่มไฟล์อธิบายโครงการ · 5 5687d52 Add Bang Rak เพิ่มเขตบางรัก · 6 e39464d Explain how to run เพิ่มวิธีรันโปรแกรม โดย HEAD ชี้ main และ main ชี้ commit 6](images/lab1-history.png)

- ในภาพเรียงจาก**เก่าไปใหม่** (1 → 6) แต่ `git log` แสดง**ตัวใหม่สุดไว้บรรทัดแรก** ให้เทียบด้วยรหัส เช่น `e39464d` บรรทัดแรกคือโหนด 6
- `HEAD -> main` ในหน้าจอ คือป้าย `HEAD` กับ `main` ในภาพ แปลว่าตอนนี้อยู่ที่ commit 6

คำสั่ง `ls` แสดง 4 ไฟล์ ส่วน `.gitignore` ไม่แสดง เพราะชื่อขึ้นต้นด้วยจุด

| ไฟล์ | หน้าที่ |
|---|---|
| `reader.py` | อ่านตัวเลขลายมือ แล้วบอกว่าจดหมายต้องไปเขตใด |
| `clean.py` | ปรับภาพก่อนอ่าน |
| `postcodes.txt` | รหัสไปรษณีย์กับชื่อเขต |
| `README.md` | วิธีใช้ |

**ค. ทดลองรัน**

```bash
python reader.py
```

![LAB 1 ขั้น 1ค ทดลองรัน](images/lab1-01c.gif)

```text
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 6 of 540 digits
```

บรรทัดแรกคือจดหมายหนึ่งซอง อ่านได้ `10520` ต้องส่งไป**ลาดกระบัง** บรรทัดที่สองคือการทดสอบกับตัวเลขอีก 540 ตัว อ่านผิด 6 ตัว จำสองบรรทัดนี้ไว้ เพราะใช้ตรวจว่าโปรแกรมยังทำงานถูกต้องตลอดทั้งบท

หลังรันครั้งแรกจะมีโฟลเดอร์ `__pycache__` เพิ่มขึ้นมา Python สร้างไว้เอง และก้องใส่ใน `.gitignore` แล้ว Git จึงไม่ติดตาม

## 2. กู้คืนไฟล์เดียวที่ลบไป

**สถานการณ์:** มินตั้งใจจะลบไฟล์อื่น แต่พิมพ์ชื่อผิด

**ก. ลบไฟล์ผิด แล้วโปรแกรมหยุดทำงาน**

```bash
rm postcodes.txt
python reader.py
```

![LAB 1 ขั้น 2ก ลบไฟล์ผิด แล้วโปรแกรมหยุดทำงาน](images/lab1-02a.gif)

```text
$ rm postcodes.txt
$ python reader.py
Traceback (most recent call last):
  File "/workspace/digit-lab/reader.py", line 16, in <module>
    areas = dict(line.split(maxsplit=1) for line in open("postcodes.txt"))
                                                    ^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'postcodes.txt'
```

บรรทัดสุดท้ายบอกสาเหตุ คือไม่พบ `postcodes.txt`

**ข. ตรวจว่าไฟล์ใดหายไป**

```bash
git status
```

![LAB 1 ขั้น 2ข ตรวจว่าไฟล์ใดหายไป](images/lab1-02b.gif)

```text
$ git status
On branch main
Changes not staged for commit:
  (use "git add/rm <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	deleted:    postcodes.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

`deleted: postcodes.txt` แปลว่าไฟล์หายจาก Working Directory แต่ใน Staging Area ยังมีฉบับเดิมอยู่ และ Git แนะนำคำสั่งกู้คืนไว้ในวงเล็บด้วย

**ค. กู้คืนไฟล์**

```bash
git restore postcodes.txt
ls
python reader.py
```

![LAB 1 ขั้น 2ค กู้คืนไฟล์](images/lab1-02c.gif)

```text
$ git restore postcodes.txt
$ ls
README.md  __pycache__  clean.py  postcodes.txt  reader.py
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 6 of 540 digits
```

`git restore` ทำสำเร็จแล้วไม่แสดงข้อความ ให้ดูผลจาก `ls` และการรัน

**ตรวจผล** `postcodes.txt` กลับมา และโปรแกรมอ่านได้ `10520 Lat Krabang` เหมือนเดิม

**ทบทวนทฤษฎี** [สไลด์หน้า 6 ขั้น 3–7](../Week04_Git_Slides.html#6.3)

## 3. กู้คืนทุกไฟล์ที่ถูกเขียนทับ

**สถานการณ์:** มินจะเพิ่มเขตคลองเตย และเพิ่มคำอธิบายใน README แต่พิมพ์ `>` ตัวเดียวแทน `>>`

![ซ้าย: เครื่องหมาย > เขียนทับทั้งไฟล์ บรรทัดเดิมหายหมด · ขวา: เครื่องหมาย >> ต่อท้ายไฟล์ บรรทัดเดิมอยู่ครบ](images/lab1-write.jpg)

**ก. เขียนทับสองไฟล์โดยไม่ตั้งใจ**

```bash
echo '10110 Khlong Toei' > postcodes.txt
echo 'Area names: postcodes.txt' > README.md
python reader.py
git diff --stat
```

![LAB 1 ขั้น 3ก เขียนทับสองไฟล์โดยไม่ตั้งใจ](images/lab1-03a.gif)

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

จดหมายกลายเป็น `unknown` เพราะรายชื่อเขตเดิมหายหมด และ `git diff --stat` แสดงว่ามีสองไฟล์ที่เปลี่ยน

**ข. กู้คืนทุกไฟล์ในครั้งเดียว**

จุด `.` หมายถึงทุกไฟล์ในโฟลเดอร์นี้

```bash
git restore .
git status
cat postcodes.txt
```

![LAB 1 ขั้น 3ข กู้คืนทุกไฟล์ในครั้งเดียว](images/lab1-03b.gif)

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

**ตรวจผล** `1 insertion(+)` แปลว่าเพิ่มหนึ่งบรรทัด ไม่มีบรรทัดใดถูกลบ นี่คือ commit 7

**ทบทวนทฤษฎี** [สไลด์หน้า 6 ขั้น 10–13](../Week04_Git_Slides.html#6.10)

## 4. นำไฟล์ที่ไม่ต้องการออกจาก Staging Area

**สถานการณ์:** `memo.txt` เป็นบันทึกส่วนตัวของมิน ไม่ควรอยู่ในโครงการ แต่ `git add .` เลือกมาทุกไฟล์

![มินหยิบ memo.txt ออกจากถาด Staging Area ส่วน memo.txt บนโต๊ะ Working Directory ยังอยู่ที่เดิม และ README.md ยังอยู่ในถาด](images/lab1-tray.jpg)

**ก. เลือกทุกไฟล์ แล้วมีไฟล์ส่วนตัวติดมา**

```bash
echo 'call the post office on Monday' > memo.txt
echo 'Area names: postcodes.txt' >> README.md
git add .
git status
```

![LAB 1 ขั้น 4ก เลือกทุกไฟล์ แล้วมีไฟล์ส่วนตัวติดมา](images/lab1-04a.gif)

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

ใต้ `Changes to be committed` มีทั้ง `README.md` ที่ต้องการ และ `memo.txt` ที่ไม่ต้องการ

**ข. นำเฉพาะ memo.txt ออก**

```bash
git restore --staged memo.txt
git status
cat memo.txt
```

![LAB 1 ขั้น 4ข นำเฉพาะ memo.txt ออก](images/lab1-04b.gif)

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

| ไฟล์ | Working Directory | Staging Area |
|---|---|---|
| `memo.txt` | อยู่ที่เดิม ข้อความครบ | นำออกแล้ว |
| `README.md` | ไม่เปลี่ยน | ยังรอ commit |

`memo.txt` จึงย้ายไปอยู่ใต้ `Untracked files`

**ค. commit เฉพาะที่ต้องการ**

เมื่อ commit แล้ว ให้ลบ `memo.txt` เพราะเป็นไฟล์สำหรับฝึกเท่านั้น ไฟล์นี้ไม่เคยอยู่ใน commit จึงใช้ `git restore` กู้คืนไม่ได้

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

**ตรวจผล** commit 8 มีไฟล์เดียวคือ `README.md`

**ทบทวนทฤษฎี** [สไลด์หน้า 7](../Week04_Git_Slides.html#7)

## 5. แก้ต่อหลัง git add: ไฟล์คืนจากที่ใด

**สถานการณ์:** มินเพิ่มเขตพญาไทแล้ว `git add` ไว้ จากนั้นเผลอเพิ่มบรรทัดที่ผิดต่อท้าย

**ก. ให้สองพื้นที่มีเนื้อหาต่างกัน**

```bash
echo '10400 Phaya Thai' >> postcodes.txt
git add postcodes.txt
echo '99999 Test' >> postcodes.txt
git status
```

![LAB 1 ขั้น 5ก ให้สองพื้นที่มีเนื้อหาต่างกัน](images/lab1-05a.gif)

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

`postcodes.txt` ขึ้น**สองที่** เพราะสองพื้นที่เก็บคนละฉบับ

| พื้นที่ | `10400 Phaya Thai` | `99999 Test` |
|---|---|---|
| Working Directory | มี | มี |
| Staging Area | มี | ไม่มี |
| commit ล่าสุด | ไม่มี | ไม่มี |

**ข. คืนไฟล์ แล้วดูว่าได้ฉบับใด**

ลองทายก่อนกด Enter ว่าบรรทัดพญาไทจะหายไปด้วยหรือไม่

```bash
git restore postcodes.txt
cat postcodes.txt
```

![LAB 1 ขั้น 5ข คืนไฟล์ แล้วดูว่าได้ฉบับใด](images/lab1-05b.gif)

```text
$ git restore postcodes.txt
$ cat postcodes.txt
10520 Lat Krabang
10530 Nong Chok
10500 Bang Rak
10110 Khlong Toei
10400 Phaya Thai
```

`99999 Test` หายไป แต่**พญาไทยังอยู่** เพราะ `git restore` คืนจาก Staging Area ซึ่งเป็นฉบับที่ `git add` ไว้ ไม่ใช่จาก commit ล่าสุด

![ลูกศรจากถาด Staging Area ที่มี 10400 Phaya Thai ไปยังแผ่นกระดาษใน Working Directory ส่วนแถบ 99999 Test ตกลงถังขยะ](images/lab1-source.jpg)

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

**ตรวจผล** history มี 9 commit ตัวบนสุดคือ `Add Phaya Thai`

**ทบทวนทฤษฎี** [สไลด์หน้า 6 ขั้น 8–9](../Week04_Git_Slides.html#6.8)

## 6. นำไฟล์มาจาก commit เก่า

**สถานการณ์:** ก้องต้องการดูว่าก่อนมินมาแก้ มีเขตใดบ้าง `HEAD~3` หมายถึงนับย้อนจาก commit ล่าสุดไป 3 ตัว คือ commit 6

![กราฟ commit 6 ถึง 9 HEAD และ main ชี้ commit 9 ส่วน HEAD~3 คือ commit 6 ไฟล์ถูกคัดลอกจาก commit 6 มาที่ Working Directory](images/lab1-graph6.png)

**ก. นำ postcodes.txt มาไฟล์เดียว**

```bash
git restore --source=HEAD~3 postcodes.txt
cat postcodes.txt
cat README.md
```

![LAB 1 ขั้น 6ก นำ postcodes.txt มาไฟล์เดียว](images/lab1-06a.gif)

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

`postcodes.txt` เหลือ 3 เขตเหมือนตอนที่ก้องส่งงาน แต่ `README.md` ยังเป็นฉบับล่าสุด เพราะระบุแค่ไฟล์เดียว

**ข. ตรวจว่า history ไม่เปลี่ยน**

```bash
git status
git log --oneline -3
```

![LAB 1 ขั้น 6ข ตรวจว่า history ไม่เปลี่ยน](images/lab1-06b.gif)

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

Git แสดงว่าไฟล์ถูก**แก้** (`modified`) ส่วน history ยังอยู่ครบ หากต้องการใช้ฉบับนี้ต่อ ให้ `git add` แล้ว commit

**ค. กลับมาเป็นฉบับล่าสุด**

```bash
git restore postcodes.txt
git status
python reader.py
```

![LAB 1 ขั้น 6ค กลับมาเป็นฉบับล่าสุด](images/lab1-06c.gif)

```text
$ git restore postcodes.txt
$ git status
On branch main
nothing to commit, working tree clean
$ python reader.py
Letter: 10520 Lat Krabang
Wrong: 6 of 540 digits
```

**ง. นำทุกไฟล์มาจาก commit 6**

คราวนี้ใช้จุด `.` แทนชื่อไฟล์

```bash
git restore --source=HEAD~3 .
git status
git diff --stat
```

![LAB 1 ขั้น 6ง นำทุกไฟล์มาจาก commit 6](images/lab1-06d.gif)

```text
$ git restore --source=HEAD~3 .
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   README.md
	modified:   postcodes.txt

no changes added to commit (use "git add" and/or "git commit -a")
$ git diff --stat
 README.md     | 1 -
 postcodes.txt | 2 --
 2 files changed, 3 deletions(-)
```

เปลี่ยนสองไฟล์คือ `README.md` และ `postcodes.txt` เครื่องหมาย `-` คือบรรทัดที่มินเพิ่มไว้หลัง commit 6 ซึ่งตอนนี้ไม่อยู่ในไฟล์

**จ. กลับมาเป็นฉบับล่าสุดทุกไฟล์**

```bash
git restore .
git status
git log --oneline -1
```

![LAB 1 ขั้น 6จ กลับมาเป็นฉบับล่าสุดทุกไฟล์](images/lab1-06e.gif)

```text
$ git restore .
$ git status
On branch main
nothing to commit, working tree clean
$ git log --oneline -1
22034dd (HEAD -> main) Add Phaya Thai
```

**ตรวจผล** ขึ้น `working tree clean` และ `HEAD` ยังอยู่ที่ `Add Phaya Thai` ตลอดขั้นนี้

**ทบทวนทฤษฎี** [สไลด์หน้า 8](../Week04_Git_Slides.html#8)

## โจทย์ฝึก

ลองตอบเองก่อนเปิดเฉลย

**ข้อ 1** แก้ `clean.py` ผิด แล้ว `git add clean.py` ไปแล้ว ต้องการให้ไฟล์กลับเป็นฉบับของ commit ล่าสุด ต้องพิมพ์คำสั่งใดบ้าง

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

ถ้าใช้ `git restore clean.py` อย่างเดียวจะไม่เปลี่ยน เพราะฉบับใน Staging Area ก็ผิดเหมือนกัน ต้องนำออกจาก Staging Area ก่อน แล้วจึงคืนไฟล์

</details>

**ข้อ 2** สร้างไฟล์ใหม่ `draft.txt` ที่ไม่เคย `git add` แล้วใช้ `git restore .` ไฟล์นี้จะหายไปหรือไม่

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

ไม่หาย เพราะ Git ยังไม่ติดตามไฟล์นี้ `git restore` จึงไม่เปลี่ยนแปลงไฟล์

</details>

## สรุป

- แก้หรือลบผิด ยังไม่ `git add` → `git restore <file>` หรือ `git restore .`
- `git add` ผิดไฟล์ → `git restore --staged <file>` ตัวไฟล์ไม่เปลี่ยน
- ต้องการไฟล์จาก commit เก่า → `git restore --source=<commit>` ตามด้วยชื่อไฟล์หรือ `.`
- ทุกรูปแบบ**ไม่เปลี่ยน history** แต่งานที่ไม่เคย `git add` หรือ commit เมื่อถูกแทนที่แล้วกู้คืนไม่ได้

[LAB 2 · จัดระเบียบ commit ด้วย git reset →](../01_LAB2/README.md)

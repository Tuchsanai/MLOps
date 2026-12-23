
# LAB 3 · ส่งโปรเจกต์ Iris ขึ้น GitHub และตรวจผลของ `.gitignore`

[← LAB 2](../01_LAB2/README.md) · [Week 02](../README.md)

## วัตถุประสงค์

โปรเจกต์ที่เริ่มด้วย `git init` มีประวัติอยู่ในเครื่องเพียงที่เดียว หากเครื่องเสียหรือต้องทำงานร่วมกับผู้อื่น จำเป็นต้องส่งประวัตินั้นขึ้นที่เก็บกลางอย่าง GitHub ขณะเดียวกัน โฟลเดอร์งาน ML มักมีไฟล์ที่ไม่ควรส่งขึ้นไป เช่น ข้อมูลดิบ ไฟล์ log รายงานที่สร้างซ้ำได้ และไฟล์ `.env` ที่อาจมีรหัสลับ แล็บนี้ฝึกสร้างโปรเจกต์ Iris ใน `devtools` ให้มี 3 commit กำหนดกฎ `.gitignore` เพื่อกันไฟล์เหล่านั้น แล้วส่งประวัติทั้งหมดขึ้น Private repository บน GitHub

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. เริ่ม repository ในเครื่อง ตั้งชื่อผู้เขียน และบันทึกงานเป็น commit บนสาขา `main`
2. เขียนกฎใน `.gitignore` และตรวจผลด้วย `git status --short` และ `git status --ignored --short`
3. เชื่อม repository ในเครื่องกับ GitHub ด้วย `git remote add origin` และส่งงานด้วย `git push -u origin main`
4. เปรียบเทียบไฟล์และประวัติระหว่าง `devtools` กับ GitHub เพื่อยืนยันว่าไฟล์ที่ถูกข้ามไม่ถูกส่งขึ้นไป

## ภาพรวมของแล็บ

![ภาพรวม LAB 3 แบ่งเป็น 6 ส่วน: 1 เตรียม GitHub · 2 เริ่มโปรเจกต์ · 3 บันทึก 2 commit · 4 กันไฟล์ด้วย .gitignore · 5 ส่งขึ้น GitHub · 6 ตรวจว่า GitHub มี 3 ไฟล์ 3 commit](images/lab3-00-overview.png)

ภาพแบ่งงานเป็น 6 ส่วน ให้เดินตามถนนตามเลข 1–6 คู่มือนี้แบ่งงานในภาพเป็น 12 ขั้นให้ลงมือทำตาม เมื่อจบแล็บ GitHub ต้องมี 3 ไฟล์และ 3 commit ส่วนไฟล์อีก 4 รายการยังอยู่ใน `devtools` เท่านั้น

| ส่วนในภาพ | ทำอะไร | ทำในขั้น | สไลด์หน้า |
| --- | --- | --- | --- |
| 1 · เตรียม GitHub | สร้าง Private repository ว่างไว้รับงาน | 1 | [57](../Week02_Git_Slides.html#57) |
| 2 · เริ่มโปรเจกต์ | เข้า `devtools` สั่ง `git init` แล้วตั้งชื่อและอีเมลผู้เขียน | 2–4 | [55](../Week02_Git_Slides.html#55) |
| 3 · บันทึก 2 commit | บันทึก `README.md` แล้วบันทึก `iris.py` | 5–6 | [47–49](../Week02_Git_Slides.html#47) · [55](../Week02_Git_Slides.html#55) |
| 4 · กันไฟล์ด้วย .gitignore | สร้าง 4 รายการที่ไม่ควรส่ง เขียนกฎ แล้วบันทึกเป็น commit ที่ 3 | 7–9 | [54](../Week02_Git_Slides.html#54) · [56](../Week02_Git_Slides.html#56) |
| 5 · ส่งขึ้น GitHub | ผูกปลายทางชื่อ `origin` แล้ว push | 10–11 | [50–53](../Week02_Git_Slides.html#50) · [58](../Week02_Git_Slides.html#58) |
| 6 · ตรวจผล | เทียบไฟล์และประวัติในเครื่องกับบน GitHub | 12 | [59](../Week02_Git_Slides.html#59) |

**วิธีอ่านเทอร์มินัลในภาพ** คำสั่งอยู่หลังเครื่องหมาย `#` ของพรอมต์ ส่วนข้อความถัดมาคือผลลัพธ์ ให้คัดลอกเฉพาะคำสั่งในกรอบโค้ด

<a id="github"></a>

## 1. สร้าง Private repository ว่างบน GitHub

ขั้นนี้สร้างที่เก็บปลายทางบน GitHub ไว้รับประวัติทั้ง 3 commit จาก `devtools` ต่างจาก LAB 2 ตรงที่ครั้งนี้ต้องสร้าง repository **ว่าง** เพราะประวัติทั้งหมดจะมาจากเครื่องเรา ถ้า GitHub สร้าง commit แรกให้ (เช่น เปิด Add README) ประวัติสองฝั่งจะไม่ต่อกันและ push ไม่ได้ ในภาพตัวอย่าง ชื่อบัญชีถูกแทนด้วย `OWNER` ให้ใช้บัญชีและ URL ของคุณเองตลอดแล็บ

**ก. กำหนดชื่อ** เปิด [New repository](https://github.com/new) เลือกบัญชีของคุณใน **Owner** แล้วตั้ง **Repository name** เป็น `iris-remote-lab` หากชื่อซ้ำ ให้เปลี่ยนจนปรากฏ **is available**

![ตรวจเจ้าของและชื่อที่ใช้ได้](images/lab3-07-name-4199e6b3.gif)

*ภาพตัวอย่าง ในช่อง Owner ให้เลือกบัญชีของคุณเอง*

**ข. สร้าง repository ว่าง** ตั้งค่าดังนี้ แล้วกด **Create repository**

| ช่อง | ค่าที่เลือก | เหตุผล |
|---|---|---|
| Choose visibility | **Private** | เปิดได้เฉพาะผู้มีสิทธิ์ |
| Add README | **Off** | ให้ repository ว่าง ไม่มี commit ที่ชนกับประวัติในเครื่อง |
| Add .gitignore / Add license | **No .gitignore** / **No license** | `.gitignore` จะเขียนเองในขั้นที่ 8 |

![เลือก Private และสร้าง repo ว่าง](images/lab3-07-private-7ebceec5.gif)

*ภาพตัวอย่าง ในช่อง Owner ให้เลือกบัญชีของคุณเอง*

**ค. บันทึก URL** ใน **Quick setup** เลือก **HTTPS** แล้วคัดลอก URL ที่ลงท้ายด้วย `.git` **เก็บ URL นี้ไว้ใช้ในขั้นที่ 10**

![หน้า Quick setup ของ repository ว่างหลังสร้าง มีกรอบหมายเลข 1 ที่ป้าย Private และกรอบหมายเลข 2 ที่ปุ่ม HTTPS กับช่อง URL](images/lab3-quick-setup.gif)

| หมายเลขในภาพ | ตรวจอะไร |
|---|---|
| **1** | ป้าย **Private** ข้างชื่อ repository แปลว่าเปิดได้เฉพาะผู้มีสิทธิ์ |
| **2** | เลือก **HTTPS** แล้วกดปุ่มคัดลอกท้ายช่อง URL ที่ลงท้ายด้วย `.git` |

> ⚠️ **`OWNER` ในภาพและในคำสั่งของคู่มือนี้เป็น placeholder ที่ใช้ปกปิดชื่อบัญชี ไม่ใช่ URL จริง** ห้ามคัดลอก `https://github.com/OWNER/iris-remote-lab.git` ไปใช้ ให้คัดลอก URL จากหน้า Quick setup ของ repository **ของคุณเอง** ซึ่งจะมีรูปแบบ `https://github.com/<ชื่อบัญชีของคุณ>/iris-remote-lab.git`

ข้ามคำสั่งใต้ URL ในหน้า **Quick setup** แล้วตรวจว่า [PAT จาก LAB 2](../01_LAB2/README.md#pat) มีสิทธิ์**เขียน**ใน repository นี้ เพราะ `git push` เป็นการเขียนข้อมูลขึ้น GitHub หากใช้ Fine-grained PAT ให้เลือก repository ที่เพิ่งสร้างและกำหนดสิทธิ์ **Contents → Read and write** (สิทธิ์ Read-only จาก LAB 2 ไม่พอ)

<a id="start"></a>

## 2. ล็อกอินเข้า devtools ผ่าน SSH

![จาก PowerShell ผ่าน SSH ไปยังโฟลเดอร์งานใน devtools แล้วเริ่ม Git](images/overview1.png)

ขั้นต่อจากนี้ทำในคอนเทนเนอร์ `devtools` เปิด **Windows PowerShell** แล้วล็อกอินด้วยคำสั่งเดิมจาก Week 01

```powershell
ssh -p 2222 root@localhost
```

![เข้า devtools ด้วย SSH](images/lab3-01-25bebf4a.gif)

*คลิปตัวอย่าง ชื่อบัญชี พอร์ต และรหัส commit ในคลิปจะต่างจากเครื่องของคุณ*

เครื่องในภาพใช้พอร์ต `12222` ให้ใช้พอร์ต SSH ของเครื่องคุณ ค่าเริ่มต้นคือ `2222` เมื่อถามรหัสผ่าน ให้พิมพ์รหัส SSH จาก Week 01 ระหว่างพิมพ์จะไม่เห็นตัวอักษร

**ตัวอย่างหน้าจอเมื่อล็อกอิน**

```text
root@localhost's password:
root@devtools:~#
```

เมื่อเห็น `root@devtools` ให้ใช้หน้าต่างนี้ต่อจนจบแล็บ

## 3. สร้างโฟลเดอร์งานและเริ่มใช้ Git

ขั้นนี้สร้างโฟลเดอร์ของโปรเจกต์ใหม่ใน `/workspace` แล้วสั่ง `git init` ให้ Git เริ่มเก็บประวัติของโฟลเดอร์นี้ หากมีโฟลเดอร์ `iris-remote-lab` อยู่แล้ว ให้เปลี่ยนชื่อทั้งสองตำแหน่งในคำสั่ง เพื่อไม่ให้ปนกับงานเดิม

```bash
cd /workspace
mkdir iris-remote-lab && cd iris-remote-lab
pwd
```

**ผลรันจริง**

```text
/workspace/iris-remote-lab
```

หากพบ `File exists` แปลว่ามีโฟลเดอร์ชื่อนี้แล้ว ให้เปลี่ยนชื่อแล้วทำคำสั่งข้างต้นอีกครั้ง เมื่ออยู่ในโฟลเดอร์ที่ถูกต้อง ให้เริ่ม repository แล้วตรวจชื่อสาขาเริ่มต้น

```bash
git init
git branch --show-current
```

![สร้างโฟลเดอร์และเริ่ม Git](images/lab3-02-3e05483c.gif)

*คลิปตัวอย่าง ชื่อบัญชี พอร์ต และรหัส commit ในคลิปจะต่างจากเครื่องของคุณ*

**ผลรันจริง** (เครื่องที่ยังไม่ได้ตั้ง `init.defaultBranch`)

```text
hint: Using 'master' as the name for the initial branch. This default branch name
hint: will change to "main" in Git 3.0. ...
Initialized empty Git repository in /workspace/iris-remote-lab/.git/
master
```

| ผลที่เห็น | แปลว่า | ทำอะไรต่อ |
|---|---|---|
| ข้อความ `hint:` หลายบรรทัด แล้วได้ `master` | เครื่องนี้ยังไม่ได้ตั้งสาขาเริ่มต้น Git จึงใช้ `master` และแนะนำวิธีตั้งค่า | ไม่ใช่ error ขั้นที่ 5 จะเปลี่ยนชื่อเป็น `main` |
| ไม่มี `hint:` และได้ `main` | เคยตั้ง `git config --global init.defaultBranch main` ไว้แล้วใน LAB 1 | ทำต่อได้เลย คำสั่ง `git branch -M main` ในขั้นที่ 5 จะไม่เปลี่ยนอะไร |

## 4. ตั้งชื่อและอีเมลของผู้เขียน

ทุก commit ต้องมีชื่อและอีเมลผู้เขียน และเมื่อ push แล้ว ข้อมูลนี้จะปรากฏบน GitHub ด้วย ขั้นนี้ใช้ `git config` **โดยไม่มี `--global`** ค่าจึงมีผลกับ repository นี้เท่านั้น และใช้แทนค่า global ที่ตั้งไว้ใน LAB 1

> ⚠️ **`ML Student` และ `student@example.com` เป็นแค่ตัวอย่าง** ก่อนกด Enter ให้แก้ข้อความในเครื่องหมายคำพูดเป็น**ชื่อและอีเมลจริงของคุณ** ควรใช้อีเมลเดียวกับบัญชี GitHub เพื่อให้ GitHub แสดงว่า commit เป็นของบัญชีคุณ ถ้าใช้อีเมลตัวอย่าง commit บน GitHub จะไม่ผูกกับใคร

```bash
git config user.name "ML Student"
git config user.email "student@example.com"
git config --get user.name
git config --get user.email
```

**ผลรันจริง** สองคำสั่งแรกกลับมาที่พรอมต์โดยไม่มีข้อความ สองคำสั่งหลังอ่านค่ากลับ

```text
ML Student
student@example.com
```

เครื่องคุณต้องเห็นชื่อและอีเมลที่คุณเพิ่งกรอกแทนตัวอย่าง ถ้าสะกดผิด ให้รัน `git config user.name "..."` หรือ `git config user.email "..."` ใหม่ ค่าใหม่จะแทนค่าเดิม การตั้งชื่อและอีเมลไม่ใช่การยืนยันตัวตนกับ GitHub ซึ่งจะทำตอน push ในขั้นที่ 11

<a id="commits"></a>

## 5. บันทึก README.md เป็น commit แรก และเปลี่ยนชื่อสาขาเป็น main

![กำหนดผู้เขียน แล้วบันทึก README.md และ iris.py แยกกันบน branch main](images/overview2.png)

แล็บนี้บันทึกคำอธิบายโปรเจกต์และโค้ดแยกกันเป็นคนละ commit เพื่อให้ประวัติบอกได้ว่าแต่ละไฟล์เพิ่มเข้ามาเมื่อใด ภาพประวัติในแล็บเรียก commit ที่หนึ่ง สอง และสามว่า C1, C2 และ C3 ส่วนรหัสจริงของแต่ละ commit Git สร้างให้เอง

สร้าง `README.md` เลือกด้วย `git add` บันทึกเป็น commit แรก ตรวจประวัติ แล้วเปลี่ยนชื่อสาขาเป็น `main` ซึ่งเป็นชื่อสาขาหลักที่ GitHub ใช้

```bash
echo "# Iris remote lab" > README.md
git add README.md
git commit -m "Start Iris lab"
git log --oneline
git branch -M main
git branch --show-current
```

![บันทึก README แล้วตั้งชื่อ branch เป็น main](images/lab3-03-f1a72ce5.gif)

*คลิปตัวอย่าง ชื่อบัญชี พอร์ต และรหัส commit ในคลิปจะต่างจากเครื่องของคุณ*

**ผลรันจริง**

```text
[master (root-commit) 81663bb] Start Iris lab
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
81663bb (HEAD -> master) Start Iris lab
main
```

`git branch -M main` เปลี่ยนชื่อสาขาปัจจุบันเป็น `main` และกลับมาที่พรอมต์โดยไม่มีข้อความ ถ้าสาขาเดิมชื่อ `main` อยู่แล้ว บรรทัดแรกจะเป็น `[main (root-commit) ...]` แทน

**ตรวจผล** ประวัติแสดง `Start Iris lab` และชื่อสาขาคือ `main` รหัสย่อของ commit (Hash ID) ของคุณจะต่างจาก `81663bb` ในผลรันจริงและภาพประวัติด้านล่าง หากประวัติเปิดเต็มจอ ให้กด `q` เพื่อออก

![C1 · 81663bb Start Iris lab เป็น commit แรก และ main ชี้ที่ C1](images/lab3-history-c1-90b1ae9c.png)

## 6. บันทึกโปรแกรม iris.py เป็น commit ที่สอง

ขั้นนี้สร้าง `iris.py` ที่นับจำนวนค่าความยาวกลีบดอกที่น้อยกว่า 2 แล้วบันทึกเป็น commit ที่สอง โปรแกรมนี้จะใช้สร้างรายงานในขั้นที่ 7

```bash
echo 'print("Short petals:", sum(x < 2 for x in [1.4, 1.6, 4.5]))' > iris.py
git add iris.py
git commit -m "Count short petals"
git status
git log --oneline
```

![บันทึกเฉพาะ iris.py](images/lab3-04-1eb6372c.gif)

*คลิปตัวอย่าง ชื่อบัญชี พอร์ต และรหัส commit ในคลิปจะต่างจากเครื่องของคุณ*

**ผลรันจริง**

```text
[main b790f7b] Count short petals
 1 file changed, 1 insertion(+)
 create mode 100644 iris.py
On branch main
nothing to commit, working tree clean
b790f7b (HEAD -> main) Count short petals
81663bb Start Iris lab
```

**ตรวจผล** `git status` แสดง `working tree clean` ส่วน `git log --oneline` เรียงจากใหม่ไปเก่า จึงแสดง `Count short petals` (C2) ก่อน C1

**วิธีอ่านภาพ** อ่านจากซ้ายไปขวา `main` ชี้ที่ C2 ส่วน **Parent** ใต้ C2 คือรหัสของ C1 ซึ่งเป็น commit ก่อนหน้า

![C1 → C2 · main ชี้ที่ b790f7b Count short petals ซึ่งมี 81663bb เป็น Parent](images/lab3-history-c2-f30723bc.png)

<a id="ignore-practice"></a>

## 7. สร้างไฟล์ที่ไม่ควรส่งขึ้น GitHub

![C3 เก็บกฎใน .gitignore ส่วนข้อมูลและรายงานทั้งสี่รายการยังอยู่ในเครื่อง](images/overview3.png)

โฟลเดอร์งาน ML จริงมีไฟล์ที่ไม่ควรเก็บในประวัติปนอยู่กับโค้ด ขั้นนี้จำลองไฟล์ 4 แบบ (ใช้ข้อมูลจำลองเท่านั้น) แล้วดูว่า Git มองเห็นอย่างไรก่อนมีกฎ

| รายการ | จำลองอะไร | เหตุผลที่ไม่ควรส่งขึ้น GitHub |
|---|---|---|
| `report.txt` | รายงานที่โปรแกรมสร้าง | สร้างใหม่ได้ทุกครั้งจาก `iris.py` |
| `data/sample.csv` | ข้อมูลดิบ | ข้อมูลจริงมักใหญ่หรือเป็นข้อมูลส่วนบุคคล |
| `debug.log` | ไฟล์ log | เปลี่ยนทุกครั้งที่รันและไม่ใช่ส่วนของโค้ด |
| `.env` | ค่าตั้งค่าและรหัสลับ | อาจมี token หรือรหัสผ่านจริง |

**ยังไม่ต้องใช้ `git add`** ให้ตรวจสถานะด้วย `git status --short` เครื่องหมาย `??` ระบุรายการที่ Git ยังไม่ติดตาม (Untracked)

```bash
python3 iris.py > report.txt
cat report.txt
mkdir data
echo 1.4 > data/sample.csv
echo demo > debug.log
echo MODE=demo > .env
git status --short
```

![สี่รายการที่ Git ยังไม่ติดตาม](images/lab3-05-5af48d96.gif)

*คลิปตัวอย่าง ชื่อบัญชี พอร์ต และรหัส commit ในคลิปจะต่างจากเครื่องของคุณ*

**ผลรันจริง**

```text
Short petals: 2
?? .env
?? data/
?? debug.log
?? report.txt
```

**ตรวจผล** รายงานแสดง `Short petals: 2` และมี `??` หน้าทั้ง 4 รายการ ถ้าสั่ง `git add .` ตอนนี้ ทั้ง 4 รายการจะถูกบันทึกและส่งขึ้น GitHub ด้วย

<a id="write-rules"></a>

## 8. เขียนกฎใน .gitignore

`.gitignore` คือไฟล์รายการกฎที่บอก Git ว่าไม่ต้องติดตามไฟล์ใด คำสั่งแรกใช้ `>` สร้างไฟล์ใหม่ ส่วนคำสั่งถัดมาใช้ `>>` ต่อท้ายโดยคงบรรทัดเดิมไว้

| กฎ | ครอบคลุมอะไร |
|---|---|
| `.env` | ไฟล์ชื่อ `.env` |
| `data/` | ทั้งโฟลเดอร์ `data` และทุกไฟล์ข้างใน |
| `*.log` | ทุกไฟล์ที่ลงท้ายด้วย `.log` รวมถึง `debug.log` |
| `report.txt` | ไฟล์ชื่อ `report.txt` |

```bash
echo ".env" > .gitignore
echo "data/" >> .gitignore
echo "*.log" >> .gitignore
echo "report.txt" >> .gitignore
cat .gitignore
git status --short
```

![เหลือเพียงไฟล์กฎที่ยังไม่บันทึก](images/lab3-06-0a467735.gif)

*คลิปตัวอย่าง ชื่อบัญชี พอร์ต และรหัส commit ในคลิปจะต่างจากเครื่องของคุณ*

**ผลรันจริง**

```text
.env
data/
*.log
report.txt
?? .gitignore
```

**ตรวจผล** สถานะเหลือเพียง `?? .gitignore` ทั้ง 4 รายการหายไปจากรายการ Untracked เพราะ Git ข้ามตามกฎแล้ว ส่วนตัว `.gitignore` เองเป็นไฟล์ใหม่ที่ต้องบันทึกในขั้นถัดไป

## 9. บันทึก .gitignore เป็น commit ที่สาม

ขั้นนี้บันทึก `.gitignore` เป็น commit ที่สาม กฎจึงถูกส่งขึ้น GitHub และมีผลกับทุกคนที่โคลนโปรเจกต์นี้ จากนั้นใช้ `--ignored` แสดงรายการที่ Git ข้าม และเปิด `report.txt` เพื่อยืนยันว่าไฟล์ยังอยู่ในเครื่อง

```bash
git add .gitignore
git commit -m "Ignore local data and generated reports"
git status --ignored --short
cat report.txt
```

![Git แสดงเครื่องหมายสองตัวหน้าไฟล์ที่ถูกข้าม และยังเปิดรายงานได้](images/lab3-07-492e3dd4.gif)

*คลิปตัวอย่าง ชื่อบัญชี พอร์ต และรหัส commit ในคลิปจะต่างจากเครื่องของคุณ*

**ผลรันจริง**

```text
[main 4c4b8eb] Ignore local data and generated reports
 1 file changed, 4 insertions(+)
 create mode 100644 .gitignore
!! .env
!! data/
!! debug.log
!! report.txt
Short petals: 2
```

**ตรวจผล** ทั้ง 4 รายการมี `!!` นำหน้า ซึ่งแปลว่า Git ข้าม (Ignored) และ `report.txt` ยังแสดง `Short petals: 2` แปลว่าไฟล์ไม่ได้ถูกลบ

`.gitignore` มีผลกับไฟล์ที่ Git **ยังไม่ติดตาม**เท่านั้น ไฟล์ยังอยู่ในเครื่องตามเดิม หากไฟล์ใดเคยถูก `git add` และ commit ไปแล้ว การเพิ่มกฎภายหลังจะไม่ยกเลิกการติดตามไฟล์นั้น

![C1 → C2 → C3 · main ชี้ที่ 4c4b8eb Ignore local data and generated reports ซึ่งมี b790f7b เป็น Parent](images/lab3-history-c3-b9594643.png)

<a id="remote"></a>

## 10. เชื่อม repository ในเครื่องกับ GitHub

`git clone` ใน LAB 2 กำหนดปลายทางชื่อ `origin` ให้อัตโนมัติ แต่ repository ในแล็บนี้เริ่มจาก `git init` ในเครื่อง จึงยังไม่รู้ว่าจะส่งงานไปที่ใด ต้องกำหนด `origin` เอง

แทนที่ **URL ทั้งหมด** ในคำสั่งด้วย HTTPS URL ที่คัดลอกจากหมายเลข 2 ในขั้นที่ 1 แล้วตรวจปลายทางด้วย `git remote -v` (`OWNER` ในคำสั่งและภาพเป็น placeholder ที่ปกปิดชื่อบัญชี ไม่ใช่ URL จริง ให้ใช้ URL ของคุณเอง)

![ภาพนิ่งจากหน้า Quick setup จริง หมายเลข 1 ป้าย Private หมายเลข 2 ปุ่ม HTTPS และช่อง URL ที่ชื่อบัญชีถูกแทนด้วย OWNER](images/github-quick-setup.png)

```bash
git remote add origin https://github.com/OWNER/iris-remote-lab.git
git remote -v
```

![ตรวจปลายทาง fetch และ push](images/lab3-08-c48fe235.gif)

*คลิปตัวอย่าง ชื่อบัญชี พอร์ต และรหัส commit ในคลิปจะต่างจากเครื่องของคุณ*

**ผลรันจริง**

```text
origin	https://github.com/OWNER/iris-remote-lab.git (fetch)
origin	https://github.com/OWNER/iris-remote-lab.git (push)
```

| บรรทัด | ความหมาย |
|---|---|
| `(fetch)` | ที่อยู่ที่ใช้รับงานจาก GitHub |
| `(push)` | ที่อยู่ที่ใช้ส่งงานขึ้น GitHub |

**ตรวจผล** ทั้งสองบรรทัดต้องเป็น URL ของ repository ที่คุณสร้าง โดยมีชื่อบัญชีของคุณแทน `OWNER` หาก URL ผิด ให้แก้ด้วย `git remote set-url origin <URL ที่ถูกต้อง>` ก่อน push

<a id="push"></a>

## 11. ส่งงานขึ้น GitHub ด้วย git push

`git push` ส่ง commit ในเครื่องขึ้นไปยัง `origin` ครั้งนี้ส่งทั้ง 3 commit ตัวเลือก `-u` ตั้งให้สาขา `main` ในเครื่องติดตาม `origin/main` ครั้งต่อไปจึงพิมพ์เพียง `git push` ได้ และ `git status` จะบอกได้ว่าเครื่องกับ GitHub ตรงกันหรือไม่

```bash
git push -u origin main
```

| Git ถาม | พิมพ์อะไร |
|---|---|
| `Username for 'https://github.com':` | ชื่อบัญชี GitHub ของคุณ |
| `Password for 'https://...@github.com':` | วาง **PAT** ที่มีสิทธิ์เขียน (ไม่ใช่รหัสผ่านบัญชี) ระหว่างวางจะไม่เห็นตัวอักษร |

หากระบบจำบัญชีไว้แล้ว Git อาจไม่ถามซ้ำ **ห้ามใส่ PAT ในคำสั่ง URL หรือภาพส่งงาน**

![ส่ง main ขึ้น GitHub และตรวจข้อความ new branch](images/lab3-09-5c6c1f58.gif)

*คลิปตัวอย่าง ชื่อบัญชี พอร์ต และรหัส commit ในคลิปจะต่างจากเครื่องของคุณ*

**ผลรันจริง** (ชื่อบัญชีถูกแทนด้วย `OWNER`)

```text
To https://github.com/OWNER/iris-remote-lab.git
 * [new branch]      main -> main
```

**ตรวจไฟล์และประวัติบน GitHub**

`ML Student` ในภาพคือชื่อผู้เขียนตัวอย่างจากขั้นที่ 4 ของคุณจะเป็นชื่อที่ตั้งไว้เอง

![ภาพเคลื่อนไหวจากหน้าจอจริงหลัง push: หน้า Code มี 3 ไฟล์ (หมายเลข 1) กดปุ่มประวัติ (หมายเลข 2) แล้วไปหน้า Commits ที่มี 3 commit (หมายเลข 3) และรหัส commit (หมายเลข 4)](images/lab3-code-to-commits.gif)

*จากหน้า Code กดปุ่มรูปนาฬิกาเพื่อเปิดหน้า Commits*

| หมายเลขในภาพเคลื่อนไหว | หน้า | ตรวจอะไร |
|---|---|---|
| **1** | Code | มีเพียง 3 ไฟล์ คือ `.gitignore`, `README.md`, `iris.py` |
| **2** | Code | กดปุ่มรูปนาฬิกา (ขึ้นป้าย `3 Commits`) เพื่อเปิดประวัติ |
| **3** | Commits | มี 3 commit เรียงจากใหม่ไปเก่า **C3 → C2 → C1** |
| **4** | Commits | รหัสของแต่ละ commit (ในภาพคือ `4c4b8eb`, `b790f7b`, `81663bb`) |

ภาพนิ่งสองภาพต่อไปนี้ใช้ตรวจทีละหน้าแบบละเอียด

**1. ตรวจไฟล์** รีเฟรชหน้า **Quick setup** แล้วเลือกสาขา `main` ในแท็บ **Code**

![หน้า Code หลัง push จริง หมายเลข 1 รายการไฟล์ 3 ไฟล์ หมายเลข 2 รหัส commit ล่าสุด 4c4b8eb และปุ่มประวัติ](images/lab3-github-code-dfdc9432.png)

| หมายเลขในภาพ | ตรวจอะไร |
|---|---|
| **1** | มีเพียง 3 ไฟล์ คือ `.gitignore`, `README.md` และ `iris.py` ไม่มี `.env`, `data/`, `debug.log` และ `report.txt` |
| **2** | รหัส commit ล่าสุด (ในภาพคือ `4c4b8eb`) และปุ่มรูปนาฬิกาสำหรับเปิดประวัติ commit |

**2. ตรวจประวัติ** กดปุ่มรูปนาฬิกาที่หมายเลข 2 เพื่อเปิดหน้า **Commits**

![หน้า Commits จริง หมายเลข 1 ข้อความ commit เรียงจากใหม่ไปเก่า หมายเลข 2 รหัส 4c4b8eb b790f7b 81663bb](images/lab3-github-commits-93481958.png)

| หมายเลขในภาพ | ตรวจอะไร |
|---|---|
| **1** | มี 3 commit เรียงจากใหม่ไปเก่า **C3 → C2 → C1** |
| **2** | รหัสของแต่ละ commit (ในภาพคือ `4c4b8eb`, `b790f7b`, `81663bb`) จดรหัสบรรทัดบนสุดไว้เทียบกับผลใน `devtools` ในขั้นที่ 12 |

ให้ตรวจผลด้วยรหัสของ repository คุณเอง

<a id="verify"></a>

## 12. ตรวจว่าเครื่องกับ GitHub ตรงกัน

ขั้นสุดท้ายยืนยันสามเรื่อง: เครื่องกับ GitHub มีประวัติตรงกัน ไม่มีงานค้างที่ยังไม่บันทึก และไฟล์ที่ถูกข้ามยังอยู่ในเครื่องแต่ไม่ได้ถูกส่งขึ้นไป กลับไปที่เทอร์มินัลใน `devtools` แล้วรัน

```bash
git status
git log --oneline
git status --ignored --short
```

![ตรวจสถานะ ประวัติ 3 commit และ 4 รายการที่ Git ข้ามใน devtools](images/lab3-10-792402a6.gif)

*คลิปตัวอย่าง ชื่อบัญชี พอร์ต และรหัส commit ในคลิปจะต่างจากเครื่องของคุณ*

**ผลรันจริง**

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
4c4b8eb (HEAD -> main, origin/main) Ignore local data and generated reports
b790f7b Count short petals
81663bb Start Iris lab
!! .env
!! data/
!! debug.log
!! report.txt
```

---

[← LAB 2](../01_LAB2/README.md) · [Week 02](../README.md) · [LAB 4 →](../03_LAB4/README.md)

# LAB 3 · ส่งโปรเจกต์ Iris ขึ้น GitHub และตรวจผลของ `.gitignore`

<a id="github"></a>

## Pre-setup · สร้าง Private Repository บน GitHub และบันทึก HTTPS URL · [หน้า 57](../Week02_Git_Slides.html#57)

สร้าง repository ว่างบน GitHub เพื่อรับประวัติทั้ง 3 commit จาก devtools ภาพตัวอย่างใช้ชื่อสมมติ `ml-student` ให้ใช้บัญชีและ URL ของคุณเองตลอดแล็บ

**ก. กำหนดชื่อ** เปิด [New repository](https://github.com/new) เลือกบัญชีของคุณใน **Owner** แล้วตั้ง **Repository name** เป็น `iris-remote-lab` หากชื่อซ้ำ ให้เปลี่ยนจนปรากฏ **is available**

![ตรวจเจ้าของและชื่อที่ใช้ได้](images/lab3-07-name-4199e6b3.gif)

**ข. สร้าง repository ว่าง** เลือก **Private** ใน **Choose visibility** ตั้ง **Add README** เป็น **Off** เลือก **No .gitignore** และ **No license** แล้วกด **Create repository**

![เลือก Private และสร้าง repo ว่าง](images/lab3-07-private-7ebceec5.gif)

**ค. บันทึก URL** ใน **Quick setup** เลือก **HTTPS** แล้วคัดลอก URL ที่ลงท้ายด้วย `.git` **เก็บ URL นี้ไว้ตั้งค่า `origin` ในข้อ 3.4**

![คัดลอก HTTPS URL จาก Quick setup](images/lab3-07-https-4d66bc74.gif)

ข้ามคำสั่งใต้ URL ในหน้า **Quick setup** แล้วตรวจว่า [PAT จาก LAB 2](../01_LAB2/README.md#pat) มีสิทธิ์เขียนใน repository นี้ หากใช้ Fine-grained PAT ให้เลือก repository ที่เพิ่งสร้างและกำหนดสิทธิ์ **Contents → Read and write**

<a id="start"></a>

## 3.1 · เตรียมโฟลเดอร์งานและเริ่มใช้ Git ใน devtools · [หน้า 55](../Week02_Git_Slides.html#55)

![จาก PowerShell ผ่าน SSH ไปยังโฟลเดอร์งานใน devtools แล้วเริ่ม Git](images/overview1.png)

เปิด devtools ตามขั้นตอนใน Week 01 แล้วเชื่อมต่อผ่าน SSH จาก **Windows PowerShell**

ใช้พอร์ต SSH ของเครื่องคุณ ค่าเริ่มต้นคือ `2222` ส่วนเครื่องในภาพใช้ `12222` เมื่อระบบถามรหัสผ่าน ให้ใช้รหัสจาก Week 01 ระหว่างพิมพ์จะไม่เห็นตัวอักษรบนจอ

```powershell
ssh -p 2222 root@localhost
```

![เข้า devtools ด้วย SSH](images/lab3-01-25bebf4a.gif)

เมื่อเห็น `root@devtools` ให้ใช้หน้าต่างนี้ต่อจนจบแล็บ

**วิธีอ่านเทอร์มินัล** ในภาพ คำสั่งอยู่หลังเครื่องหมาย `#` ของพรอมต์ ส่วนข้อความที่ระบบแสดงถัดมาคือผลลัพธ์ ให้คัดลอกเฉพาะคำสั่งในกรอบโค้ด

สร้างโฟลเดอร์งานแล้วใช้ `pwd` ตรวจตำแหน่ง หากมีโฟลเดอร์ `iris-remote-lab` อยู่แล้ว ให้เปลี่ยนชื่อทั้งสองตำแหน่งในคำสั่ง

```bash
cd /workspace
mkdir iris-remote-lab && cd iris-remote-lab
pwd
```

**ตรวจตำแหน่ง** ผลของ `pwd` ต้องเป็น `/workspace/iris-remote-lab` หรือพาธของโฟลเดอร์ใหม่ที่เลือก หากพบ `File exists` ให้เปลี่ยนชื่อแล้วทำขั้นตอนข้างต้นอีกครั้ง

เมื่ออยู่ในโฟลเดอร์ที่ถูกต้อง ให้ใช้ `git init` สร้าง Git repository แล้วตรวจชื่อ branch เริ่มต้น

```bash
git init
git branch --show-current
```

![สร้างโฟลเดอร์และเริ่ม Git](images/lab3-02-3e05483c.gif)

**ตรวจผล** Git แสดง `Initialized empty Git repository` ตามด้วยพาธที่ลงท้ายด้วย `/.git/` หาก branch เริ่มต้นชื่อ `master` ให้เปลี่ยนเป็น `main` ในขั้น C1

<a id="commits"></a>

## 3.2 · บันทึก `README.md` และ `iris.py` แยกเป็น 2 commit · [หน้า 55](../Week02_Git_Slides.html#55)

![กำหนดผู้เขียน แล้วบันทึก README.md และ iris.py แยกกันบน branch main](images/overview2.png)

บันทึกคำอธิบายโปรเจกต์และโค้ดแยกกันเพื่อดูว่าแต่ละไฟล์เพิ่มเมื่อใด C1, C2 และ C3 แทนลำดับ commit ในแล็บ ส่วน Git สร้างรหัสให้แต่ละ commit

### C1 · บันทึก `README.md` และตั้งชื่อ branch เป็น `main`

ตั้งชื่อและอีเมลผู้เขียนสำหรับ repository นี้ แล้วตรวจค่าด้วย `--get` ข้อมูลทั้งสองจะปรากฏในประวัติ commit ส่วนการยืนยันตัวตนกับ GitHub อยู่ในข้อ 3.5

```bash
git config user.name "ML Student"
git config user.email "student@example.com"
git config --get user.name
git config --get user.email
```

เมื่อเห็น `ML Student` และ `student@example.com` ให้สร้าง `README.md` เลือกไฟล์ด้วย `git add` แล้วบันทึกเป็น commit แรก

ตรวจประวัติแล้วเปลี่ยนชื่อ branch เป็น `main` หากชื่อเดิมคือ `main` ให้ข้าม `git branch -M main`

```bash
echo "# Iris remote lab" > README.md
git add README.md
git commit -m "Start Iris lab"
git log --oneline
git branch -M main
git branch --show-current
```

![บันทึก README แล้วตั้งชื่อ branch เป็น main](images/lab3-03-f1a72ce5.gif)

**ตรวจผล** ประวัติแสดง `Start Iris lab` และชื่อ branch คือ `main` รหัสย่อของ commit (Hash ID) เช่น `0d0a056` อาจต่างจากภาพ หากประวัติเปิดเต็มจอ ให้กด `q` เพื่อออก

![C1 · 0d0a056 Start Iris lab เป็น commit แรกบน main](images/lab3-history-c1-66d017f5.png)

### C2 · บันทึกโปรแกรม `iris.py` เป็น commit ที่สอง

สร้าง `iris.py` เพื่อนับค่าความยาวกลีบดอกที่น้อยกว่า 2 แล้วบันทึกเป็น commit ที่สอง ในข้อ 3.3 จะใช้โปรแกรมนี้สร้างรายงาน

```bash
echo 'print("Short petals:", sum(x < 2 for x in [1.4, 1.6, 4.5]))' > iris.py
git add iris.py
git commit -m "Count short petals"
git status
git log --oneline
```

![บันทึกเฉพาะ iris.py](images/lab3-04-1eb6372c.gif)

**ตรวจผล** `git status` แสดง `working tree clean` ส่วน `git log --oneline` เรียงจากใหม่ไปเก่า จึงแสดง `Count short petals` (C2) ก่อน C1

**วิธีอ่านภาพ** อ่านจากซ้ายไปขวา `main` ชี้ที่ C2 ส่วน **Parent** ใต้ C2 คือรหัสของ C1 ซึ่งเป็น commit ก่อนหน้า

![C1 → C2 · main ชี้ที่ c901187 Count short petals ซึ่งมี 0d0a056 เป็น Parent](images/lab3-history-c2-e6012dda.png)

<a id="ignore-practice"></a>

## 3.3 · ตรวจผลของกฎใน `.gitignore` · [หน้า 56](../Week02_Git_Slides.html#56)

![C3 เก็บกฎใน .gitignore ส่วนข้อมูลและรายงานทั้งสี่รายการยังอยู่ในเครื่อง](images/overview3.png)

เปรียบเทียบสถานะก่อนและหลังเขียนกฎ แล้วตรวจว่าไฟล์ที่ Git ข้ามยังอยู่ใน devtools

### ก่อนกำหนดกฎ · ตรวจรายการที่ Git ยังไม่ติดตาม

รัน `iris.py` แล้วใช้ `>` บันทึกผลลงใน `report.txt` จากนั้นสร้าง `data/sample.csv`, `debug.log` และ `.env` โดยใช้ข้อมูลจำลองเท่านั้น

**ยังไม่ต้องใช้ `git add`** ให้ตรวจสถานะด้วย `git status --short` เครื่องหมาย `??` ระบุรายการที่ Git ยังไม่ติดตาม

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

**ตรวจผล** รายงานแสดง `Short petals: 2` และมี `??` หน้า `.env`, `data/`, `debug.log` และ `report.txt`

<a id="write-rules"></a>

### หลังกำหนดกฎ · เปรียบเทียบสถานะทั้ง 4 รายการ

ใช้ `>` สร้าง `.gitignore` แล้วใช้ `>>` เพิ่มกฎโดยคงบรรทัดเดิมไว้ กฎ `*.log` ครอบคลุมทุกไฟล์ที่ลงท้ายด้วย `.log` รวมถึง `debug.log`

```bash
echo ".env" > .gitignore
echo "data/" >> .gitignore
echo "*.log" >> .gitignore
echo "report.txt" >> .gitignore
cat .gitignore
git status --short
```

![เหลือเพียงไฟล์กฎที่ยังไม่บันทึก](images/lab3-06-0a467735.gif)

**ตรวจผล** ควรเหลือเพียง `?? .gitignore`

### C3 · บันทึก `.gitignore` และตรวจรายการที่ Git ข้าม

บันทึกเฉพาะ `.gitignore` เป็น commit ที่สาม ใช้ `--ignored` แสดงรายการที่ Git ข้าม แล้วเปิด `report.txt` เพื่อตรวจว่าเนื้อหายังอยู่

```bash
git add .gitignore
git commit -m "Ignore local data and generated reports"
git status --ignored --short
cat report.txt
```

![Git แสดงเครื่องหมายสองตัวหน้าไฟล์ที่ถูกข้าม และยังเปิดรายงานได้](images/lab3-07-492e3dd4.gif)

**ตรวจผล** ทั้ง 4 รายการมี `!!` นำหน้า และ `report.txt` ยังแสดง `Short petals: 2`

`.gitignore` กำหนดให้ Git ข้ามไฟล์ที่ยังไม่ติดตาม โดยไฟล์ยังอยู่ในเครื่อง หาก Git ติดตามไฟล์อยู่แล้ว การเพิ่มกฎจะไม่ยกเลิกการติดตาม

![C1 → C2 → C3 · main ชี้ที่ e4a647a Ignore local data and generated reports ซึ่งมี c901187 เป็น Parent](images/lab3-history-c3-5919380d.png)

<a id="remote"></a>

## 3.4 · กำหนด `origin` ให้ชี้ไปยัง repository บน GitHub · [หน้า 58](../Week02_Git_Slides.html#58)

`git clone` ใน LAB 2 กำหนด `origin` ให้อัตโนมัติ ส่วน `git init` ในแล็บนี้สร้าง repository ในเครื่อง จึงต้องกำหนดปลายทางเอง

แทนที่ **URL ทั้งหมด** ด้วย HTTPS URL จาก **Pre-setup** แล้วตรวจปลายทางด้วย `git remote -v`

```bash
git remote add origin https://github.com/ml-student/iris-remote-lab.git
git remote -v
```

![ตรวจปลายทาง fetch และ push](images/lab3-08-c48fe235.gif)

**ตรวจผล** ทั้ง `(fetch)` และ `(push)` ต้องแสดง URL ของ repository ที่คุณสร้าง หาก URL ผิด ให้แก้ไขก่อน push

<a id="push"></a>

## 3.5 · Push branch `main` ขึ้น GitHub ครั้งแรก · [หน้า 58](../Week02_Git_Slides.html#58)

ส่งทั้ง 3 commit ไปยัง `origin` ตัวเลือก `-u` ตั้งให้ branch `main` ในเครื่องติดตาม `origin/main` เพื่อเปรียบเทียบสถานะด้วย `git status`

```bash
git push -u origin main
```

หาก Git ขอ **Username** ให้กรอกชื่อบัญชี GitHub เมื่อระบบขอ **Password** ให้วาง PAT แล้วกด Enter โดยจะไม่มีตัวอักษรปรากฏบนจอ หากระบบจำบัญชีไว้แล้ว อาจข้ามขั้นตอนนี้

**ห้ามใส่ PAT ในคำสั่ง URL หรือภาพส่งงาน**

![ส่ง main ขึ้น GitHub และตรวจข้อความ new branch](images/lab3-09-5c6c1f58.gif)

**ตรวจผลในเทอร์มินัล** ข้อความ `[new branch] main -> main` ยืนยันว่า Git สร้าง branch `main` บน GitHub แล้ว

### ตรวจไฟล์และประวัติบน GitHub

**1. ตรวจไฟล์** รีเฟรชหน้า **Quick setup** แล้วเลือก branch `main` ในแท็บ **Code** ควรพบเพียง `.gitignore`, `README.md` และ `iris.py`

![หน้า Code หลัง push จริง มี 3 ไฟล์และปุ่ม 3 Commits](images/github-code-3b8e10e0.png)

**2. ตรวจประวัติ** กด **3 Commits** เหนือตารางไฟล์ ตรวจลำดับ **C3 → C2 → C1** แล้วจดรหัสของ `Ignore local data and generated reports` ไว้เทียบกับผลใน devtools

![ประวัติ 3 commit บน GitHub จากรอบสาธิต รหัสล่าสุด e4a647a](images/github-commits-40e4e182.png)

`e4a647a` เป็นรหัสจาก repository สาธิต ให้ตรวจผลด้วยรหัสของคุณเอง

<a id="verify"></a>

## ตรวจผลหลัง push · เปรียบเทียบ devtools กับ GitHub · [หน้า 59](../Week02_Git_Slides.html#59)

กลับไปที่เทอร์มินัลใน devtools แล้วตรวจสถานะของ branch ประวัติ commit และรายการที่ Git ข้ามตามลำดับ

```bash
git status
git log --oneline
git status --ignored --short
```

![ตรวจสถานะ ประวัติ 3 commit และ 4 รายการที่ Git ข้ามใน devtools](images/lab3-10-792402a6.gif)

| ตรวจอะไร | ผลที่ควรเห็น |
|---|---|
| `git status` | `up to date with 'origin/main'` และ `working tree clean` |
| `git log --oneline` | มี 3 commit จดรหัสบรรทัดแรกไว้ |
| `git status --ignored --short` | `!! .env`, `!! data/`, `!! debug.log`, `!! report.txt` ยังอยู่ในเครื่อง |

**เปรียบเทียบผล** จาก 7 รายการใน devtools (ไม่นับ `.git`) มี 3 ไฟล์บน GitHub ส่วน 4 รายการที่มี `!!` อยู่ใน devtools เท่านั้น

![สรุปผลจาก devtools และ GitHub เทียบรายการที่ส่งกับรายการที่ Git ข้าม](images/devtools-vs-github-afd7222f.png)

**เกณฑ์ผ่าน** รหัส commit ล่าสุดตรงกันทั้งสองฝั่ง มีครบ 3 commit และหน้า **Code** แสดงเฉพาะ 3 ไฟล์ตามภาพ

### แนวทางตรวจสอบเมื่อผลไม่ตรงกับตัวอย่าง

- `403` ตรวจ URL ของ `origin` และสิทธิ์เขียนของ PAT สำหรับ repo นี้
- `rejected (fetch first)` ตรวจว่าปลายทางว่าง หากมีประวัติอยู่แล้วให้ใช้ repo ว่างใหม่เพื่อรักษางานเดิม
- ถ้าไฟล์ที่ต้องการข้ามปรากฏบน GitHub ให้ตรวจว่าเคยเพิ่มไฟล์ก่อนเขียนกฎหรือไม่ การเพิ่มกฎภายหลังไม่ลบไฟล์ออกจากประวัติเดิม

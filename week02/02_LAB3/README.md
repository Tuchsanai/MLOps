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

![ภาพรวม LAB 3 ทั้ง 12 ขั้น เรียงตามเส้นทาง: เตรียม GitHub (ขั้น 1) เริ่มโปรเจกต์ใน devtools (ขั้น 2–4) บันทึกงาน 2 commit (ขั้น 5–6) กันไฟล์ด้วย .gitignore (ขั้น 7–9) และส่งขึ้น GitHub (ขั้น 10–12) แต่ละขั้นมีเลขหน้าสไลด์ Week 02 ที่อธิบายเนื้อหานั้น](images/lab3-00-overview.png)

แล็บนี้มี 12 ขั้นตามเส้นทางในภาพ ป้ายใต้แต่ละขั้นบอกช่วงหน้าของสไลด์ Week 02 ที่อธิบายเนื้อหาของขั้นนั้น เมื่อจบแล็บ GitHub ต้องมี 3 ไฟล์และ 3 commit ส่วนไฟล์อีก 4 รายการยังอยู่ใน `devtools` เท่านั้น

**วิธีอ่านเทอร์มินัลในภาพ** คำสั่งอยู่หลังเครื่องหมาย `#` ของพรอมต์ ส่วนข้อความถัดมาคือผลลัพธ์ ให้คัดลอกเฉพาะคำสั่งในกรอบโค้ด

<a id="github"></a>

## 1. สร้าง Private repository ว่างบน GitHub

ขั้นนี้สร้างที่เก็บปลายทางบน GitHub ไว้รับประวัติทั้ง 3 commit จาก `devtools` ต่างจาก LAB 2 ตรงที่ครั้งนี้ต้องสร้าง repository **ว่าง** เพราะประวัติทั้งหมดจะมาจากเครื่องเรา ถ้า GitHub สร้าง commit แรกให้ (เช่น เปิด Add README) ประวัติสองฝั่งจะไม่ต่อกันและ push ไม่ได้ ภาพตัวอย่างใช้ชื่อบัญชีสมมติ `ml-student` ให้ใช้บัญชีและ URL ของคุณเองตลอดแล็บ

**ก. กำหนดชื่อ** เปิด [New repository](https://github.com/new) เลือกบัญชีของคุณใน **Owner** แล้วตั้ง **Repository name** เป็น `iris-remote-lab` หากชื่อซ้ำ ให้เปลี่ยนจนปรากฏ **is available**

![ตรวจเจ้าของและชื่อที่ใช้ได้](images/lab3-07-name-4199e6b3.gif)

**ข. สร้าง repository ว่าง** ตั้งค่าดังนี้ แล้วกด **Create repository**

| ช่อง | ค่าที่เลือก | เหตุผล |
|---|---|---|
| Choose visibility | **Private** | เปิดได้เฉพาะผู้มีสิทธิ์ |
| Add README | **Off** | ให้ repository ว่าง ไม่มี commit ที่ชนกับประวัติในเครื่อง |
| Add .gitignore / Add license | **No .gitignore** / **No license** | `.gitignore` จะเขียนเองในขั้นที่ 8 |

![เลือก Private และสร้าง repo ว่าง](images/lab3-07-private-7ebceec5.gif)

**ค. บันทึก URL** ใน **Quick setup** เลือก **HTTPS** แล้วคัดลอก URL ที่ลงท้ายด้วย `.git` **เก็บ URL นี้ไว้ใช้ในขั้นที่ 10**

![คัดลอก HTTPS URL จาก Quick setup](images/lab3-07-https-4d66bc74.gif)

ข้ามคำสั่งใต้ URL ในหน้า **Quick setup** แล้วตรวจว่า [PAT จาก LAB 2](../01_LAB2/README.md#pat) มีสิทธิ์**เขียน**ใน repository นี้ เพราะ `git push` เป็นการเขียนข้อมูลขึ้น GitHub หากใช้ Fine-grained PAT ให้เลือก repository ที่เพิ่งสร้างและกำหนดสิทธิ์ **Contents → Read and write** (สิทธิ์ Read-only จาก LAB 2 ไม่พอ)

<a id="start"></a>

## 2. ล็อกอินเข้า devtools ผ่าน SSH

![จาก PowerShell ผ่าน SSH ไปยังโฟลเดอร์งานใน devtools แล้วเริ่ม Git](images/overview1.png)

ขั้นต่อจากนี้ทำในคอนเทนเนอร์ `devtools` เปิด **Windows PowerShell** แล้วล็อกอินด้วยคำสั่งเดิมจาก Week 01

```powershell
ssh -p 2222 root@localhost
```

![เข้า devtools ด้วย SSH](images/lab3-01-25bebf4a.gif)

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

## 4. ตั้งชื่อและอีเมลผู้เขียนของ repository นี้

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

## 5. Commit 1 (C1) · บันทึก README.md และตั้งชื่อสาขาเป็น main

![กำหนดผู้เขียน แล้วบันทึก README.md และ iris.py แยกกันบน branch main](images/overview2.png)

แล็บนี้บันทึกคำอธิบายโปรเจกต์และโค้ดแยกกันเป็นคนละ commit เพื่อให้ประวัติบอกได้ว่าแต่ละไฟล์เพิ่มเข้ามาเมื่อใด C1, C2 และ C3 เป็นชื่อเรียกลำดับ commit ในแล็บ ส่วนรหัสจริงของแต่ละ commit Git สร้างให้เอง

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

**ผลรันจริง**

```text
[master (root-commit) 0d0a056] Start Iris lab
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
0d0a056 (HEAD -> master) Start Iris lab
main
```

`git branch -M main` เปลี่ยนชื่อสาขาปัจจุบันเป็น `main` และกลับมาที่พรอมต์โดยไม่มีข้อความ ถ้าสาขาเดิมชื่อ `main` อยู่แล้ว บรรทัดแรกจะเป็น `[main (root-commit) ...]` แทน

**ตรวจผล** ประวัติแสดง `Start Iris lab` และชื่อสาขาคือ `main` รหัสย่อของ commit (Hash ID) ของคุณจะต่างจาก `0d0a056` ในภาพ หากประวัติเปิดเต็มจอ ให้กด `q` เพื่อออก

![C1 · 0d0a056 Start Iris lab เป็น commit แรกบน main](images/lab3-history-c1-66d017f5.png)

## 6. Commit 2 (C2) · บันทึกโปรแกรม iris.py

ขั้นนี้สร้าง `iris.py` ที่นับจำนวนค่าความยาวกลีบดอกที่น้อยกว่า 2 แล้วบันทึกเป็น commit ที่สอง โปรแกรมนี้จะใช้สร้างรายงานในขั้นที่ 7

```bash
echo 'print("Short petals:", sum(x < 2 for x in [1.4, 1.6, 4.5]))' > iris.py
git add iris.py
git commit -m "Count short petals"
git status
git log --oneline
```

![บันทึกเฉพาะ iris.py](images/lab3-04-1eb6372c.gif)

**ผลรันจริง**

```text
[main c901187] Count short petals
 1 file changed, 1 insertion(+)
 create mode 100644 iris.py
On branch main
nothing to commit, working tree clean
c901187 (HEAD -> main) Count short petals
0d0a056 Start Iris lab
```

**ตรวจผล** `git status` แสดง `working tree clean` ส่วน `git log --oneline` เรียงจากใหม่ไปเก่า จึงแสดง `Count short petals` (C2) ก่อน C1

**วิธีอ่านภาพ** อ่านจากซ้ายไปขวา `main` ชี้ที่ C2 ส่วน **Parent** ใต้ C2 คือรหัสของ C1 ซึ่งเป็น commit ก่อนหน้า

![C1 → C2 · main ชี้ที่ c901187 Count short petals ซึ่งมี 0d0a056 เป็น Parent](images/lab3-history-c2-e6012dda.png)

<a id="ignore-practice"></a>

## 7. สร้างไฟล์ที่ไม่ควรส่งขึ้น GitHub แล้วตรวจสถานะ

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

## 8. เขียนกฎใน .gitignore แล้วเปรียบเทียบสถานะ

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

**ผลรันจริง**

```text
.env
data/
*.log
report.txt
?? .gitignore
```

**ตรวจผล** สถานะเหลือเพียง `?? .gitignore` ทั้ง 4 รายการหายไปจากรายการ Untracked เพราะ Git ข้ามตามกฎแล้ว ส่วนตัว `.gitignore` เองเป็นไฟล์ใหม่ที่ต้องบันทึกในขั้นถัดไป

## 9. Commit 3 (C3) · บันทึก .gitignore และตรวจรายการที่ Git ข้าม

ขั้นนี้บันทึก `.gitignore` เป็น commit ที่สาม กฎจึงถูกส่งขึ้น GitHub และมีผลกับทุกคนที่โคลนโปรเจกต์นี้ จากนั้นใช้ `--ignored` แสดงรายการที่ Git ข้าม และเปิด `report.txt` เพื่อยืนยันว่าไฟล์ยังอยู่ในเครื่อง

```bash
git add .gitignore
git commit -m "Ignore local data and generated reports"
git status --ignored --short
cat report.txt
```

![Git แสดงเครื่องหมายสองตัวหน้าไฟล์ที่ถูกข้าม และยังเปิดรายงานได้](images/lab3-07-492e3dd4.gif)

**ผลรันจริง**

```text
[main e4a647a] Ignore local data and generated reports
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

![C1 → C2 → C3 · main ชี้ที่ e4a647a Ignore local data and generated reports ซึ่งมี c901187 เป็น Parent](images/lab3-history-c3-5919380d.png)

<a id="remote"></a>

## 10. กำหนด origin ให้ชี้ไปยัง repository บน GitHub

`git clone` ใน LAB 2 กำหนดปลายทางชื่อ `origin` ให้อัตโนมัติ แต่ repository ในแล็บนี้เริ่มจาก `git init` ในเครื่อง จึงยังไม่รู้ว่าจะส่งงานไปที่ใด ต้องกำหนด `origin` เอง

แทนที่ **URL ทั้งหมด** ในคำสั่งด้วย HTTPS URL จากขั้นที่ 1 แล้วตรวจปลายทางด้วย `git remote -v`

```bash
git remote add origin https://github.com/ml-student/iris-remote-lab.git
git remote -v
```

![ตรวจปลายทาง fetch และ push](images/lab3-08-c48fe235.gif)

**ผลรันจริง**

```text
origin  https://github.com/ml-student/iris-remote-lab.git (fetch)
origin  https://github.com/ml-student/iris-remote-lab.git (push)
```

| บรรทัด | ความหมาย |
|---|---|
| `(fetch)` | ที่อยู่ที่ใช้รับงานจาก GitHub |
| `(push)` | ที่อยู่ที่ใช้ส่งงานขึ้น GitHub |

**ตรวจผล** ทั้งสองบรรทัดต้องเป็น URL ของ repository ที่คุณสร้าง ไม่ใช่ `ml-student` ของตัวอย่าง หาก URL ผิด ให้แก้ด้วย `git remote set-url origin <URL ที่ถูกต้อง>` ก่อน push

<a id="push"></a>

## 11. Push สาขา main ขึ้น GitHub ครั้งแรก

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

**ผลรันจริง**

```text
Username for 'https://github.com': ml-student
Password for 'https://ml-student@github.com':
Enumerating objects: 9, done.
Counting objects: 100% (9/9), done.
Delta compression using up to 32 threads
Compressing objects: 100% (6/6), done.
Writing objects: 100% (9/9), 866 bytes | 866.00 KiB/s, done.
Total 9 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/ml-student/iris-remote-lab.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

**ตรวจผลในเทอร์มินัล** ข้อความ `[new branch] main -> main` ยืนยันว่า Git สร้างสาขา `main` บน GitHub แล้ว และบรรทัดสุดท้ายยืนยันว่า `-u` ตั้งการติดตามเรียบร้อย จำนวน thread และขนาดข้อมูลอาจต่างจากตัวอย่าง

**ตรวจไฟล์และประวัติบน GitHub**

1. **ตรวจไฟล์** รีเฟรชหน้า **Quick setup** แล้วเลือกสาขา `main` ในแท็บ **Code** ควรพบเพียง `.gitignore`, `README.md` และ `iris.py`

![หน้า Code หลัง push จริง มี 3 ไฟล์และปุ่ม 3 Commits](images/github-code-3b8e10e0.png)

2. **ตรวจประวัติ** กด **3 Commits** เหนือตารางไฟล์ ตรวจลำดับ **C3 → C2 → C1** แล้วจดรหัสของ `Ignore local data and generated reports` ไว้เทียบกับผลใน `devtools`

![ประวัติ 3 commit บน GitHub จากรอบสาธิต รหัสล่าสุด e4a647a](images/github-commits-40e4e182.png)

`e4a647a` เป็นรหัสจาก repository สาธิต ให้ตรวจผลด้วยรหัสของคุณเอง

<a id="verify"></a>

## 12. ตรวจผลหลัง push · เปรียบเทียบ devtools กับ GitHub

ขั้นสุดท้ายยืนยันสามเรื่อง: เครื่องกับ GitHub มีประวัติตรงกัน ไม่มีงานค้างที่ยังไม่บันทึก และไฟล์ที่ถูกข้ามยังอยู่ในเครื่องแต่ไม่ได้ถูกส่งขึ้นไป กลับไปที่เทอร์มินัลใน `devtools` แล้วรัน

```bash
git status
git log --oneline
git status --ignored --short
```

![ตรวจสถานะ ประวัติ 3 commit และ 4 รายการที่ Git ข้ามใน devtools](images/lab3-10-792402a6.gif)

**ผลรันจริง**

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
e4a647a (HEAD -> main, origin/main) Ignore local data and generated reports
c901187 Count short petals
0d0a056 Start Iris lab
!! .env
!! data/
!! debug.log
!! report.txt
```

| ตรวจอะไร | ผลที่ควรเห็น |
|---|---|
| `git status` | `up to date with 'origin/main'` และ `working tree clean` |
| `git log --oneline` | มี 3 commit บรรทัดแรกมี `origin/main` อยู่ที่ commit เดียวกับ `HEAD -> main` |
| `git status --ignored --short` | `!! .env`, `!! data/`, `!! debug.log`, `!! report.txt` ยังอยู่ในเครื่อง |

**เปรียบเทียบผล** จาก 7 รายการใน `devtools` (ไม่นับ `.git`) มี 3 ไฟล์บน GitHub ส่วน 4 รายการที่มี `!!` อยู่ใน `devtools` เท่านั้น

![สรุปผลจาก devtools และ GitHub เทียบรายการที่ส่งกับรายการที่ Git ข้าม](images/devtools-vs-github-afd7222f.png)

**เกณฑ์ผ่าน** รหัส commit ล่าสุดตรงกันทั้งสองฝั่ง มีครบ 3 commit และหน้า **Code** แสดงเฉพาะ 3 ไฟล์ตามภาพ

### แนวทางตรวจสอบเมื่อผลไม่ตรงกับตัวอย่าง

| อาการ | สาเหตุที่พบบ่อย | วิธีแก้ |
|---|---|---|
| `403` หรือ `Permission denied` | URL ของ `origin` ผิด หรือ PAT มีสิทธิ์แค่อ่าน | ตรวจ `git remote -v` และให้ PAT มีสิทธิ์ **Contents → Read and write** |
| `Authentication failed` | วางรหัสผ่านบัญชีแทน PAT หรือ PAT หมดอายุ | สร้างหรือใช้ PAT ที่ยังไม่หมดอายุ |
| `rejected (fetch first)` | repository บน GitHub ไม่ว่าง เช่น เปิด Add README ไว้ | สร้าง repository ว่างใหม่ตามขั้นที่ 1 เพื่อรักษางานเดิม |
| ไฟล์ที่ควรถูกข้ามปรากฏบน GitHub | เคย `git add` ไฟล์นั้นก่อนเขียนกฎ | การเพิ่มกฎภายหลังไม่ลบไฟล์ออกจากประวัติเดิม ต้องเริ่มจากลำดับที่ถูกต้อง |

---

[← LAB 2](../01_LAB2/README.md) · [Week 02](../README.md) · [LAB 4 →](../03_LAB4/README.md)

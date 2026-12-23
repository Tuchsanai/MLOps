# LAB 4 · Iris Demo

[← LAB 3](../02_LAB3/README.md) · [Week 02](../README.md)

## วัตถุประสงค์

งานพัฒนาโมเดลมักทำร่วมกันหลายคน แต่ละคนมีสำเนาของ repository ในเครื่องตัวเอง เมื่อเพื่อนร่วมทีมส่งงานใหม่ขึ้น GitHub ไฟล์ในเครื่องของเราจะยังไม่เปลี่ยนจนกว่าจะรับงานนั้นลงมา แล็บนี้จำลองการทำงานของสองคนคือ **มิน** และ **พลอย** บนโปรเจกต์ Iris Demo เดียวกัน เพื่อดูว่า `git fetch`, `git merge` และ `git pull` เปลี่ยนไฟล์ในเครื่องตอนไหน

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. โคลน Private repository เดียวกันลงสองโฟลเดอร์ และส่งงานจากโฟลเดอร์หนึ่งด้วย `git push`
2. รับประวัติใหม่ด้วย `git fetch` และอธิบายได้ว่าทำไมไฟล์ในเครื่องยังไม่เปลี่ยน
3. ทดสอบ commit ของเพื่อนชั่วคราวด้วย `git switch --detach` ก่อนรวมด้วย `git merge`
4. รับงานและรวมในคำสั่งเดียวด้วย `git pull` แล้วตรวจผลด้วย `git status` และผลรันของโมเดล

## มินกับพลอยอยู่ตรงไหน

![มินและพลอยใช้เซิร์ฟเวอร์ devtools เครื่องเดียวกัน มินทำงานในโฟลเดอร์ min ส่วนพลอยทำงานในโฟลเดอร์ ploy แต่ละโฟลเดอร์มี Iris-demo ของตัวเองและรับส่งงานกับ GitHub](images/lab4-00-folders.png)

ในงานจริง มินกับพลอยจะใช้คอมพิวเตอร์คนละเครื่อง แต่ในแล็บนี้ทั้งคู่ใช้เซิร์ฟเวอร์ `devtools` **เครื่องเดียวกัน** จึงแยกเป็น **คนละโฟลเดอร์** แทน คุณเล่นทั้งสองบทเอง โดยเปิด SSH สองหน้าต่างและใช้บัญชี GitHub บัญชีเดียว

<a id="setup"></a>

| หน้าต่าง | โฟลเดอร์หลัง clone | งาน |
| --- | --- | --- |
| SSH 1 · มิน | `/workspace/min/Iris-demo` | ฝึกโมเดล จดผลครั้งแรก แล้วรับงานของพลอย |
| SSH 2 · พลอย | `/workspace/ploy/Iris-demo` | ลองเพิ่มตัวแปร ส่งโค้ดและผล แล้วจดวิธีแบ่งข้อมูล |

ไฟล์ในสองโฟลเดอร์ไม่เชื่อมกัน ถ้าพลอยแก้ `iris.py` ไฟล์ของมินจะยังเหมือนเดิม จนกว่าพลอยจะ push ขึ้น GitHub แล้วมินรับลงมารวม ก่อนพิมพ์คำสั่งให้ใช้ `pwd` ดูว่าอยู่ในโฟลเดอร์ของใคร

## ภาพรวมของแล็บ

![ภาพรวม LAB 4 แบ่งเป็น 6 ส่วน: 1 เตรียมโปรเจกต์ สร้าง repo กลาง v1 ที่มี 3 ไฟล์ · 2 มิน v2 · 3 พลอย v3 · 4 มินรับ v3 · 5 v4 และ pull · 6 ตรวจผล](images/lab4-00-overview.png)

ภาพแบ่งงานเป็น 6 ส่วน ให้เดินตามเลข 1–6 รูปหน้าใต้แต่ละงานบอกว่าใครเป็นคนทำ **วงเขียวคือมิน วงม่วงคือพลอย** คู่มือนี้แบ่งงานในภาพเป็น 13 ขั้นให้ลงมือทำตาม ตารางด้านล่างบอกว่าแต่ละส่วนอยู่ขั้นไหน เนื้อหาอยู่ในสไลด์ Week 02 [หน้า 60–64](../Week02_Git_Slides.html#60)

รหัส commit ในผลรันจริงของคู่มือนี้จะต่างจากของคุณเสมอ ให้ตรวจจากข้อความและลำดับ

| ส่วนในภาพ | ใครทำอะไร | ผลที่ได้ | ทำในขั้น |
| --- | --- | --- | --- |
| 1 · เตรียมโปรเจกต์ | สร้าง repo กลาง v1 บน GitHub ที่มี `README.md`, `iris.py` และ `petals.csv` | ทั้งคู่มีจุดเริ่มต้นเดียวกัน | 1–3 |
| 2 · มิน · v2 | มินโคลนมารัน แล้วจดชื่อโมเดล ค่า k และผลครั้งแรก | ใช้กลีบเลี้ยง 2 ค่า ได้ 77.8% | 4–5 |
| 3 · พลอย · v3 | พลอยโคลนมารัน แล้วเพิ่มข้อมูลกลีบดอก 2 ค่า | ได้ 100.0% | 6–7 |
| 4 · มินรับ v3 | มิน fetch มาทดสอบก่อน แล้วจึง merge | ได้ 100.0% เท่าพลอย | 8–10 |
| 5 · v4 และ pull | พลอยจดขนาดชุดฝึกและชุดทดสอบ แล้วมิน pull มารับ | เปลี่ยนเฉพาะ `README.md` | 11–12 |
| 6 · ตรวจผล | มินรันซ้ำและตรวจสถานะ | คะแนนเท่าเดิม ทั้งคู่มี v4 ตรงกัน | 13 |

## 1. รู้จักโปรเจกต์ Iris Demo และสามไฟล์ตั้งต้น

![มินเปิดโฟลเดอร์ที่มี README.md, iris.py และ petals.csv](images/iris-scene-1.png)

[ดาวน์โหลด iris-starter.zip](https://github.com/Tuchsanai/Master_MLOps/raw/refs/heads/main/week02/03_LAB4/iris-starter.zip) แล้วแตกไฟล์บน Windows โฟลเดอร์ `iris-starter` ต้องมีครบสามไฟล์

**[README.md](iris-starter/README.md) · สมุดบันทึกการทดลอง** ตอนนี้มีเพียงชื่อโครงการ มินและพลอยจะเติมชื่อโมเดล พารามิเตอร์ และผลการทดลองต่อท้ายไฟล์นี้

![เนื้อหา README.md รุ่นแรก มีบรรทัดเดียวคือ # Iris Demo](images/v1-readme.png)

**[iris.py](iris-starter/iris.py) · โปรแกรมทำนายสายพันธุ์** บรรทัด `X =` เลือกเฉพาะความยาวและความกว้างของกลีบเลี้ยง บรรทัดนี้คือจุดที่พลอยจะเปลี่ยน

![โค้ด iris.py ครบทุกบรรทัด เน้นบรรทัดที่เลือกตัวแปรสองตัวและ KNN ที่ k เท่ากับ 3](images/v1-iris.png)

**[petals.csv](iris-starter/petals.csv) · ข้อมูล Iris 30 แถว** `species` คือคำตอบ มีค่าที่วัดได้สี่ค่า โค้ดรุ่นแรกใช้เพียงสองคอลัมน์สีเขียว ส่วนสองคอลัมน์สีม่วงเป็นข้อมูลที่พลอยจะลองเพิ่ม

![ตัวอย่าง 6 แถวแรกจากไฟล์จริง มีรหัส สายพันธุ์ และค่าที่วัดได้สี่ค่าในหน่วยเซนติเมตร](images/v1-petals.png)

<a id="new"></a>

## 2. สร้าง Private repository แล้วอัปโหลดสามไฟล์ (v1)

![สร้าง Iris-demo แบบ Private อัปโหลด README.md, iris.py และ petals.csv แล้วตรวจ commit แรกบน main](images/iris-demo-upload-d66e08bb.gif)

ภาพเคลื่อนไหวนี้มี 9 ขั้น ลูกศรสีส้มชี้จุดที่ต้องคลิก

1. เปิด [New repository](https://github.com/new) ใช้บัญชีของคุณเป็น Owner ตั้งชื่อ `Iris-demo` ถ้าชื่อซ้ำ ให้ใช้ชื่ออื่นแล้วเปลี่ยนชื่อใน URL และคำสั่ง `cd` ให้ตรงกัน

![กรอกชื่อโปรเจกต์](images/name.png)

2. ที่ Choose visibility เลือก **Private**

![เลือก Private](images/private.png)

3. ปิด Add README เพราะชุดตั้งต้นมีไฟล์นี้อยู่แล้ว คง No .gitignore และ No license แล้วกด **Create repository**

![ตรวจตัวเลือกก่อนสร้าง](images/create.png)

<a id="upload"></a>

4. ที่ **Quick setup** กด **uploading an existing file**

![ตำแหน่งลิงก์ใน Quick setup](images/quick.png)

5. กด **choose your files** แล้วเข้าโฟลเดอร์ `iris-starter`

![เลือกไฟล์จากเครื่อง](images/upload.png)

![ตรวจชื่อทั้งสามก่อนเลือก](images/pick.png)

6. คลิกในรายการแล้วกด **Ctrl + A** ตรวจว่าช่อง File name มี `iris.py`, `petals.csv` และ `README.md` แล้วกด **Open**

![เลือกสามไฟล์ใน Windows](images/select.png)

7. ตรวจว่ามีสามชื่อดังภาพ หากมี `.zip` หรือมี `iris-starter/` นำหน้า ให้กด × ข้างรายการที่ผิดแล้วเลือกใหม่

![รายชื่อที่ GitHub รับแล้ว](images/review.png)

8. ใช้ข้อความ `Add files via upload` แล้วกด **Commit changes** ครั้งเดียว

![ข้อความและปุ่มบันทึกจริง](images/commit.png)

**ตรวจผล** หน้าโปรเจกต์ต้องมีป้าย **Private** สาขา `main` **1 Commit** และสามไฟล์อยู่หน้าแรก นี่คือ **v1**

![หน้าจอจริงของ GitHub แสดง Private, main, 1 Commit และรายชื่อไฟล์ทั้งสาม](images/files.png)

<a id="copy-https"></a>

## 3. คัดลอก HTTPS URL สำหรับมินและพลอย

บนหน้า **Iris-demo** กด **Code → HTTPS** แล้วกดปุ่มคัดลอกข้าง URL ทั้งสองหน้าต่างใช้ URL เดียวกันนี้กับ `git clone`

![ตัวอย่างปุ่มคัดลอก HTTPS URL ของ Iris-demo ในเมนู Code](images/https.png)

> ⚠️ `OWNER` ในภาพและในคำสั่งของคู่มือเป็น placeholder ที่ใช้แทนชื่อบัญชี ไม่ใช่ URL จริง ให้ใช้ URL ที่คัดลอกจากโปรเจกต์ของคุณเอง

<a id="part1"></a>

## 4. มินเข้า devtools โคลน v1 แล้วลองรัน

![มินสร้างโฟลเดอร์ min เพื่อแยกสำเนาของตัวเอง](images/min-dir.png)

<a id="ssh"></a>

มินเปิด PowerShell **หน้าต่างที่ 1** แล้วเข้า devtools ด้วยรหัสผ่านจาก Week 01

```powershell
ssh -p 2222 root@localhost
```

สร้างโฟลเดอร์ของมินใน `/workspace` แล้วโคลน เมื่อ Git ขอเข้าสู่ระบบ ให้ใช้ชื่อบัญชี GitHub และวาง Personal Access Token ในช่องรหัสผ่าน ถ้าโฟลเดอร์มีอยู่แล้วให้ตรวจงานเดิมก่อน อย่าโคลนทับ

```bash
hostname
cd /workspace
pwd
mkdir min
cd min
git clone https://github.com/OWNER/Iris-demo.git
cd Iris-demo
pwd
cat README.md
python3 iris.py
```

**ผลรันจริง**

![ผลรันจริงขั้นที่ 4 ใน devtools แบบพิมพ์ทีละคำสั่ง (บันทึกหน้าจอจริง)](images/lab4-run-04.gif)

```text
devtools
/workspace
Cloning into 'Iris-demo'...
remote: Enumerating objects: 5, done.
remote: Counting objects: 100% (5/5), done.
remote: Compressing objects: 100% (4/4), done.
remote: Total 5 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
Receiving objects: 100% (5/5), done.
/workspace/min/Iris-demo
# Iris Demo
Accuracy: 77.8%
```

มินใช้กลีบเลี้ยง 2 ค่า แบ่งข้อมูลเป็นชุดฝึก 21 แถวกับชุดทดสอบ 9 แถวด้วย `random_state=42` ทุกคนจึงได้ชุดทดสอบเดียวกัน KNN ทายถูก 7 จาก 9 ตัวอย่าง

<a id="part2"></a>

## 5. มินจดพารามิเตอร์และผลครั้งแรก แล้ว push เป็น v2

![มินจด KNN, n_neighbors=3 และ Baseline Accuracy 77.8% ลงใน README.md](images/iris-scene-3.png)

ใช้หน้าต่างมิน รันแต่ละคำสั่งที่มี `>>` เพียงครั้งเดียว เพราะการรันซ้ำจะเพิ่มบรรทัดเดิมอีกครั้ง

```bash
echo 'KNN (n_neighbors=3)' >> README.md
echo 'Baseline Accuracy: 77.8%' >> README.md
git add README.md
git commit -m "Record KNN parameters and baseline accuracy"
git push origin main
```

**ผลรันจริง**

![ผลรันจริงขั้นที่ 5 ใน devtools แบบพิมพ์ทีละคำสั่ง (บันทึกหน้าจอจริง)](images/lab4-run-05.gif)

```text
[main c748146] Record KNN parameters and baseline accuracy
 1 file changed, 2 insertions(+)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 32 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 392 bytes | 392.00 KiB/s, done.
Total 3 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/OWNER/Iris-demo.git
   bc0a36c..c748146  main -> main
```

> ถ้า Git แจ้ง `Author identity unknown` ให้ตั้งชื่อและอีเมลของคุณด้วย `git config user.name "YOUR_NAME"` และ `git config user.email "YOUR_EMAIL"` แล้วรันซ้ำตั้งแต่ `git commit`

<a id="part3"></a>

## 6. พลอยโคลน v2 แล้วตรวจผลเดิม

![พลอยใช้ SSH หน้าต่างที่สองและสร้างโฟลเดอร์ ploy](images/ploy-dir.png)

เปิด PowerShell **หน้าต่างที่ 2** แล้วเข้า devtools

```powershell
ssh -p 2222 root@localhost
```

พลอยสร้างโฟลเดอร์ข้าง `min` และใช้ URL เดียวกับมิน

```bash
cd /workspace
mkdir ploy
cd ploy
git clone https://github.com/OWNER/Iris-demo.git
cd Iris-demo
pwd
cat README.md
python3 iris.py
```

**ผลรันจริง**

![ผลรันจริงขั้นที่ 6 ใน devtools แบบพิมพ์ทีละคำสั่ง (บันทึกหน้าจอจริง)](images/lab4-run-06.gif)

```text
Cloning into 'Iris-demo'...
remote: Enumerating objects: 8, done.
remote: Counting objects: 100% (8/8), done.
remote: Compressing objects: 100% (7/7), done.
remote: Total 8 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
Receiving objects: 100% (8/8), done.
/workspace/ploy/Iris-demo
# Iris Demo
KNN (n_neighbors=3)
Baseline Accuracy: 77.8%
Accuracy: 77.8%
```

พลอยได้ README ที่มินบันทึกไว้ และรันได้ 77.8% เท่ามิน

<a id="features"></a>

## 7. พลอยเพิ่ม 2 features ใน iris.py แล้ว push เป็น v3

![พลอยส่งทั้งโค้ดและผลที่วัดได้ขึ้น GitHub](images/ploy-result.png)

พลอยเปลี่ยนบรรทัด `X = df[["sepal_length_cm", "sepal_width_cm"]]` เป็น `X = df` เพื่อใช้ค่าที่วัดได้ครบสี่ค่า คำสั่ง `sed` บรรทัดแรกแก้เฉพาะบรรทัดที่ขึ้นต้นด้วย `X = ` แล้วจดผลและส่ง **iris.py และ README.md** ใน commit เดียว

```bash
sed -i 's/^X = .*/X = df/' iris.py
python3 iris.py
echo 'Added petal length and width' >> README.md
echo 'New Accuracy: 100.0%' >> README.md
git add iris.py README.md
git commit -m "Add petal features and record accuracy"
git push origin main
```

**ผลรันจริง**

![ผลรันจริงขั้นที่ 7 ใน devtools แบบพิมพ์ทีละคำสั่ง (บันทึกหน้าจอจริง)](images/lab4-run-07.gif)

```text
Accuracy: 100.0%
[main df96084] Add petal features and record accuracy
 2 files changed, 3 insertions(+), 1 deletion(-)
Enumerating objects: 7, done.
Counting objects: 100% (7/7), done.
Delta compression using up to 32 threads
Compressing objects: 100% (4/4), done.
Writing objects: 100% (4/4), 467 bytes | 467.00 KiB/s, done.
Total 4 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/OWNER/Iris-demo.git
   c748146..df96084  main -> main
```

ชุดทดสอบยังเป็น 9 แถวเดิม ผล 100.0% จากตัวอย่างเพียง 9 แถวยังสรุปไม่ได้ว่าโมเดลจะทายถูกทุกครั้งกับข้อมูลใหม่

<a id="part4"></a>

## 8. มินรับประวัติด้วย git fetch

![มินรับประวัติใหม่แล้ว แต่ยังรันไฟล์เดิม](images/iris-scene-5.png)

กลับหน้าต่างที่ 1 ตรวจว่ามี `min` ใน path

```bash
pwd
git fetch origin
git status
cat README.md
python3 iris.py
```

**ผลรันจริง**

![ผลรันจริงขั้นที่ 8 ใน devtools แบบพิมพ์ทีละคำสั่ง (บันทึกหน้าจอจริง)](images/lab4-run-08.gif)

```text
/workspace/min/Iris-demo
remote: Enumerating objects: 7, done.
remote: Counting objects: 100% (7/7), done.
remote: Compressing objects: 100% (4/4), done.
remote: Total 4 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
Unpacking objects: 100% (4/4), 447 bytes | 447.00 KiB/s, done.
From https://github.com/OWNER/Iris-demo
   c748146..df96084  main       -> origin/main
On branch main
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
  (use "git pull" to update your local branch)

nothing to commit, working tree clean
# Iris Demo
KNN (n_neighbors=3)
Baseline Accuracy: 77.8%
Accuracy: 77.8%
```

`git fetch` รับประวัติใหม่มาเก็บไว้ที่ `origin/main` (v3) แต่ `main` และไฟล์ในโฟลเดอร์ยังเป็น v2 จึงเห็นคำว่า `behind` README ยังมีสามบรรทัด และยังรันได้ 77.8%

<a id="preview"></a>

## 9. มินเปิด v3 ชั่วคราวเพื่อทดสอบ

![มินอ่านบันทึกการทดลองและทดสอบโค้ด v3 ของพลอย](images/min-test-v3.png)

ขั้นที่ 8 ต้องได้ `working tree clean` ก่อน คำสั่งแรกเปิด commit ของ `origin/main` โดยตรง (เรียกว่า detached HEAD) ไฟล์ในโฟลเดอร์จะเป็น v3 ชั่วคราว ส่วนสาขา `main` ยังชี้ที่ v2

```bash
git switch --detach origin/main
cat README.md
python3 iris.py
```

**ผลรันจริง**

![ผลรันจริงขั้นที่ 9 ใน devtools แบบพิมพ์ทีละคำสั่ง (บันทึกหน้าจอจริง)](images/lab4-run-09.gif)

```text
HEAD is now at df96084 Add petal features and record accuracy
# Iris Demo
KNN (n_neighbors=3)
Baseline Accuracy: 77.8%
Added petal length and width
New Accuracy: 100.0%
Accuracy: 100.0%
```

คะแนนตรงกับที่พลอยบันทึก จึงไปต่อ ถ้าไม่ตรง ให้กลับด้วย `git switch main` แล้วตรวจสอบกับพลอยก่อนรวมงาน

<a id="part5"></a>

## 10. มินกลับ main แล้ว merge

![มินรวมงานจาก origin/main เข้าสาขา main](images/iris-scene-6.png)

```bash
git switch main
git merge origin/main
cat README.md
git status
python3 iris.py
```

**ผลรันจริง**

![ผลรันจริงขั้นที่ 10 ใน devtools แบบพิมพ์ทีละคำสั่ง (บันทึกหน้าจอจริง)](images/lab4-run-10.gif)

```text
Previous HEAD position was df96084 Add petal features and record accuracy
Switched to branch 'main'
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
  (use "git pull" to update your local branch)
Updating c748146..df96084
Fast-forward
 README.md | 2 ++
 iris.py   | 2 +-
 2 files changed, 3 insertions(+), 1 deletion(-)
# Iris Demo
KNN (n_neighbors=3)
Baseline Accuracy: 77.8%
Added petal length and width
New Accuracy: 100.0%
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
Accuracy: 100.0%
```

`Fast-forward` แปลว่า `main` เลื่อนจาก v2 ไป v3 ได้ทันทีเพราะไม่มีงานแยกกัน ตอนนี้มินใช้โค้ดใหม่และได้ 100.0% เท่าพลอย

<a id="part6"></a>

## 11. พลอยบันทึกวิธีแบ่งข้อมูลเป็น v4

![พลอยเพิ่มขนาดชุดฝึกและชุดทดสอบใน README.md](images/ploy-rule.png)

กลับหน้าต่างที่ 2 ตรวจว่ามี `ploy` ใน path

```bash
pwd
echo 'Train: 21, test: 9' >> README.md
git add README.md
git commit -m "Document KNN split"
git push origin main
```

**ผลรันจริง**

![ผลรันจริงขั้นที่ 11 ใน devtools แบบพิมพ์ทีละคำสั่ง (บันทึกหน้าจอจริง)](images/lab4-run-11.gif)

```text
/workspace/ploy/Iris-demo
[main bd17d3a] Document KNN split
 1 file changed, 1 insertion(+)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 32 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 362 bytes | 362.00 KiB/s, done.
Total 3 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/OWNER/Iris-demo.git
   df96084..bd17d3a  main -> main
```

<a id="pull"></a>

## 12. มินใช้ git pull รับ v4

![มินรับเอกสารใหม่แล้วตรวจคะแนนอีกครั้ง](images/iris-scene-8.png)

กลับหน้าต่างที่ 1 ตรวจว่าไม่มีงานค้างก่อน pull `git pull` คือ `git fetch` ตามด้วย `git merge` ในคำสั่งเดียว

```bash
pwd
git status
git pull
cat README.md
```

**ผลรันจริง**

![ผลรันจริงขั้นที่ 12 ใน devtools แบบพิมพ์ทีละคำสั่ง (บันทึกหน้าจอจริง)](images/lab4-run-12.gif)

```text
/workspace/min/Iris-demo
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
remote: Enumerating objects: 5, done.
remote: Counting objects: 100% (5/5), done.
remote: Compressing objects: 100% (3/3), done.
remote: Total 3 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
Unpacking objects: 100% (3/3), 342 bytes | 342.00 KiB/s, done.
From https://github.com/OWNER/Iris-demo
   df96084..bd17d3a  main       -> origin/main
Updating df96084..bd17d3a
Fast-forward
 README.md | 1 +
 1 file changed, 1 insertion(+)
# Iris Demo
KNN (n_neighbors=3)
Baseline Accuracy: 77.8%
Added petal length and width
New Accuracy: 100.0%
Train: 21, test: 9
```

ถ้า Git แจ้งว่าจะเขียนทับงานที่ยังไม่ได้บันทึก หรือประวัติแยกกัน ให้หยุดตรวจสอบก่อน

<a id="part7"></a>
<a id="results"></a>

## 13. ตรวจผลสุดท้าย

ทำต่อในหน้าต่างที่ 1 ของมิน

```bash
head -n 4 petals.csv
python3 iris.py
cat README.md
git status
```

**ผลรันจริง**

![ผลรันจริงขั้นที่ 13 ใน devtools แบบพิมพ์ทีละคำสั่ง (บันทึกหน้าจอจริง)](images/lab4-run-13.gif)

```text
sample_id,species,sepal_length_cm,sepal_width_cm,petal_length_cm,petal_width_cm
1,setosa,5.1,3.5,1.4,0.2
51,versicolor,7.0,3.2,4.7,1.4
101,virginica,6.3,3.3,6.0,2.5
Accuracy: 100.0%
# Iris Demo
KNN (n_neighbors=3)
Baseline Accuracy: 77.8%
Added petal length and width
New Accuracy: 100.0%
Train: 21, test: 9
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

**ส่งงาน** ภาพจากหน้าต่างมินหลัง fetch ระหว่างทดสอบ v3 หลัง merge และหลัง pull พร้อม README.md ครบหกบรรทัดและ `working tree clean` ปิดข้อมูลส่วนตัวก่อนส่ง แล้วอธิบายสั้น ๆ ว่าทำไมไฟล์ยังเป็น v2 หลัง fetch ทำไมคะแนนเปลี่ยนหลัง merge และทำไมคะแนนคงเดิมหลัง pull

---

แนวทางฝึกสองบทดัดแปลงจาก [DevTools · Two Machines, One Project](https://github.com/Tuchsanai/DevTools/tree/main/01_Version_Control_Git/02_Git_Workflow_and_Remote_Sync/02_LAB_fetch_pull)

[← LAB 3](../02_LAB3/README.md) · [Week 02](../README.md)

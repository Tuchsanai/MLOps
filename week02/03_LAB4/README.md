# LAB 4 · Iris Demo

**พลอยส่งโค้ดที่ทายถูก 9 จาก 9 ตัวอย่างขึ้น GitHub แล้ว ทำไมมินรันได้แค่ 7 จาก 9 เหมือนเดิม?** ลองเปิดสองหน้าต่างเพื่อดูว่า `git fetch`, `git merge` และ `git pull` เปลี่ยนไฟล์ตอนไหน

[ดาวน์โหลดชุดเริ่มต้นจาก GitHub](https://github.com/Tuchsanai/Master_MLOps/raw/refs/heads/main/week02/03_LAB4/iris-starter.zip) · [เริ่มลงมือ](#setup) · [เทียบผล](#results)

## 1 · เปิดโปรเจกต์ของมินบน GitHub

มินมีโปรเจกต์ **Iris Demo** อยู่ใน Private repository ชื่อ `Iris-demo` มีสาขาเดียวคือ `main` เมื่อบันทึกครั้งแรกจะเห็น **1 Commit** และไฟล์ 3 ไฟล์ที่ระดับบนสุด เราเรียกจุดนี้ว่า **v1**

![มินเปิดโฟลเดอร์ที่มี README.md, iris.py และ petals.csv](images/iris-scene-1.png)

**บน GitHub ดูที่แท็บ Code** ตรวจชื่อ `Iris-demo` ป้าย **Private** และสาขา `main` แล้วดูรายชื่อไฟล์ในกรอบสีส้ม

![หน้าจอจริงของ GitHub แสดง Private, main, 1 Commit และรายชื่อไฟล์ทั้งสาม](images/files.png)

### เปิดดูข้างในทั้งสามไฟล์

**[README.md](iris-starter/README.md) · สมุดบันทึกการทดลอง** ตอนนี้มีเพียงชื่อโครงการ ต่อไปมินจะจดชื่อโมเดล พารามิเตอร์ และผลครั้งแรก ส่วนพลอยจะเติมผลรอบใหม่และวิธีแบ่งข้อมูล

![เนื้อหา README.md รุ่นแรก มีบรรทัดเดียวคือ # Iris Demo](images/v1-readme.png)

**[iris.py](iris-starter/iris.py) · โปรแกรมทำนายสายพันธุ์** มองหาบรรทัด `X =` มินเลือกเฉพาะความยาวและความกว้างของกลีบเลี้ยง บรรทัดนี้คือจุดที่พลอยจะเปลี่ยนในการทดลองรอบถัดไป

![โค้ด iris.py ครบทุกบรรทัด เน้นบรรทัดที่เลือกตัวแปรสองตัวและ KNN ที่ k เท่ากับ 3](images/v1-iris.png)

**[petals.csv](iris-starter/petals.csv) · ข้อมูล Iris 30 แถว 6 คอลัมน์** แต่ละแถวแทนดอกไม้หนึ่งตัวอย่าง `species` คือคำตอบ มีค่าที่วัดได้สี่ค่า แต่โค้ดรุ่นแรกใช้แค่สองคอลัมน์สีเขียว ส่วนอีกสองคอลัมน์สีม่วงเป็นข้อมูลที่พลอยจะลองเพิ่ม

![ตัวอย่าง 6 แถวแรกจากไฟล์จริง มีรหัส สายพันธุ์ และค่าที่วัดได้สี่ค่าในหน่วยเซนติเมตร](images/v1-petals.png)

[เปิดดูครบ 30 แถว](iris-starter/petals.csv) · ข้อมูลจาก `sklearn.datasets.load_iris()` เลือกทุก 5 แถว เริ่มที่แถวแรกของแต่ละสายพันธุ์ ได้ setosa, versicolor และ virginica อย่างละ 10 ตัวอย่าง

## แผนการทดลอง

[มินโคลน](#part1) · [มิน push](#part2) · [พลอยโคลน](#part3) · [พลอยเพิ่ม features](#features) · [มิน fetch](#part4) · [ทดสอบ v3](#preview) · [merge](#part5) · [บันทึกขนาดชุดข้อมูล](#part6) · [pull](#pull)

| รุ่นบน GitHub | ใครทำอะไร | สิ่งที่มินจะตรวจ |
| --- | --- | --- |
| v1 | มินตั้งต้นด้วยสามไฟล์ | ใช้กลีบเลี้ยง 2 ค่า ได้ 77.8% |
| v2 | มินส่งชื่อโมเดล ค่า k และผล 77.8% | พลอยโคลนแล้วได้คะแนนเท่ามิน |
| v3 | พลอยส่งโค้ดใหม่และผลการทดลอง | มิน fetch แล้วทดสอบ v3 ชั่วคราวก่อน merge |
| v4 | พลอยเพิ่มขนาดชุดฝึกและชุดทดสอบ | มินลอง pull แล้วตรวจว่าคะแนนเปลี่ยนไหม |

<a id="setup"></a>
## คนเดียว สองบท สองหน้าต่าง SSH

| หน้าต่าง | โฟลเดอร์หลัง clone | งาน |
| --- | --- | --- |
| SSH 1 · มิน | `/workspace/min/Iris-demo` | ฝึกโมเดล จดพารามิเตอร์และผลครั้งแรก แล้วรับงานของพลอย |
| SSH 2 · พลอย | `/workspace/ploy/Iris-demo` | ลองเพิ่มตัวแปร ส่งโค้ดและผล แล้วจดวิธีแบ่งข้อมูล |

**ใช้บัญชี GitHub ของคุณเพียงบัญชีเดียว** มินกับพลอยเป็นบทที่คุณสลับเล่นเอง เริ่มที่หน้าต่างมิน แล้วเปิด PowerShell อีกหน้าต่างเมื่อถึงขั้น 4 ทั้งสองหน้าต่างเข้า devtools เดียวกัน แต่โคลนแยกกันคนละโฟลเดอร์

ทั้งสองโฟลเดอร์ใช้ URL ของ Private repo เดียวกัน ถ้า GitHub ขอให้ยืนยันตัวตนอีกครั้ง ให้ใช้บัญชีเดิม เก็บรหัสผ่านและ token ไว้กับตัว

### เตรียมชุดเริ่มต้นบน Windows

[ดาวน์โหลด iris-starter.zip จาก GitHub](https://github.com/Tuchsanai/Master_MLOps/raw/refs/heads/main/week02/03_LAB4/iris-starter.zip) แล้วแตกไฟล์บน Windows เปิดโฟลเดอร์ `iris-starter` และตรวจว่ามีครบทั้ง 3 ไฟล์

<a id="new"></a>
### สร้าง Private repository

GIF นี้มี 9 ขั้น เริ่มจากสร้าง **Iris-demo** แบบ **Private** และจบเมื่ออัปโหลดครบ 3 ไฟล์บน `main` แล้วเห็น **1 Commit** ลูกศรสีส้มชี้จุดที่ต้องคลิก หลังจากนั้นให้ทำตามขั้นตอน[คัดลอก HTTPS URL](#copy-https)

![สร้าง Iris-demo แบบ Private อัปโหลด README.md, iris.py และ petals.csv แล้วตรวจ commit แรกบน main](images/iris-demo-upload-d66e08bb.gif)

1. เปิด [New repository](https://github.com/new) ใช้บัญชีของคุณเป็น Owner ตั้งชื่อ `Iris-demo` ถ้าชื่อซ้ำ ให้เลือกชื่อใหม่แล้วเปลี่ยนชื่อใน URL และคำสั่ง cd ให้ตรงกัน

![กรอกชื่อโปรเจกต์](images/name.png)

2. ที่ Choose visibility เลือก **Private**

![เลือก Private](images/private.png)

3. ปิด Add README เพราะชุดตั้งต้นมีไฟล์นี้อยู่แล้ว คง No .gitignore และ No license ตรวจอีกครั้งแล้วกด **Create repository** ในบัญชีคุณ

![ตรวจตัวเลือกก่อนสร้าง](images/create.png)

<a id="upload"></a>
### อัปโหลดสามไฟล์ไปยัง Iris-demo

เริ่มจาก **Iris-demo** ที่เพิ่งสร้างในบัญชีของคุณ ภาพด้านล่างมาจากการอัปโหลดจริงบน Windows และ GitHub

### เลือกไฟล์ให้ถูก

1. ที่ **Quick setup** กด **uploading an existing file**

![ตำแหน่งลิงก์ใน Quick setup](images/quick.png)

2. กด **choose your files** แล้วเข้าโฟลเดอร์ `iris-starter` ที่แตก ZIP แล้ว

![เลือกไฟล์จากเครื่อง](images/upload.png)

![ตรวจชื่อทั้งสามก่อนเลือก](images/pick.png)

3. เมื่อมีเพียงสามไฟล์นี้ ให้คลิกในรายการแล้วกด **Ctrl + A** ตรวจชื่อ `iris.py`, `petals.csv` และ `README.md` ในช่อง File name จากนั้นกด **Open**

![เลือกสามไฟล์ใน Windows](images/select.png)

ถ้าเปิด File Explorer ไว้แล้ว ให้เลือกสามไฟล์ในโฟลเดอร์ iris-starter กดเมาส์ค้างบนไฟล์ที่เลือก ลากไปยังกรอบ **Drag files here** บน GitHub แล้วปล่อย

### ตรวจแล้วบันทึก v1

ตรวจว่ามีสามชื่อดังภาพ หากมี `.zip` หรือมี `iris-starter/` นำหน้า ให้กด × ข้างรายการที่ผิดแล้วเลือกไฟล์ใหม่

![รายชื่อที่ GitHub รับแล้ว](images/review.png)

ใช้ข้อความ `Add files via upload` ในช่องแรก แล้วกด **Commit changes** ครั้งเดียว

![ข้อความและปุ่มบันทึกจริง](images/commit.png)

ตรวจป้าย **Private** สาขา **main** และ **1 Commit** ทั้งสามไฟล์ต้องอยู่หน้าแรกของโปรเจกต์ นี่คือ **v1** ของมิน

[เทียบกับภาพรายชื่อสามไฟล์บน GitHub](images/files.png)

<a id="copy-https"></a>
### คัดลอก HTTPS URL สำหรับมินและพลอย

บนหน้า **Iris-demo** กด **Code → HTTPS** แล้วกดปุ่มคัดลอกข้าง URL ใช้ลิงก์เดียวกันกับคำสั่ง `git clone` ในหน้าต่าง SSH ทั้งสองหน้าต่าง

ตัวอย่าง `https://github.com/OWNER/Iris-demo.git` ในภาพใช้ `OWNER` แทนชื่อบัญชี ให้ใช้ URL ที่คัดลอกจากโปรเจกต์ของคุณ

![ตัวอย่างปุ่มคัดลอก HTTPS URL ของ Iris-demo ในเมนู Code](images/https.png)

<a id="part1"></a>
## 2 · มินเข้า devtools โคลน v1 แล้วลองรัน

![มินสร้างโฟลเดอร์ min เพื่อแยกสำเนาของตัวเอง](images/min-dir.png)

<a id="ssh"></a>
### เข้า devtools ผ่าน SSH

มินเปิด PowerShell หน้าต่างที่ 1 บน Windows แล้วเข้าสู่ devtools

```powershell
ssh -p 2222 root@localhost
```

ใช้รหัสผ่านจาก Week 01 ขณะพิมพ์รหัสผ่านจะไม่มีตัวอักษรขึ้นบนจอ เมื่อเข้าได้แล้วรันในหน้าต่างเดิม

```bash
hostname
cd /workspace
pwd
```

ตรวจว่าได้ `devtools` และ `/workspace` จากนั้นสร้างโฟลเดอร์ของมินในหน้าต่างนี้

เริ่มในหน้าต่างที่ 1 ที่ `/workspace` แทน `OWNER` ด้วยชื่อบัญชี GitHub ของคุณ หรือใช้ URL ที่คัดลอกจาก Code → HTTPS เมื่อ Git ขอเข้าสู่ระบบ ให้ใช้บัญชี GitHub ของตัวเองและใช้ Personal Access Token ในช่องรหัสผ่าน ถ้าโฟลเดอร์มีอยู่แล้วให้ตรวจงานเดิมก่อน อย่าโคลนทับ

```bash
mkdir min
cd min
git clone https://github.com/OWNER/Iris-demo.git
cd Iris-demo
pwd
cat README.md
python3 iris.py
```

ตรวจว่า `pwd` ได้ `/workspace/min/Iris-demo` และ README.md มีเพียง `# Iris Demo` ผลที่คาดคือ `Accuracy: 77.8%`

มินใช้เพียงสองค่าของกลีบเลี้ยง แบ่งข้อมูลเป็นชุดฝึก 21 แถวกับชุดทดสอบ 9 แถวด้วย `random_state=42` ทั้งสองรอบจึงใช้ชุดเดียวกัน KNN ดูตัวอย่างฝึกที่ใกล้ที่สุด 3 ตัวเพื่อทายสายพันธุ์ มินทายถูก 7 จาก 9 ตัวอย่าง

<a id="part2"></a>
## 3 · มินบันทึกพารามิเตอร์ KNN และผลครั้งแรก แล้ว push เป็น v2

> **Min** — “My KNN model reached 77.8% accuracy with n_neighbors=3.”

![มินจด KNN, n_neighbors=3 และ Baseline Accuracy 77.8% ลงใน README.md](images/iris-scene-3.png)

มินใช้ `KNeighborsClassifier(n_neighbors=3)` ใน iris.py จึงจด `KNN (n_neighbors=3)` ให้พลอยตรวจซ้ำ ค่า 3 กำหนดก่อนฝึกและยังไม่ได้เปรียบเทียบกับค่าอื่น

ใช้หน้าต่างมิน บันทึกค่าที่ใช้จริง รันแต่ละคำสั่งที่มี `>>` เพียงครั้งเดียว เพราะการรันซ้ำจะเพิ่มบรรทัดเดิมอีกครั้ง

```bash
echo 'KNN (n_neighbors=3)' >> README.md
echo 'Baseline Accuracy: 77.8%' >> README.md
git add README.md
git commit -m "Record KNN parameters and baseline accuracy"
git push origin main
```

> **เฉพาะเมื่อ Git แจ้ง `Author identity unknown`** ให้ตั้งชื่อและอีเมลของคุณในโฟลเดอร์ที่แจ้งเตือนด้วย `git config user.name "YOUR_NAME"` และ `git config user.email "YOUR_EMAIL"` แล้วรันซ้ำตั้งแต่ `git commit` ใช้ข้อมูลเดียวกันทั้งสองบท การตั้งค่าแบบนี้มีผลเฉพาะโฟลเดอร์ที่กำลังใช้อยู่

ตรวจใน GitHub ว่า README.md มีทั้ง `KNN (n_neighbors=3)` และ `Baseline Accuracy: 77.8%` แล้วเปิดหน้าต่างมินค้างไว้

<a id="part3"></a>
## 4 · พลอยโคลน v2 แล้วตรวจผลเดิม

![พลอยใช้ SSH หน้าต่างที่สองและสร้างโฟลเดอร์ ploy](images/ploy-dir.png)

เปิด PowerShell **หน้าต่างที่ 2** แล้วเข้า devtools
```powershell
ssh -p 2222 root@localhost
```

พลอยสร้างโฟลเดอร์ข้าง ๆ min และใช้ URL เดียวกับมิน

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

ตรวจว่าอยู่ที่ `/workspace/ploy/Iris-demo` เห็น `KNN (n_neighbors=3)` ตรงกับ iris.py และรันได้ 77.8% เท่ากับมินก่อนบันทึก ถ้าได้ค่าต่างกันให้ตรวจไฟล์และเวอร์ชันที่โคลนมา

<a id="features"></a>
## 5 · พลอยเพิ่ม 2 features ใน iris.py แล้ว push เป็น v3

> **Ploy** — “I added petal length and width. Accuracy went from 77.8% to 100% on the same nine samples.”

![พลอยส่งทั้งโค้ดและผลที่วัดได้ขึ้น GitHub](images/ploy-result.png)

เริ่มจากผล 77.8% เหมือนมิน พลอยเปลี่ยนแค่บรรทัดที่เลือกตัวแปรใน `iris.py` จาก `X = df[["sepal_length_cm", "sepal_width_cm"]]` เป็น `X = df` ตอนนี้โปรแกรมแยก ID กับคำตอบ species ออกแล้ว จึงเหลือเฉพาะค่าที่วัดได้สี่ช่อง

ใช้คำสั่งด้านล่างแทนการแก้ด้วยมือได้ใน devtools บรรทัดแรกแก้เฉพาะบรรทัดที่ขึ้นต้นด้วย `X = ` ของไฟล์ตัวอย่าง

```bash
sed -i 's/^X = .*/X = df/' iris.py
python3 iris.py
```

ผลที่ได้คือ `Accuracy: 100.0%` หรือถูก 9 จาก 9 บนชุดเดิม โดยยังใช้ k = 3 และ random_state = 42 ผลจากตัวอย่างเพียง 9 แถวนี้ยังสรุปไม่ได้ว่าโมเดลจะทายถูกทุกครั้งกับข้อมูลใหม่

พลอยจดสิ่งที่เปลี่ยนและผลครั้งใหม่ต่อจากผลของมินใน README.md แล้วส่ง **iris.py และ README.md** ใน commit เดียว

```bash
echo 'Added petal length and width' >> README.md
echo 'New Accuracy: 100.0%' >> README.md
git add iris.py README.md
git commit -m "Add petal features and record accuracy"
git push origin main
```

<a id="part4"></a>
หลัง push สำเร็จ เปิด GitHub ที่สาขา `main` จะเห็น commit ใหม่ **Add petal features and record accuracy** ต่อจาก commit ของมิน

| v2 · มิน | → | v3 · พลอย |
| --- | :---: | --- |
| กลีบเลี้ยง 2 ค่า | เพิ่มความยาวและความกว้างกลีบดอก | รวม 4 ค่า |
| 7/9 ถูก · 77.8% | ใช้ชุดทดสอบเดิม | 9/9 ถูก · 100.0% |

## 6 · มินเห็น commit ใหม่ อยากทดสอบก่อนรวม

> **Min** — “Can I try your commit before merging it?”

### 6.1 รับประวัติด้วย fetch

![มินรับประวัติใหม่แล้ว แต่ยังรันไฟล์เดิม](images/iris-scene-5.png)

กลับหน้าต่างที่ 1 ตรวจว่ามี `min` ใน path

```bash
pwd
git fetch origin
git status
cat README.md
python3 iris.py
```

`origin/main` เป็น v3 แต่ `main` และไฟล์ยังอยู่ v2 สังเกตคำว่า `behind` และ README ที่มีเพียงสามบรรทัด ลองดูผลที่มินรัน ยังได้ 77.8% เพราะ iris.py ในโฟลเดอร์ยังเป็นโค้ดเดิม เก็บภาพผลนี้ไว้เทียบกับตอนทดสอบ v3

<a id="preview"></a>
### 6.2 เปิด v3 ชั่วคราว อ่าน README แล้วรันจริง

![มินอ่านบันทึกการทดลองและทดสอบโค้ด v3 ของพลอย](images/min-test-v3.png)

ตรวจผล `git status` จากข้อ 6.1 ว่ามี `working tree clean` ถ้ามีงานที่ยังไม่ได้บันทึก ให้หยุดตรวจสอบก่อน ในแล็บนี้ให้ทดสอบเฉพาะโค้ดของคู่ที่ตรวจสอบแล้ว

```bash
git switch --detach origin/main
cat README.md
```

คำว่า **detached HEAD** หมายถึงเราเปิดดู commit โดยตรง ตอนนี้ไฟล์ในโฟลเดอร์มินเปลี่ยนเป็น v3 ชั่วคราว ส่วนสาขา `main` ยังชี้ที่ v2 ในขั้นนี้ให้อ่านและทดสอบเท่านั้น

```text
# Iris Demo
KNN (n_neighbors=3)
Baseline Accuracy: 77.8%
Added petal length and width
New Accuracy: 100.0%
```

ลองรันโค้ดเพื่อตรวจว่าคะแนนตรงกับบันทึกของพลอย

```bash
python3 iris.py
```

**ผลที่คาด** `Accuracy: 100.0%` ถ้าตรงกันจึงไปต่อ ถ้าไม่ตรง ให้กลับด้วย `git switch main` แล้วตรวจสอบกับพลอยก่อนรวมงาน

<a id="part5"></a>
## 7 · มินกลับ main แล้ว merge หลังทดสอบผ่าน

![มินรวมงานจาก origin/main เข้าสาขา main](images/iris-scene-6.png)

กลับไปที่ `main` ก่อน ตอนนี้ไฟล์จะกลับเป็น v2 แล้วจึงรวม v3 จาก `origin/main` ด้วยคำสั่งถัดไป

```bash
git switch main
git merge origin/main
cat README.md
git status
python3 iris.py
```

เมื่อเห็น `Fast-forward` และ `New Accuracy: 100.0%` ในบรรทัดที่ห้า แสดงว่า main มาถึง v3 แล้ว มินรันโค้ดที่ใช้ 4 ค่าได้ 100.0% เท่ากับพลอย

<a id="part6"></a>
## 8 · พลอยบันทึกวิธีแบ่งข้อมูลเป็น v4

![พลอยเพิ่มขนาดชุดฝึกและชุดทดสอบใน README.md](images/ploy-rule.png)

กลับหน้าต่างที่ 2 ตรวจว่ามี `ploy` ใน path ใช้สำเนาเดิม

```bash
pwd
echo 'Train: 21, test: 9' >> README.md
git add README.md
git commit -m "Document KNN split"
git push origin main
```

<a id="pull"></a>
## 9 · มินใช้ pull เพื่อรับ v4

![มินรับเอกสารใหม่แล้วตรวจคะแนนอีกครั้ง](images/iris-scene-8.png)

กลับหน้าต่างที่ 1 ตรวจว่าไม่มีงานค้างก่อน pull หากพบงานค้างให้หยุดตรวจสอบกับผู้สอน

```bash
pwd
git status
git pull
cat README.md
```

**ตรวจผล** มองหาคำว่า `Fast-forward` แล้วอ่านบรรทัดที่หก `Train: 21, test: 9`

ในแล็บนี้ `main` ติดตาม `origin/main` ตั้งแต่ clone และมินไม่มี commit แยกออกไป จึงพิมพ์ `git pull` ได้เลย Git รับประวัติใหม่แล้วเลื่อน `main` จาก v3 ไป v4 รอบนี้มีเพียง `README.md` ที่เปลี่ยน ส่วน `iris.py` และ `petals.csv` ยังเหมือนเดิม

ถ้า Git แจ้งว่าจะเขียนทับงานที่ยังไม่ได้บันทึกหรือประวัติแยกกัน ให้หยุดตรวจสอบก่อน

<a id="part7"></a>
## ตรวจผลและส่งงาน

```bash
head -n 4 petals.csv
python3 iris.py
cat README.md
git status
```

เมื่อจบแล็บ `cat README.md` ควรได้หกบรรทัดนี้

```text
# Iris Demo
KNN (n_neighbors=3)
Baseline Accuracy: 77.8%
Added petal length and width
New Accuracy: 100.0%
Train: 21, test: 9
```

ส่งภาพจากหน้าต่างมินหลัง fetch ระหว่างทดสอบ v3 หลัง merge และหลัง pull พร้อมผลรัน README.md ครบหกบรรทัดและ `working tree clean` ปิดข้อมูลส่วนตัวก่อนส่ง อธิบายว่าทำไมไฟล์ยังอยู่ v2 หลัง fetch ทำไมคะแนนจึงเปลี่ยนหลัง merge และทำไม pull รอบสุดท้ายคะแนนคงเดิม

<a id="results"></a>
## เทียบกับผลรันจริง

[ดาวน์โหลดบันทึก SSH](ssh-results.txt) ตัวอย่างนี้ใช้ไฟล์ iris-starter ในโฟลเดอร์ทดสอบใต้ /workspace ใน devtools โดยมี Git remote แยกและโฟลเดอร์ของมินกับพลอยคนละชุด รหัส commit และที่อยู่ remote ของคุณจึงต่างจากตัวอย่างได้

| หลังคำสั่งของมิน | main | origin/main | สิ่งที่เห็นใน README.md |
|---|---|---|---|
| `git fetch origin` | v2 | v3 | 3 บรรทัด · รันได้ 77.8% |
| `git switch --detach origin/main` | v2 | v3 | 5 บรรทัด · ทดสอบ v3 ได้ 100.0% |
| `git switch main` | v2 | v3 | 3 บรรทัด · กลับมาใช้ไฟล์ v2 |
| `git merge origin/main` | v3 | v3 | 5 บรรทัด · รันได้ 100.0% |
| `git pull` | v4 | v4 | 6 บรรทัด · ยังได้ 100.0% |

หลัง fetch มินยังได้ 77.8% เมื่อเปิด v3 ชั่วคราวจึงได้ 100.0% พอ merge แล้ว main ก็ใช้โค้ดใหม่ด้วย ส่วน pull รอบสุดท้ายได้ 100.0% เท่าเดิม เพราะ v4 แก้เพียง README.md

แนวทางฝึกสองบทดัดแปลงจาก [DevTools · Two Machines, One Project](https://github.com/Tuchsanai/DevTools/tree/main/01_Version_Control_Git/02_Git_Workflow_and_Remote_Sync/02_LAB_fetch_pull)

# LAB 1 · สร้าง branch แล้วดูว่า HEAD อยู่ที่ไหน

[Week 03](../README.md) · [LAB 2 →](../01_LAB2/README.md)

## วัตถุประสงค์

**มิน** กับ **ก้อง** ดูแลโมเดลแยกไวน์ 3 ชนิดด้วยกัน โมเดลบน `main` ได้ Accuracy 0.722 คือทายถูกราว 72% ก้องใช้รุ่นนี้ทำงานอยู่ทุกวัน มินอยากลองปรับสเกลข้อมูล แต่ถ้าแก้ไฟล์บน `main` ตรง ๆ แล้วพัง ก้องจะใช้งานไม่ได้ มินจึงสร้าง **branch** ใหม่ไว้ทดลอง

![ก้องใช้ main ที่ได้ 0.722 ต่อไป ส่วนมินทดลองบน add-scaling ได้ 0.944 โดยไม่รบกวนกัน](images/lab1-scene.png)

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. อธิบายได้ว่า branch คือป้ายชื่อที่ชี้ไปยัง commit ไม่ใช่การคัดลอกโฟลเดอร์
2. บอกได้ว่า HEAD คืออะไร และตอนนี้อยู่ที่ branch ไหน
3. สร้าง branch ด้วย `git branch` และสลับด้วย `git switch` หรือ `git checkout`
4. ทดลองโมเดลบน branch ใหม่โดยไม่กระทบ `main`

## ทฤษฎีที่ใช้ในแล็บนี้

![HEAD ชี้ main ส่วน branch แต่ละชื่อชี้ commit ของตัวเอง](images/lab1-theory.png)

| เรื่อง | หลักที่ต้องจำ | เจอในขั้น |
|---|---|---|
| commit | จุดบันทึกของทั้งโปรเจกต์ มีรหัส และจำ commit ก่อนหน้า (Parent) ยกเว้น commit แรก | 2, 3, 7 |
| branch | ชื่อที่ชี้ไปยัง commit หนึ่งตัว สร้างแล้วไม่ได้คัดลอกไฟล์ | 5 |
| HEAD | บอกว่าตอนนี้เราอยู่ที่ branch ไหน `git switch` และ `git checkout` คือการย้าย HEAD | 4, 6, 8 |
| commit ใหม่ | เลื่อนเฉพาะ branch ที่ HEAD ชี้อยู่ | 7 |

อ่านเพิ่มในสไลด์หน้า [2–7](../Week03_Git_Slides.html#2) ภาพข้างบนเป็นโปรเจกต์ตัวอย่างในสไลด์ ส่วนในแล็บคุณจะสร้างโปรเจกต์ของตัวเองตั้งแต่ commit แรก

## ภาพรวมของแล็บ

![ภาพรวม LAB 1 แบ่งเป็น 5 ส่วน: 1 เข้า devtools · 2 3 commit แรก · 3 รู้จัก HEAD · 4 ทดลองใน branch ใหม่ · 5 ตรวจว่า main ยังได้ 0.722](images/lab1-overview-v2.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 8 ขั้นให้ลงมือทำตาม คุณเล่นทั้งบทมินและก้องในหน้าต่าง SSH เดียว ทุก LAB ของสัปดาห์นี้ใช้โฟลเดอร์ `/workspace/wine-lab` เดียวกันต่อเนื่องไปจนจบ LAB 5

| ส่วนในภาพ | ทำอะไร | ทำในขั้น | สไลด์หน้า |
| --- | --- | --- | --- |
| 1 · เข้า devtools | ล็อกอินผ่าน SSH และตั้งชื่อผู้เขียนถ้ายังไม่เคยตั้ง | 1 | [9](../Week03_Git_Slides.html#9) |
| 2 · 3 commit แรก | สร้าง `wine-lab` อ่านข้อมูล ทำโมเดลให้ได้ 0.722 และเขียน README บันทึกเรื่องละ commit | 2–3 | [10](../Week03_Git_Slides.html#10) |
| 3 · รู้จัก HEAD | ดูว่าอยู่ที่ไหน สร้าง branch แล้วย้าย HEAD ไปหา | 4–6 | [11](../Week03_Git_Slides.html#11) |
| 4 · ทดลองใน branch ใหม่ | ปรับสเกลได้ 0.944 แล้วบันทึก 2 commit | 7 | [12](../Week03_Git_Slides.html#12) |
| 5 · ตรวจผล | กลับ `main` แล้วรันได้ 0.722 เท่าเดิม | 8 | [12–14](../Week03_Git_Slides.html#12) |

> รหัส commit ของคุณจะไม่ตรงกับคู่มือ ให้เทียบ**ข้อความ**และ**ลำดับ**แทน ในภาพกราฟเราตั้งชื่อโนดให้เรียกง่าย เช่น `1` `2` `3` คือ commit บน `main` และ `S1` `S2` คืองานปรับสเกลของมิน ชื่อเหล่านี้ตรงกับในสไลด์

<a id="setup"></a>

## 1. การเตรียมเครื่องสำหรับเรียน · ล็อกอินเข้า devtools

ใช้ container `devtools` ที่สร้างไว้ใน Week 01 เปิด **Windows PowerShell** แล้วพิมพ์

```powershell
ssh -p 2222 root@localhost
```

![หน้าต่าง PowerShell จริง พิมพ์ ssh -p 2222 root@localhost ใส่รหัสผ่าน แล้วเข้า /workspace ใน devtools](images/lab1-ssh.gif)

ใส่รหัสผ่าน `passwd` (พิมพ์แล้วไม่ขึ้นบนจอ) เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว ครั้งแรกถ้าขึ้น `Are you sure you want to continue connecting` ให้พิมพ์ `yes` ถ้าขึ้น `Connection refused` ให้พิมพ์ `docker start devtools` ใน PowerShell ก่อน คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

ถ้ายังไม่เคยตั้งชื่อผู้เขียนใน Week 02 ให้ตั้งก่อน

<!-- skip -->
```bash
git config --global user.name "Somchai Student"
git config --global user.email "student@example.com"
```

> ⚠️ ชื่อและอีเมลข้างบนเป็นตัวอย่าง ให้แก้เป็นของคุณก่อนกด Enter

## 2. สร้างโปรเจกต์ แล้วบันทึก commit แรก

ขั้นนี้มี 4 ช่วง ทำทีละช่วง ดูผลให้ตรงกับภาพก่อนไปช่วงถัดไป

> ⚠️ พิมพ์ `ls /workspace` ดูก่อน ถ้ามี `wine-lab` อยู่แล้ว ให้เปลี่ยนชื่อเก็บไว้ก่อนด้วย `mv /workspace/wine-lab /workspace/wine-lab-old`

**ก. สร้างโฟลเดอร์ แล้วเริ่มใช้ Git**

เข้า `/workspace` สร้างโฟลเดอร์ `wine-lab` เข้าไปข้างใน แล้วสั่ง `git init` ให้ Git เริ่มเก็บประวัติของโฟลเดอร์นี้

```bash
cd /workspace
mkdir wine-lab
cd wine-lab
git init -b main
```

![LAB 1 ขั้น 2ก สร้างโฟลเดอร์ แล้วเริ่มใช้ Git](images/lab1-02a.gif)

```text
$ git init -b main
Initialized empty Git repository in /workspace/wine-lab/.git/
```

`-b main` ตั้งชื่อ branch แรกว่า `main` (เอกสารเก่าเรียก `master` ซึ่งคือสิ่งเดียวกันคนละชื่อ) ตอนนี้โฟลเดอร์ยังว่าง และยังไม่มี commit

**ข. สร้างไฟล์แรก**

`load_data.py` อ่านข้อมูล Wine ที่มากับ scikit-learn แล้วบอกว่ามีกี่แถว กี่ feature คำสั่ง `cat > ชื่อไฟล์ <<'EOF'` เขียนทุกบรรทัดลงไฟล์จนถึงคำว่า `EOF`

```bash
cat > load_data.py <<'EOF'
from sklearn.datasets import load_wine

X, y = load_wine(return_X_y=True)
print("Rows:", len(X), " Features:", X.shape[1])
EOF
ls
```

![LAB 1 ขั้น 2ข สร้างไฟล์แรก](images/lab1-02b.gif)

```text
$ cat > load_data.py <<'EOF' ...
$ ls
load_data.py
```

**ค. รันก่อนบันทึก**

ตรวจว่าไฟล์ทำงานได้จริง ก่อนจะเก็บลงประวัติ

```bash
python load_data.py
```

![LAB 1 ขั้น 2ค รันก่อนบันทึก](images/lab1-02c.gif)

```text
$ python load_data.py
Rows: 178  Features: 13
```

ข้อมูลมี 178 แถว 13 feature

**ง. บันทึกเป็น commit ที่ 1**

ดูก่อนว่า Git เห็นไฟล์อะไร แล้วเลือกไฟล์ด้วย `git add` และบันทึกด้วย `git commit`

```bash
git status
git add load_data.py
git commit -m "Load wine data"
git log --oneline
```

![LAB 1 ขั้น 2ง บันทึกเป็น commit ที่ 1](images/lab1-02d.gif)

```text
$ git status
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	load_data.py

nothing added to commit but untracked files present (use "git add" to track)
$ git add load_data.py
$ git commit -m "Load wine data"
[main (root-commit) 1c940b2] Load wine data
 1 file changed, 4 insertions(+)
 create mode 100644 load_data.py
$ git log --oneline
1c940b2 (HEAD -> main) Load wine data
```

`Untracked files` แปลว่าไฟล์ที่ Git ยังไม่เคยเก็บ หลัง commit ประวัติมีหนึ่งบรรทัด คือ checkpoint แรกของโปรเจกต์

## 3. ทำงานต่อจนมี 3 commit

ประวัติที่มี commit เดียวยังไม่เห็นว่า `main` ทำอะไร ขั้นนี้มินทำงานต่ออีกสองเรื่อง บันทึกเรื่องละหนึ่ง commit แล้วดูว่าประวัติยาวขึ้นอย่างไร

**ก. สร้างไฟล์ของโมเดล**

`params.json` เก็บค่า `k` (จำนวนเพื่อนบ้านที่ KNN ใช้โหวต) ส่วน `train.py` อ่านค่า `k` ฝึกโมเดล แล้วพิมพ์ Accuracy

```bash
echo '{"k": 5}' > params.json
cat > train.py <<'EOF'
import json
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

k = json.load(open("params.json"))["k"]
X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y)

model = KNeighborsClassifier(n_neighbors=k)
model.fit(X_train, y_train)
print(f"k={k} Accuracy: {model.score(X_test, y_test):.3f}")
EOF
ls
```

![LAB 1 ขั้น 3ก สร้างไฟล์ของโมเดล](images/lab1-03a.gif)

```text
$ echo '{"k": 5}' > params.json
$ cat > train.py <<'EOF' ...
$ ls
load_data.py  params.json  train.py
```

**ข. ฝึกโมเดลแล้วดูคะแนน**

```bash
python train.py
```

![LAB 1 ขั้น 3ข ฝึกโมเดลแล้วดูคะแนน](images/lab1-03b.gif)

```text
$ python train.py
k=5 Accuracy: 0.722
```

ต้องได้ `0.722` เท่ากันทุกคน เพราะแบ่งข้อมูลทดสอบ 54 แถวแบบเดิมทุกครั้งด้วย `random_state=42`

**ค. บันทึกเป็น commit ที่ 2**

```bash
git add params.json train.py
git commit -m "Add KNN baseline"
git log --oneline
```

![LAB 1 ขั้น 3ค บันทึกเป็น commit ที่ 2](images/lab1-03c.gif)

```text
$ git add params.json train.py
$ git commit -m "Add KNN baseline"
[main dcda060] Add KNN baseline
 2 files changed, 14 insertions(+)
 create mode 100644 params.json
 create mode 100644 train.py
$ git log --oneline
dcda060 (HEAD -> main) Add KNN baseline
1c940b2 Load wine data
```

ประวัติมีสองบรรทัด ตัวใหม่อยู่บนสุด และคำว่า `main` ย้ายขึ้นมาอยู่ที่ตัวใหม่เอง

**ง. เพิ่ม README แล้วบันทึกเป็น commit ที่ 3**

```bash
echo '# Wine KNN' > README.md
git add README.md
git commit -m "Add README"
git log --oneline
```

![LAB 1 ขั้น 3ง เพิ่ม README แล้วบันทึกเป็น commit ที่ 3](images/lab1-03d.gif)

```text
$ echo '# Wine KNN' > README.md
$ git add README.md
$ git commit -m "Add README"
[main c1a07d4] Add README
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
$ git log --oneline
c1a07d4 (HEAD -> main) Add README
dcda060 Add KNN baseline
1c940b2 Load wine data
```

![main มี 3 commit เรียงจาก 1 ไป 3 และ main ชี้ตัวล่าสุด](images/lab1-03-graph.png)

| โนดในภาพ | commit | สิ่งที่เพิ่ม |
|---|---|---|
| 1 | `Load wine data` | `load_data.py` |
| 2 | `Add KNN baseline` | `params.json` และ `train.py` ได้ 0.722 |
| 3 | `Add README` | `README.md` |

**ตรวจผล** `git log --oneline` ต้องมี 3 บรรทัด อ่านจากล่างขึ้นบนคือลำดับที่ทำ ทุกครั้งที่ commit ชื่อ `main` เลื่อนไปที่ตัวล่าสุดเสมอ สามโนดนี้คือโนด 1–3 ในสไลด์หน้า 2–3

## 4. HEAD คืออะไร

**HEAD** คือเครื่องหมายบอกว่า “ตอนนี้เรากำลังทำงานอยู่ที่ไหน”

![ลูกศร HEAD ชี้ที่ป้าย main ซึ่งติดอยู่บน commit](images/lab1-head.png)

**ก. ถามว่าเราอยู่ branch ไหน**

```bash
git branch
```

![LAB 1 ขั้น 4ก ถามว่าเราอยู่ branch ไหน](images/lab1-04a.gif)

```text
$ git branch
* main
```

เครื่องหมาย `*` อยู่หน้า branch ที่กำลังใช้ ตอนนี้มี `main` อันเดียว

**ข. ดูว่า HEAD ชี้ที่ไหน**

```bash
git log --oneline
```

![LAB 1 ขั้น 4ข ดูว่า HEAD ชี้ที่ไหน](images/lab1-04b.gif)

```text
$ git log --oneline
c1a07d4 (HEAD -> main) Add README
dcda060 Add KNN baseline
1c940b2 Load wine data
```

ดูในวงเล็บของบรรทัดบนสุด `HEAD -> main` อ่านว่า HEAD ชี้ที่ `main` และวงเล็บอยู่ที่บรรทัด `Add README` แปลว่า `main` ชี้ที่ commit ที่ 3

## 5. สร้าง branch ใหม่ด้วย git branch

มินจะลองปรับสเกลข้อมูล จึงสร้าง branch ชื่อ `add-scaling` ไว้ทดลอง

**ก. สร้าง แล้วดูรายชื่อ**

```bash
git branch add-scaling
git branch
```

![LAB 1 ขั้น 5ก สร้าง แล้วดูรายชื่อ](images/lab1-05a.gif)

```text
$ git branch add-scaling
$ git branch
  add-scaling
* main
```

`git branch add-scaling` สำเร็จแล้วไม่พิมพ์อะไร ส่วน `*` ยังอยู่หน้า `main` แปลว่า**สร้างแล้ว แต่ยังไม่ได้ย้ายไป**

**ข. ดูว่า branch ใหม่อยู่ตรงไหนของประวัติ**

```bash
git log --oneline
```

![LAB 1 ขั้น 5ข ดูว่า branch ใหม่อยู่ตรงไหนของประวัติ](images/lab1-05b.gif)

```text
$ git log --oneline
c1a07d4 (HEAD -> main, add-scaling) Add README
dcda060 Add KNN baseline
1c940b2 Load wine data
```

บรรทัดบนสุดมีชื่อ `add-scaling` เพิ่มเข้ามาในวงเล็บ อ่านทีละส่วนได้แบบนี้

| ส่วนของบรรทัดบนสุด | ความหมาย |
|---|---|
| `c1a07d4` | รหัสของ commit นี้ |
| `HEAD -> main` | HEAD ชี้ `main` แปลว่าตอนนี้เราอยู่ที่ `main` |
| `add-scaling` | อีก branch หนึ่งที่ชี้ commit เดียวกัน ไม่มี `HEAD ->` นำหน้า แปลว่าเราไม่ได้อยู่ที่นี่ |
| `Add README` | ข้อความของ commit |

ในวงเล็บคือ**ชื่อทั้งหมดที่ชี้มาที่ commit นี้** คั่นด้วยจุลภาค ส่วนสองบรรทัดล่างไม่มีวงเล็บ เพราะไม่มีชื่อไหนชี้ไปตรง ๆ ประวัติยังมี 3 บรรทัดเท่าเดิม การสร้าง branch จึงไม่ได้เพิ่ม commit

**ค. เทียบว่าแต่ละ branch ชี้ commit ไหน**

`-v` บอกให้ `git branch` แสดงรหัสและข้อความของ commit ที่แต่ละ branch ชี้อยู่ด้วย

```bash
git branch -v
```

![LAB 1 ขั้น 5ค เทียบว่าแต่ละ branch ชี้ commit ไหน](images/lab1-05c.gif)

```text
$ git branch -v
  add-scaling c1a07d4 Add README
* main        c1a07d4 Add README
```

สองบรรทัดมีรหัสเดียวกัน branch จึงเป็นแค่**ป้ายที่ชี้ไปยัง commit** Git ไม่ได้คัดลอกไฟล์ให้อีกชุด

![git branch add-scaling สร้าง branch ใหม่ที่ commit 3 HEAD ยังอยู่ที่ main](images/lab1-05-graph-v2.png)

## 6. สลับไป branch ใหม่ด้วย git switch

**ก. ย้าย HEAD**

```bash
git switch add-scaling
```

![LAB 1 ขั้น 6ก ย้าย HEAD](images/lab1-06a.gif)

```text
$ git switch add-scaling
Switched to branch 'add-scaling'
```

**ข. ตรวจว่าย้ายแล้วจริง**

```bash
git branch
git log --oneline
```

![LAB 1 ขั้น 6ข ตรวจว่าย้ายแล้วจริง](images/lab1-06b.gif)

```text
$ git branch
* add-scaling
  main
$ git log --oneline
c1a07d4 (HEAD -> add-scaling, main) Add README
dcda060 Add KNN baseline
1c940b2 Load wine data
```

![git switch add-scaling ย้าย HEAD จาก main ไป add-scaling](images/lab1-06-graph-v2.png)

เทียบกับขั้น 5ข ในวงเล็บเปลี่ยนจาก `HEAD -> main, add-scaling` เป็น `HEAD -> add-scaling, main` สิ่งที่ย้ายคือ **HEAD** เท่านั้น commit และไฟล์ยังเหมือนเดิม เพราะสอง branch ยังชี้ commit เดียวกัน

## 7. ทดลองบน add-scaling แล้วบันทึก 2 commit

ข้อมูลไวน์แต่ละคอลัมน์มีช่วงตัวเลขต่างกันมาก เช่น `proline` มีค่าหลักร้อยถึงพัน ส่วน `hue` มีค่าราว 1 KNN วัดระยะทางจึงถูกคอลัมน์ตัวเลขใหญ่ครอบงำ มินใส่ `StandardScaler` เพื่อปรับทุกคอลัมน์ให้อยู่ในช่วงใกล้กันก่อน

**ก. แก้ train.py แล้วดูว่าเปลี่ยนไปกี่บรรทัด**

```bash
cat > train.py <<'EOF'
import json
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

k = json.load(open("params.json"))["k"]
X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y)

model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k))
model.fit(X_train, y_train)
print(f"k={k} Accuracy: {model.score(X_test, y_test):.3f}")
EOF
git diff --stat
```

![LAB 1 ขั้น 7ก แก้ train.py แล้วดูว่าเปลี่ยนไปกี่บรรทัด](images/lab1-07a.gif)

```text
$ cat > train.py <<'EOF' ...
$ git diff --stat
 train.py | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
```

เพิ่ม 3 บรรทัด ลบ 1 บรรทัด คือสองบรรทัดที่ `import` และบรรทัด `model =`

**ข. ฝึกแล้วเทียบคะแนน**

```bash
python train.py
```

![LAB 1 ขั้น 7ข ฝึกแล้วเทียบคะแนน](images/lab1-07b.gif)

```text
$ python train.py
k=5 Accuracy: 0.944
```

ได้ `0.944` ดีกว่าเดิมที่ได้ `0.722`

**ค. บันทึกผลที่ดีขึ้น**

```bash
git add train.py
git commit -m "Scale features"
```

![LAB 1 ขั้น 7ค บันทึกผลที่ดีขึ้น](images/lab1-07c.gif)

```text
$ git add train.py
$ git commit -m "Scale features"
[add-scaling 609d509] Scale features
 1 file changed, 3 insertions(+), 1 deletion(-)
```

ในวงเล็บขึ้นต้นด้วย `add-scaling` แปลว่า commit นี้เข้า branch ของมิน ไม่ใช่ `main`

**ง. จดวิธีลง README แล้วบันทึกอีกครั้ง**

`>>` เขียนต่อท้ายไฟล์ ของเดิมไม่หาย (ถ้าใช้ `>` ตัวเดียวจะเขียนทับทั้งไฟล์)

```bash
echo 'Features are scaled before KNN' >> README.md
cat README.md
git add README.md
git commit -m "Explain scaling"
```

![LAB 1 ขั้น 7ง จดวิธีลง README แล้วบันทึกอีกครั้ง](images/lab1-07d.gif)

```text
$ echo 'Features are scaled before KNN' >> README.md
$ cat README.md
# Wine KNN
Features are scaled before KNN
$ git add README.md
$ git commit -m "Explain scaling"
[add-scaling 1e4d36b] Explain scaling
 1 file changed, 1 insertion(+)
```

**จ. ดูประวัติของ branch นี้**

```bash
git log --oneline
```

![LAB 1 ขั้น 7จ ดูประวัติของ branch นี้](images/lab1-07e.gif)

```text
$ git log --oneline
1e4d36b (HEAD -> add-scaling) Explain scaling
609d509 Scale features
c1a07d4 (main) Add README
dcda060 Add KNN baseline
1c940b2 Load wine data
```

![add-scaling มี S1 และ S2 ต่อจาก 3 ส่วน main อยู่ที่เดิม](images/lab1-07-graph-v2.png)

**ตรวจผล** มี 5 บรรทัด `add-scaling` เลื่อนตามไปที่ตัวล่าสุด ส่วน `main` ยังอยู่ที่ `Add README` กฎที่ต้องจำคือ **commit ใหม่จะเลื่อนเฉพาะ branch ที่ HEAD ชี้อยู่**

## 8. กลับไป main ด้วย git checkout

ก้องถามว่างานของตัวเองยังใช้ได้ไหม มินสลับกลับไปดู คราวนี้ใช้ `git checkout` ซึ่งเป็นคำสั่งรุ่นเก่าที่ยังพบบ่อย

**ก. ย้ายกลับ แล้วดู README**

```bash
git checkout main
cat README.md
```

![LAB 1 ขั้น 8ก ย้ายกลับ แล้วดู README](images/lab1-08a.gif)

```text
$ git checkout main
Switched to branch 'main'
$ cat README.md
# Wine KNN
```

เหลือบรรทัดเดียว เพราะบรรทัดที่สองอยู่บน `add-scaling`

**ข. รันโมเดลของก้อง**

```bash
python train.py
```

![LAB 1 ขั้น 8ข รันโมเดลของก้อง](images/lab1-08b.gif)

```text
$ python train.py
k=5 Accuracy: 0.722
```

ได้ `0.722` เท่าเดิม เมื่อสลับ branch Git เปลี่ยนไฟล์ในโฟลเดอร์ให้ตรงกับ commit ที่ branch นั้นชี้อยู่

**ค. ดูประวัติจาก main**

```bash
git log --oneline
```

![LAB 1 ขั้น 8ค ดูประวัติจาก main](images/lab1-08c.gif)

```text
$ git log --oneline
c1a07d4 (HEAD -> main) Add README
dcda060 Add KNN baseline
1c940b2 Load wine data
```

เห็นแค่ 3 commit เพราะ `git log` ไล่ย้อนจาก HEAD

**ง. ดูทุก branch**

```bash
git log --oneline --all
```

![LAB 1 ขั้น 8ง ดูทุก branch](images/lab1-08d.gif)

```text
$ git log --oneline --all
1e4d36b (add-scaling) Explain scaling
609d509 Scale features
c1a07d4 (HEAD -> main) Add README
dcda060 Add KNN baseline
1c940b2 Load wine data
```

![git checkout main ย้าย HEAD กลับมาที่ main ไฟล์กลับเป็นรุ่นที่ได้ 0.722](images/lab1-08-graph-v2.png)

**ตรวจผล** งานของมินไม่ได้หาย `--all` แสดงครบ 5 commit

<a id="compare"></a>

### git branch, git switch, git checkout ต่างกันตรงไหน

| อยากทำอะไร | แบบที่แนะนำ | แบบเก่าที่ให้ผลเหมือนกัน | HEAD ย้ายไหม |
|---|---|---|---|
| ดูรายชื่อ branch | `git branch` | – | ไม่ย้าย |
| สร้างอย่างเดียว | `git branch ชื่อ` | – | ไม่ย้าย |
| สลับไป branch ที่มีอยู่ | `git switch ชื่อ` | `git checkout ชื่อ` | ย้าย |
| สร้างแล้วสลับทันที | `git switch -c ชื่อ` | `git checkout -b ชื่อ` | ย้าย |

`git checkout` ทำได้หลายอย่าง รวมถึงคืนไฟล์เป็นรุ่นเก่า จึงสับสนง่าย Git เพิ่ม `git switch` มาเพื่อเรื่อง branch โดยเฉพาะ ในวิชานี้ใช้ `git switch` เป็นหลัก

## ลองทายก่อนรัน

ทายคำตอบก่อน แล้วพิมพ์คำสั่งเพื่อตรวจ

**ข้อ 1** ตอนนี้อยู่บน `main` ถ้าพิมพ์ `git checkout add-scaling` แล้ว HEAD จะชี้ที่ไหน และ `train.py` จะได้กี่คะแนน

<details><summary>ดูเฉลย</summary>

```bash
cd /workspace/wine-lab
git checkout add-scaling
git branch
python train.py
```

```text
$ git checkout add-scaling
Switched to branch 'add-scaling'
$ git branch
* add-scaling
  main
$ python train.py
k=5 Accuracy: 0.944
```

เครื่องหมาย `*` อยู่หน้า `add-scaling` แปลว่า HEAD ย้ายไปแล้ว ไฟล์จึงเป็นรุ่นที่ปรับสเกลแล้ว

</details>

**ข้อ 2** จะกลับไปใช้โมเดลของก้องที่ได้ 0.722 ต้องใช้คำสั่งอะไร

<details><summary>ดูเฉลย</summary>

```bash
git switch main
git branch
python train.py
```

```text
$ git switch main
Switched to branch 'main'
$ git branch
  add-scaling
* main
$ python train.py
k=5 Accuracy: 0.722
```

`git switch main` และ `git checkout main` ให้ผลเหมือนกัน

</details>

**ข้อ 3** ไปที่ commit `Scale features` (S1) ด้วย**รหัส** โดยไม่ใช้ชื่อ branch แล้วกลับมาที่ `main` ให้ดูรหัสของคุณเองจาก `git log --oneline --all` ก่อน

<details><summary>ดูเฉลย</summary>

> ⚠️ เปลี่ยน `609d509` เป็นรหัสของคุณ

```bash
git log --oneline --all
git switch --detach 609d509
git branch
python train.py
cat README.md
git switch main
```

```text
$ git log --oneline --all
1e4d36b (add-scaling) Explain scaling
609d509 Scale features
c1a07d4 (HEAD -> main) Add README
dcda060 Add KNN baseline
1c940b2 Load wine data
$ git switch --detach 609d509
HEAD is now at 609d509 Scale features
$ git branch
* (HEAD detached at 609d509)
  add-scaling
  main
$ python train.py
k=5 Accuracy: 0.944
$ cat README.md
# Wine KNN
$ git switch main
Previous HEAD position was 609d509 Scale features
Switched to branch 'main'
```

HEAD ชี้ commit โดยตรง เรียกว่า **detached HEAD** ใช้ดูและรันของเก่าได้ ไม่ใช่ error ถ้าอยาก commit ต่อจากจุดนั้นให้สร้าง branch ก่อนด้วย `git switch -c ชื่อใหม่` ทำข้อนี้ให้จบเพื่อกลับมาอยู่บน `main` ก่อนเริ่ม LAB 2

</details>

## สรุป

- **branch** = ป้ายที่ชี้ไปยัง commit · **HEAD** = ป้ายที่บอกว่าเราอยู่ branch ไหน
- `git branch` สร้างแต่ไม่ย้าย · `git switch` ย้าย HEAD
- ตอนจบ LAB 1 คุณอยู่บน `main` (0.722) และมี `add-scaling` (0.944) รอไว้ ห้ามลบโฟลเดอร์นี้ LAB 2 จะทำต่อ

[LAB 2 · เปลี่ยนชื่อและลบ branch →](../01_LAB2/README.md)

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
| commit | จุดบันทึกของทั้งโปรเจกต์ มีรหัส และจำ commit ก่อนหน้า (Parent) ยกเว้น commit แรก | 3, 7 |
| branch | ชื่อที่ชี้ไปยัง commit หนึ่งตัว สร้างแล้วไม่ได้คัดลอกไฟล์ | 5 |
| HEAD | บอกว่าตอนนี้เราอยู่ที่ branch ไหน `git switch` และ `git checkout` คือการย้าย HEAD | 4, 6, 8 |
| commit ใหม่ | เลื่อนเฉพาะ branch ที่ HEAD ชี้อยู่ | 7 |

อ่านเพิ่มในสไลด์หน้า [2–7](../Week03_Git_Slides.html#2) ภาพข้างบนเป็นโปรเจกต์ตัวอย่างในสไลด์ ส่วนในแล็บคุณจะสร้างโปรเจกต์ของตัวเองตั้งแต่ commit แรก

## ภาพรวมของแล็บ

![ภาพรวม LAB 1 แบ่งเป็น 5 ส่วน: 1 เข้า devtools · 2 commit แรก · 3 รู้จัก HEAD · 4 ทดลองใน branch ใหม่ · 5 ตรวจว่า main ยังได้ 0.722](images/lab1-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 8 ขั้นให้ลงมือทำตาม คุณเล่นทั้งบทมินและก้องในหน้าต่าง SSH เดียว ทุก LAB ของสัปดาห์นี้ใช้โฟลเดอร์ `/workspace/wine-lab` เดียวกันต่อเนื่องไปจนจบ LAB 5

| ส่วนในภาพ | ทำอะไร | ทำในขั้น | สไลด์หน้า |
| --- | --- | --- | --- |
| 1 · เข้า devtools | ล็อกอินผ่าน SSH และตั้งชื่อผู้เขียนถ้ายังไม่เคยตั้ง | 1 | [9](../Week03_Git_Slides.html#9) |
| 2 · commit แรก | สร้าง `wine-lab` รันโมเดลให้ได้ 0.722 แล้วบันทึก | 2–3 | [10](../Week03_Git_Slides.html#10) |
| 3 · รู้จัก HEAD | ดูว่าอยู่ที่ไหน สร้าง branch แล้วย้าย HEAD ไปหา | 4–6 | [11](../Week03_Git_Slides.html#11) |
| 4 · ทดลองใน branch ใหม่ | ปรับสเกลแล้ว commit ได้ 0.944 | 7 | [12](../Week03_Git_Slides.html#12) |
| 5 · ตรวจผล | กลับ `main` แล้วรันได้ 0.722 เท่าเดิม | 8 | [12–14](../Week03_Git_Slides.html#12) |

> รหัส commit เช่น `4d1ec7f` ของคุณจะไม่ตรงกับคู่มือ ให้เทียบ**ข้อความ**และ**ลำดับ**แทน ในภาพกราฟเราตั้งชื่อโนดให้เรียกง่าย เช่น `1` คือ Add KNN baseline และ `S1` คือ Scale features before KNN ชื่อเหล่านี้ตรงกับในสไลด์

<a id="setup"></a>

## 1. การเตรียมเครื่องสำหรับเรียน · ล็อกอินเข้า devtools

ใช้ container `devtools` ที่สร้างไว้ใน Week 01 เปิด **Windows PowerShell** แล้วพิมพ์

```powershell
ssh -p 2222 root@localhost
```

![หน้าต่าง PowerShell จริง พิมพ์ ssh -p 2222 root@localhost ใส่รหัสผ่าน แล้วเข้า /workspace ใน devtools](images/lab1-ssh.gif)

ใส่รหัสผ่าน `passwd` (พิมพ์แล้วไม่ขึ้นบนจอ) เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว ครั้งแรกถ้าขึ้น `Are you sure you want to continue connecting` ให้พิมพ์ `yes` ถ้าขึ้น `Connection refused` ให้พิมพ์ `docker start devtools` ใน PowerShell ก่อน คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

ถ้ายังไม่เคยตั้งชื่อผู้เขียนใน Week 02 ให้ตั้งก่อน

```bash
git config --global user.name "Somchai Student"
git config --global user.email "student@example.com"
```

> ⚠️ ชื่อและอีเมลข้างบนเป็นตัวอย่าง ให้แก้เป็นของคุณก่อนกด Enter

## 2. สร้างโปรเจกต์ wine-lab

มินเริ่มจากโมเดล KNN ที่ง่ายที่สุด โปรเจกต์มีแค่สองไฟล์

| ไฟล์ | หน้าที่ |
|---|---|
| `params.json` | เก็บค่า `k` (จำนวนเพื่อนบ้านที่ KNN ใช้โหวต) |
| `train.py` | อ่านค่า `k` ฝึกโมเดลด้วยข้อมูล Wine ที่มากับ scikit-learn แล้วพิมพ์ Accuracy |

![สองไฟล์เริ่มต้นในโฟลเดอร์ wine-lab คือ params.json และ train.py](images/lab1-02-graph.png)

> ⚠️ พิมพ์ `ls /workspace` ดูก่อน ถ้ามี `wine-lab` อยู่แล้ว อย่าเพิ่งรันชุดนี้ เพราะจะเขียนทับไฟล์เดิม ให้เปลี่ยนชื่อเก็บไว้ก่อนด้วย `mv /workspace/wine-lab /workspace/wine-lab-old`

```bash
cd /workspace
mkdir wine-lab
cd wine-lab
git init -b main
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
python train.py
```

**ผลรันจริง**

![LAB 1 ขั้นที่ 2 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab1-02.gif)

```text
$ git init -b main
Initialized empty Git repository in /workspace/wine-lab/.git/
$ echo '{"k": 5}' > params.json
$ cat > train.py <<'EOF' ...
$ python train.py
k=5 Accuracy: 0.722
```

`git init -b main` สร้าง repository และตั้งชื่อ branch แรกว่า `main` (เอกสารเก่าหลายแห่งเรียก branch แรกว่า `master` ซึ่งคือสิ่งเดียวกันคนละชื่อ)

**ตรวจผล** บรรทัดสุดท้ายต้องได้ `k=5 Accuracy: 0.722` ข้อมูลมี 178 แถว แบ่งไว้ทดสอบ 54 แถวแบบเดิมทุกครั้งเพราะกำหนด `random_state=42` ทุกคนจึงได้คะแนนเท่ากัน

## 3. บันทึก commit แรกบน main

```bash
git add params.json train.py
git commit -m "Add KNN baseline"
git log --oneline
```

**ผลรันจริง**

![LAB 1 ขั้นที่ 3 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab1-03.gif)

```text
$ git add params.json train.py
$ git commit -m "Add KNN baseline"
[main (root-commit) 4d1ec7f] Add KNN baseline
 2 files changed, 14 insertions(+)
 create mode 100644 params.json
 create mode 100644 train.py
$ git log --oneline
4d1ec7f (HEAD -> main) Add KNN baseline
```

ในวงเล็บเขียนว่า `HEAD -> main` อ่านว่า **HEAD ชี้ที่ main และ main ชี้ที่ commit นี้** ขั้นต่อไปจะดูว่าสองคำนี้คืออะไร

## 4. HEAD คืออะไร

**HEAD** คือเครื่องหมายบอกว่า “ตอนนี้เรากำลังทำงานอยู่ที่ไหน” Git เก็บไว้ในไฟล์เล็ก ๆ ชื่อ `.git/HEAD`

![ลูกศร HEAD ชี้ที่ป้าย main ซึ่งติดอยู่บน commit](images/lab1-head.png)

```bash
git branch
cat .git/HEAD
```

**ผลรันจริง**

![LAB 1 ขั้นที่ 4 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab1-04.gif)

```text
$ git branch
* main
$ cat .git/HEAD
ref: refs/heads/main
```

| คำสั่ง | บอกอะไร |
|---|---|
| `git branch` | รายชื่อ branch ทั้งหมด เครื่องหมาย `*` อยู่หน้า branch ที่กำลังใช้ |
| `cat .git/HEAD` | HEAD ชี้ไปที่ branch ไหน ตอนนี้คือ `main` |

## 5. สร้าง branch ใหม่ด้วย git branch

มินสร้าง branch ชื่อ `add-scaling`

```bash
git branch add-scaling
git branch
git log --oneline
cat .git/refs/heads/main
cat .git/refs/heads/add-scaling
```

**ผลรันจริง**

![LAB 1 ขั้นที่ 5 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab1-05.gif)

```text
$ git branch add-scaling
$ git branch
  add-scaling
* main
$ git log --oneline
4d1ec7f (HEAD -> main, add-scaling) Add KNN baseline
$ cat .git/refs/heads/main
4d1ec7ff40f8ce40101cbbb4ef0fde9cb3839dc2
$ cat .git/refs/heads/add-scaling
4d1ec7ff40f8ce40101cbbb4ef0fde9cb3839dc2
```

![git branch add-scaling สร้าง branch ใหม่ที่ commit เดิม HEAD ยังอยู่ที่ main](images/lab1-05-graph.png)

สังเกต 3 เรื่อง

- `git branch add-scaling` สำเร็จแล้วไม่พิมพ์อะไร ต้องใช้ `git branch` ดูเอง
- `*` ยังอยู่หน้า `main` แปลว่า **สร้างแล้ว แต่ยังไม่ได้ย้ายไป**
- สองไฟล์ใน `.git/refs/heads/` เก็บรหัส commit เดียวกัน branch จึงเป็นแค่**ป้ายที่ชี้ไปยัง commit** Git ไม่ได้คัดลอกไฟล์ให้อีกชุด

## 6. สลับไป branch ใหม่ด้วย git switch

```bash
git switch add-scaling
git branch
cat .git/HEAD
```

**ผลรันจริง**

![LAB 1 ขั้นที่ 6 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab1-06.gif)

```text
$ git switch add-scaling
Switched to branch 'add-scaling'
$ git branch
* add-scaling
  main
$ cat .git/HEAD
ref: refs/heads/add-scaling
```

![git switch add-scaling ย้าย HEAD จาก main ไป add-scaling](images/lab1-06-graph.png)

สิ่งที่ย้ายคือ **HEAD** เท่านั้น commit และไฟล์ยังเหมือนเดิม เพราะสอง branch ยังชี้ commit เดียวกัน

## 7. ทดลองปรับสเกลแล้ว commit บน add-scaling

ข้อมูลไวน์แต่ละคอลัมน์มีช่วงตัวเลขต่างกันมาก เช่น `proline` มีค่าหลักร้อยถึงพัน ส่วน `hue` มีค่าราว 1 KNN วัดระยะทางจึงถูกคอลัมน์ตัวเลขใหญ่ครอบงำ มินใส่ `StandardScaler` เพื่อปรับทุกคอลัมน์ให้อยู่ในช่วงใกล้กันก่อน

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
python train.py
git add train.py
git commit -m "Scale features before KNN"
git log --oneline
```

**ผลรันจริง**

![LAB 1 ขั้นที่ 7 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab1-07.gif)

```text
$ cat > train.py <<'EOF' ...
$ git diff --stat
 train.py | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
$ python train.py
k=5 Accuracy: 0.944
$ git add train.py
$ git commit -m "Scale features before KNN"
[add-scaling 58994a7] Scale features before KNN
 1 file changed, 3 insertions(+), 1 deletion(-)
$ git log --oneline
58994a7 (HEAD -> add-scaling) Scale features before KNN
4d1ec7f (main) Add KNN baseline
```

![ได้ commit S1 ต่อจาก 1 ชื่อ add-scaling เลื่อนตามไป ส่วน main อยู่ที่เดิม](images/lab1-07-graph.png)

**ตรวจผล** ได้ `0.944` และใน `git log` ป้าย `add-scaling` อยู่ที่ commit ใหม่ ส่วน `main` ยังอยู่ที่ commit เดิม กฎที่ต้องจำคือ **commit ใหม่จะเลื่อนเฉพาะ branch ที่ HEAD ชี้อยู่**

## 8. กลับไป main ด้วย git checkout

ก้องถามว่างานของตัวเองยังใช้ได้ไหม มินสลับกลับไปดู คราวนี้ใช้ `git checkout` ซึ่งเป็นคำสั่งรุ่นเก่าที่ยังพบบ่อย

```bash
git checkout main
python train.py
git log --oneline
git log --oneline --all
```

**ผลรันจริง**

![LAB 1 ขั้นที่ 8 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab1-08.gif)

```text
$ git checkout main
Switched to branch 'main'
$ python train.py
k=5 Accuracy: 0.722
$ git log --oneline
4d1ec7f (HEAD -> main) Add KNN baseline
$ git log --oneline --all
58994a7 (add-scaling) Scale features before KNN
4d1ec7f (HEAD -> main) Add KNN baseline
```

![git checkout main ย้าย HEAD กลับมาที่ main ไฟล์กลับเป็นรุ่นที่ได้ 0.722](images/lab1-08-graph.png)

**ตรวจผล** ได้ `0.722` เท่าเดิม เมื่อสลับ branch Git เปลี่ยนไฟล์ในโฟลเดอร์ให้ตรงกับ commit ที่ branch นั้นชี้อยู่ งานทดลองของมินไม่ได้หาย ดูได้ด้วย `git log --oneline --all` ส่วน `git log` ที่ไม่ใส่ `--all` แสดงเฉพาะประวัติที่ย้อนจาก HEAD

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
cat .git/HEAD
python train.py
```

```text
$ git checkout add-scaling
Switched to branch 'add-scaling'
$ cat .git/HEAD
ref: refs/heads/add-scaling
$ python train.py
k=5 Accuracy: 0.944
```

HEAD ย้ายไป `add-scaling` ไฟล์จึงเป็นรุ่นที่ปรับสเกลแล้ว

</details>

**ข้อ 2** จะกลับไปใช้โมเดลของก้องที่ได้ 0.722 ต้องใช้คำสั่งอะไร

<details><summary>ดูเฉลย</summary>

```bash
git switch main
cat .git/HEAD
python train.py
```

```text
$ git switch main
Switched to branch 'main'
$ cat .git/HEAD
ref: refs/heads/main
$ python train.py
k=5 Accuracy: 0.722
```

`git switch main` และ `git checkout main` ให้ผลเหมือนกัน

</details>

**ข้อ 3** ไปที่ commit `Scale features before KNN` ด้วย**รหัส** โดยไม่ใช้ชื่อ branch แล้วกลับมาที่ `main` ให้ดูรหัสของคุณเองจาก `git log --oneline --all` ก่อน

<details><summary>ดูเฉลย</summary>

> ⚠️ เปลี่ยน `58994a7` เป็นรหัสของคุณ

```bash
git log --oneline --all
git switch --detach 58994a7
git branch
python train.py
git switch main
python train.py
```

```text
$ git log --oneline --all
58994a7 (add-scaling) Scale features before KNN
4d1ec7f (HEAD -> main) Add KNN baseline
$ git switch --detach 58994a7
HEAD is now at 58994a7 Scale features before KNN
$ git branch
* (HEAD detached at 58994a7)
  add-scaling
  main
$ python train.py
k=5 Accuracy: 0.944
$ git switch main
Previous HEAD position was 58994a7 Scale features before KNN
Switched to branch 'main'
$ python train.py
k=5 Accuracy: 0.722
```

HEAD ชี้ commit โดยตรง เรียกว่า **detached HEAD** ใช้ดูและรันของเก่าได้ ไม่ใช่ error ถ้าอยาก commit ต่อจากจุดนั้นให้สร้าง branch ก่อนด้วย `git switch -c ชื่อใหม่` ทำข้อนี้ให้จบเพื่อกลับมาอยู่บน `main` ก่อนเริ่ม LAB 2

</details>

## สรุป

- **branch** = ป้ายที่ชี้ไปยัง commit · **HEAD** = ป้ายที่บอกว่าเราอยู่ branch ไหน
- `git branch` สร้างแต่ไม่ย้าย · `git switch` ย้าย HEAD
- ตอนจบ LAB 1 คุณอยู่บน `main` (0.722) และมี `add-scaling` (0.944) รอไว้ ห้ามลบโฟลเดอร์นี้ LAB 2 จะทำต่อ

[LAB 2 · เปลี่ยนชื่อและลบ branch →](../01_LAB2/README.md)

# LAB 3 · รวมงานด้วย git merge สองแบบ

[← LAB 2](../01_LAB2/README.md) · [Week 03](../README.md) · [LAB 4 →](../03_LAB4/README.md)

## วัตถุประสงค์

การทดลองของมินบน `add-scaling` ได้ 0.944 ดีกว่า `main` ที่ได้ 0.722 ถึงเวลารวมเข้า `main` ด้วย `git merge` หลังจากนั้นมินกับก้องจะทำงานพร้อมกันคนละไฟล์ เพื่อดูว่า Git รวมงานที่แยกกันอย่างไร

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. รวม branch ด้วย `git merge` โดยยืนอยู่ที่ branch ปลายทาง
2. บอกได้ว่าเมื่อไรเกิด **fast-forward** และเมื่อไร Git สร้าง **merge commit**
3. อ่านกราฟจาก `git log --oneline --graph --all`
4. รันโมเดลซ้ำหลัง merge ก่อนลบ branch

## ทฤษฎีที่ใช้ในแล็บนี้

![เทียบ fast-forward กับ merge commit จากรูปกราฟก่อนและหลัง merge](images/lab3-theory.png)

`git merge` ให้ HEAD อยู่ที่ branch **ปลายทาง** แล้วดึงงานจากอีก branch เข้ามา ชื่อที่ขยับคือปลายทาง ผลมีสองแบบ ขึ้นกับว่าปลายทางมี commit ใหม่หลังจุดที่แยกกันหรือยัง

| แบบ | เกิดเมื่อ | ผล | เจอในขั้น |
|---|---|---|---|
| Fast-forward | `main` ไม่มี commit ใหม่ตั้งแต่แยก branch | `main` เลื่อนไปข้างหน้า ไม่มี commit เพิ่ม | 2 |
| Merge commit | ทั้งสอง branch มี commit ใหม่ของตัวเอง | Git สร้าง commit ใหม่ที่มี Parent สองตัว | 4–6 |

อ่านเพิ่มในสไลด์หน้า [21](../Week03_Git_Slides.html#21)

## ภาพรวมของแล็บ

![ภาพรวม LAB 3 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 Fast-forward · 3 ทำงานพร้อมกัน · 4 Merge commit · 5 ตรวจว่า main ได้ 0.944 แล้วลบ branch](images/lab3-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 7 ขั้นให้ลงมือทำตาม ทำต่อในโฟลเดอร์ `/workspace/wine-lab` จาก LAB 2

| ส่วนในภาพ | ทำอะไร | ทำในขั้น | สไลด์หน้า |
| --- | --- | --- | --- |
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วดูกราฟก่อน merge | เริ่มแล็บ, 1 | [22–23](../Week03_Git_Slides.html#22) |
| 2 · Fast-forward | รวม `add-scaling` เข้า `main` แล้วลบ branch | 2–3 | [23](../Week03_Git_Slides.html#23) |
| 3 · ทำงานพร้อมกัน | ก้องเพิ่ม `check_data.py` ส่วนมินเพิ่ม `README.md` | 4–5 | [24](../Week03_Git_Slides.html#24) |
| 4 · Merge commit | รวม `check-data` ได้ commit ที่มี Parent สองตัว | 6 | [25](../Week03_Git_Slides.html#25) |
| 5 · ตรวจผล | รันซ้ำว่า `main` มีครบ 4 ไฟล์และได้ 0.944 แล้วจึงลบ branch | 7 | [25–26](../Week03_Git_Slides.html#25) |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 2 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

![หน้าต่าง PowerShell จริง พิมพ์ ssh -p 2222 root@localhost ใส่รหัสผ่าน แล้วตรวจโฟลเดอร์ wine-lab ก่อนเริ่ม LAB 3](images/lab3-ssh.gif)

ใส่รหัสผ่าน `passwd` (พิมพ์แล้วไม่ขึ้นบนจอ) เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว ถ้าขึ้น `Connection refused` ให้พิมพ์ `docker start devtools` ใน PowerShell ก่อน คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

ในภาพเข้าโฟลเดอร์ `wine-lab` แล้วตรวจต่อด้วย `git status` และ `git branch` เครื่องของคุณต้องอยู่บน `main` (ถ้าไม่ใช่ ให้พิมพ์ `git switch main`) ขึ้น `working tree clean` และมี branch `main` กับ `add-scaling` เหมือนกัน

## 1. ตรวจจุดเริ่มต้น

```bash
cd /workspace/wine-lab
git status
git log --oneline --graph --all
python train.py
```

**ผลรันจริง**

![LAB 3 ขั้นที่ 1 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab3-01.gif)

```text
$ git status
On branch main
nothing to commit, working tree clean
$ git log --oneline --graph --all
* 58994a7 (add-scaling) Scale features before KNN
* 4d1ec7f (HEAD -> main) Add KNN baseline
$ python train.py
k=5 Accuracy: 0.722
```

`--graph` วาดเส้นประวัติ และ `--all` แสดงทุก branch ตอนนี้ `add-scaling` นำหน้า `main` อยู่หนึ่ง commit

**ตรวจผล** ต้องอยู่บน `main` ขึ้น `working tree clean` และได้ `0.722` ถ้าอยู่ branch อื่น ให้พิมพ์ `git switch main` ก่อนทำขั้นที่ 2 ถ้ายังมี `try-b` หรือ `try-c` จากโจทย์ฝึก ให้ลบก่อน

## 2. Merge แบบ fast-forward

ตามทฤษฎี ให้ HEAD **อยู่ที่ปลายทาง แล้วดึงงานเข้ามา** ปลายทางคือ `main` ซึ่งเราอยู่แล้ว

```bash
git merge add-scaling
git log --oneline --graph --all
python train.py
```

**ผลรันจริง**

![LAB 3 ขั้นที่ 2 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab3-02.gif)

```text
$ git merge add-scaling
Updating 4d1ec7f..58994a7
Fast-forward
 train.py | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
$ git log --oneline --graph --all
* 58994a7 (HEAD -> main, add-scaling) Scale features before KNN
* 4d1ec7f Add KNN baseline
$ python train.py
k=5 Accuracy: 0.944
```

![fast-forward: ชื่อ main เลื่อนจาก 1 ไป S1](images/lab3-02-graph.png)

**ตรวจผล** เห็นคำว่า `Fast-forward` และคะแนนบน `main` ขึ้นเป็น `0.944` ตั้งแต่มินแยก branch ไป `main` ไม่มี commit ใหม่เลย Git จึงแค่เลื่อนป้าย `main` ไปที่เดียวกับ `add-scaling`

## 3. ลบ branch ที่รวมแล้ว

```bash
git branch -d add-scaling
git branch
```

**ผลรันจริง**

![LAB 3 ขั้นที่ 3 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab3-03.gif)

```text
$ git branch -d add-scaling
Deleted branch add-scaling (was 58994a7).
$ git branch
* main
```

คราวนี้ `-d` ลบได้โดยไม่เตือน ต่างจาก LAB 2 เพราะงานอยู่ใน `main` ครบแล้ว

## 4. ก้องเพิ่มไฟล์ตรวจข้อมูลบน branch ใหม่

ก่อนฝึกโมเดลควรรู้ว่าข้อมูลมีกี่แถวและมีค่าว่างหรือไม่ ก้องเขียน `check_data.py` บน branch `check-data`

```bash
git switch -c check-data
cat > check_data.py <<'EOF'
from sklearn.datasets import load_wine

X, y = load_wine(return_X_y=True, as_frame=True)
print("Rows:", len(X), " Features:", X.shape[1])
print("Missing values:", X.isna().sum().sum())
EOF
python check_data.py
git add check_data.py
git commit -m "Add data check"
```

**ผลรันจริง**

![LAB 3 ขั้นที่ 4 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab3-04.gif)

```text
$ git switch -c check-data
Switched to a new branch 'check-data'
$ cat > check_data.py <<'EOF' ...
$ python check_data.py
Rows: 178  Features: 13
Missing values: 0
$ git add check_data.py
$ git commit -m "Add data check"
[check-data 39ecf67] Add data check
 1 file changed, 5 insertions(+)
 create mode 100644 check_data.py
```

## 5. ระหว่างนั้น มินบันทึกผลลง main

```bash
git switch main
ls
echo '# Wine KNN: accuracy 0.944 (k=5)' > README.md
git add README.md
git commit -m "Record result in README"
git log --oneline --graph --all
```

**ผลรันจริง**

![LAB 3 ขั้นที่ 5 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab3-05.gif)

```text
$ git switch main
Switched to branch 'main'
$ ls
params.json  train.py
$ echo '# Wine KNN: accuracy 0.944 (k=5)' > README.md
$ git add README.md
$ git commit -m "Record result in README"
[main 4faba0c] Record result in README
 1 file changed, 1 insertion(+)
 create mode 100644 README.md
$ git log --oneline --graph --all
* 4faba0c (HEAD -> main) Record result in README
| * 39ecf67 (check-data) Add data check
|/
* 58994a7 Scale features before KNN
* 4d1ec7f Add KNN baseline
```

![main มี commit 2 ส่วน check-data มี commit D1 เส้นประวัติแยกออกจากกัน](images/lab3-05-graph.png)

`ls` ไม่เห็น `check_data.py` เพราะไฟล์นั้นอยู่บน `check-data` ในกราฟ เส้นประวัติแยกเป็นสองทางแล้ว ทั้งสอง branch มีงานที่อีกฝั่งไม่มี

## 6. Merge แบบที่ Git สร้าง commit ให้

![มินส่ง README.md ก้องส่ง check_data.py รวมลงโฟลเดอร์ main](images/lab3-scene.png)

```bash
git merge --no-edit check-data
git log --oneline --graph --all
```

**ผลรันจริง**

![LAB 3 ขั้นที่ 6 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab3-06.gif)

```text
$ git merge --no-edit check-data
Merge made by the 'ort' strategy.
 check_data.py | 5 +++++
 1 file changed, 5 insertions(+)
 create mode 100644 check_data.py
$ git log --oneline --graph --all
*   64bef71 (HEAD -> main) Merge branch 'check-data'
|\
| * 39ecf67 (check-data) Add data check
* | 4faba0c Record result in README
|/
* 58994a7 Scale features before KNN
* 4d1ec7f Add KNN baseline
```

![merge commit M1 มี parent สองตัวคือ 2 และ D1](images/lab3-06-graph.png)

เลื่อนป้ายอย่างเดียวไม่พอแล้ว Git จึงสร้าง **merge commit** ที่มี Parent สองตัว และตั้งชื่อให้ว่า `Merge branch 'check-data'` งานรวมได้เองเพราะนับจากจุดแยก `Scale features before KNN` แต่ละไฟล์ถูกแก้แค่ฝั่งเดียว

> ถ้าไม่ใส่ `--no-edit` Git จะเปิดโปรแกรมแก้ข้อความให้ตรวจชื่อ commit ก่อน ถ้าเผลอเข้าไปในหน้าจอ `vi` ให้กด `Esc` พิมพ์ `:wq` แล้วกด Enter

## 7. ตรวจผลหลัง merge แล้วลบ branch

Git รวมไฟล์ให้ แต่ไม่ได้ตรวจว่าโค้ดยังทำงานถูกต้อง ต้องรันเองทุกครั้ง

```bash
ls
python check_data.py
python train.py
git branch -d check-data
git branch
```

**ผลรันจริง**

![LAB 3 ขั้นที่ 7 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab3-07.gif)

```text
$ ls
README.md  check_data.py  params.json  train.py
$ python check_data.py
Rows: 178  Features: 13
Missing values: 0
$ python train.py
k=5 Accuracy: 0.944
$ git branch -d check-data
Deleted branch check-data (was 39ecf67).
$ git branch
* main
```

**ตรวจผล** มีครบ 4 ไฟล์ ข้อมูล 178 แถวไม่มีค่าว่าง และโมเดลยังได้ `0.944`

## สรุป

- ยืนที่ `main` แล้วสั่ง `git merge ชื่อ-branch`
- `main` ไม่ขยับ → fast-forward · ขยับทั้งคู่ → merge commit
- merge เสร็จแล้วรันโมเดลซ้ำ แล้วจึงลบ branch ด้วย `-d`

[LAB 4 · แก้ conflict →](../03_LAB4/README.md)

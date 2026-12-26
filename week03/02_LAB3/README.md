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

เราไม่ต้องเลือกเอง ใช้ `git merge` เหมือนกันทั้งสองแบบ Git ดูจากกราฟแล้วเลือกให้ และงานของทั้งสองฝั่งอยู่ครบทั้งคู่

อ่านเพิ่มในสไลด์หน้า [23–25](../Week03_Git_Slides.html#23)

## ภาพรวมของแล็บ

![ภาพรวม LAB 3 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 Fast-forward · 3 ทำงานพร้อมกัน · 4 Merge commit · 5 ตรวจว่า main ได้ 0.944 แล้วลบ branch](images/lab3-overview-v2.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 7 ขั้นให้ลงมือทำตาม ทำต่อในโฟลเดอร์ `/workspace/wine-lab` จาก LAB 2

| ส่วนในภาพ | ทำอะไร | ทำในขั้น | สไลด์หน้า |
| --- | --- | --- | --- |
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วดูกราฟก่อน merge | เริ่มแล็บ, 1 | [26–27](../Week03_Git_Slides.html#26) |
| 2 · Fast-forward | รวม `add-scaling` เข้า `main` แล้วลบ branch | 2–3 | [27](../Week03_Git_Slides.html#27) |
| 3 · ทำงานพร้อมกัน | ก้องทำไฟล์ตรวจข้อมูล 2 commit ส่วนมินทำงานต่อบน `main` 2 commit | 4–5 | [28](../Week03_Git_Slides.html#28) |
| 4 · Merge commit | รวม `check-data` ได้ commit ที่มี Parent สองตัว | 6 | [29](../Week03_Git_Slides.html#29) |
| 5 · ตรวจผล | รันซ้ำว่า `main` มีครบ 6 ไฟล์และได้ 0.944 แล้วจึงลบ branch | 7 | [29–30](../Week03_Git_Slides.html#29) |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 2 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

![หน้าต่าง PowerShell จริง พิมพ์ ssh -p 2222 root@localhost ใส่รหัสผ่าน แล้วตรวจโฟลเดอร์ wine-lab ก่อนเริ่ม LAB 3](images/lab3-ssh.gif)

ใส่รหัสผ่าน `passwd` (พิมพ์แล้วไม่ขึ้นบนจอ) เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว ถ้าขึ้น `Connection refused` ให้พิมพ์ `docker start devtools` ใน PowerShell ก่อน คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

ในภาพเข้าโฟลเดอร์ `wine-lab` แล้วตรวจต่อด้วย `git status` และ `git branch` เครื่องของคุณต้องอยู่บน `main` (ถ้าไม่ใช่ ให้พิมพ์ `git switch main`) ขึ้น `working tree clean` และมี branch `main` กับ `add-scaling` เหมือนกัน

## 1. ตรวจจุดเริ่มต้น

**ก. เข้าโฟลเดอร์ แล้วดูสถานะ**

```bash
cd /workspace/wine-lab
git status
```

![LAB 3 ขั้น 1ก เข้าโฟลเดอร์ แล้วดูสถานะ](images/lab3-01a.gif)

```text
$ git status
On branch main
nothing to commit, working tree clean
```

ต้องอยู่บน `main` และขึ้น `working tree clean` แปลว่าไม่มีงานค้างที่ยังไม่ commit

**ข. ดูกราฟของทุก branch**

`--graph` วาดเส้นประวัติ และ `--all` แสดงทุก branch

```bash
git log --oneline --graph --all
```

![LAB 3 ขั้น 1ข ดูกราฟของทุก branch](images/lab3-01b.gif)

```text
$ git log --oneline --graph --all
* 1e4d36b (add-scaling) Explain scaling
* 609d509 Scale features
* c1a07d4 (HEAD -> main) Add README
* dcda060 Add KNN baseline
* 1c940b2 Load wine data
```

`add-scaling` นำหน้า `main` อยู่ 2 commit คือ `Scale features` และ `Explain scaling` ส่วน `main` อยู่ที่ `Add README` และกราฟยังเป็นเส้นเดียว

**ค. รันโมเดลบน main**

```bash
python train.py
```

![LAB 3 ขั้น 1ค รันโมเดลบน main](images/lab3-01c.gif)

```text
$ python train.py
k=5 Accuracy: 0.722
```

`main` ยังเป็นโมเดลที่ไม่ได้ปรับสเกล จึงได้ `0.722`

**ตรวจผล** ต้องอยู่บน `main` ขึ้น `working tree clean` และได้ `0.722` ถ้าอยู่ branch อื่น ให้พิมพ์ `git switch main` ก่อนทำขั้นที่ 2 ถ้ายังมี `try-b` หรือ `try-c` จากโจทย์ฝึก ให้ลบก่อน

## 2. Merge แบบ fast-forward

**ก. ดึงงานจาก add-scaling เข้า main**

ตามทฤษฎี ให้ HEAD **อยู่ที่ปลายทาง แล้วดึงงานเข้ามา** ปลายทางคือ `main` ซึ่งเราอยู่แล้ว

```bash
git merge add-scaling
```

![LAB 3 ขั้น 2ก ดึงงานจาก add-scaling เข้า main](images/lab3-02a.gif)

```text
$ git merge add-scaling
Updating c1a07d4..1e4d36b
Fast-forward
 README.md | 1 +
 train.py  | 4 +++-
 2 files changed, 4 insertions(+), 1 deletion(-)
```

บรรทัด `Fast-forward` บอกว่า Git แค่เลื่อน `main` ไปข้างหน้า และ `README.md` กับ `train.py` เปลี่ยนตาม `add-scaling`

**ข. ดูกราฟหลัง merge**

```bash
git log --oneline --graph --all
```

![LAB 3 ขั้น 2ข ดูกราฟหลัง merge](images/lab3-02b.gif)

```text
$ git log --oneline --graph --all
* 1e4d36b (HEAD -> main, add-scaling) Explain scaling
* 609d509 Scale features
* c1a07d4 Add README
* dcda060 Add KNN baseline
* 1c940b2 Load wine data
```

`main` เลื่อนจาก `Add README` ข้ามไป `Explain scaling` เส้นยังเป็นเส้นเดียว และไม่มี commit เพิ่ม

![fast-forward: ชื่อ main เลื่อนจาก 3 ข้ามไป S2](images/lab3-02-graph-v2.png)

**ค. ดูไฟล์ที่ได้ แล้วรันโมเดล**

```bash
cat README.md
python train.py
```

![LAB 3 ขั้น 2ค ดูไฟล์ที่ได้ แล้วรันโมเดล](images/lab3-02c.gif)

```text
$ cat README.md
# Wine KNN
Features are scaled before KNN
$ python train.py
k=5 Accuracy: 0.944
```

`README.md` มี 2 บรรทัดแล้ว และคะแนนบน `main` ขึ้นจาก `0.722` เป็น `0.944`

**ตรวจผล** เห็นคำว่า `Fast-forward` และคะแนนบน `main` ขึ้นเป็น `0.944` ตั้งแต่มินแยก branch ไป `main` ไม่มี commit ใหม่เลย Git จึงแค่เลื่อนป้าย `main` ไปที่เดียวกับ `add-scaling`

## 3. ลบ branch ที่รวมแล้ว

```bash
git branch -d add-scaling
git branch
```

![LAB 3 ขั้น 3 ลบ branch ที่รวมแล้ว](images/lab3-03a.gif)

```text
$ git branch -d add-scaling
Deleted branch add-scaling (was 1e4d36b).
$ git branch
* main
```

คราวนี้ `-d` ลบได้โดยไม่เตือน ต่างจาก LAB 2 เพราะงานอยู่ใน `main` ครบแล้ว

## 4. ก้องเพิ่มไฟล์ตรวจข้อมูลบน branch ใหม่

ก่อนฝึกโมเดลควรตรวจข้อมูลก่อน ก้องเขียน `check_data.py` บน branch `check-data` และบันทึก 2 commit

**ก. สร้าง branch แล้วย้ายไป**

```bash
git switch -c check-data
```

![LAB 3 ขั้น 4ก สร้าง branch แล้วย้ายไป](images/lab3-04a.gif)

```text
$ git switch -c check-data
Switched to a new branch 'check-data'
```

ตอนนี้ HEAD อยู่บน `check-data` commit ต่อจากนี้จะไม่ขยับ `main`

**ข. สร้างไฟล์ตรวจค่าว่าง แล้วรัน**

```bash
cat > check_data.py <<'EOF'
from sklearn.datasets import load_wine

X, y = load_wine(return_X_y=True, as_frame=True)
print("Missing values:", X.isna().sum().sum())
EOF
python check_data.py
```

![LAB 3 ขั้น 4ข สร้างไฟล์ตรวจค่าว่าง แล้วรัน](images/lab3-04b.gif)

```text
$ cat > check_data.py <<'EOF' ...
$ python check_data.py
Missing values: 0
```

`Missing values: 0` แปลว่าข้อมูลไม่มีค่าว่าง

**ค. บันทึก commit แรกของ branch**

```bash
git add check_data.py
git commit -m "Check missing values"
```

![LAB 3 ขั้น 4ค บันทึก commit แรกของ branch](images/lab3-04c.gif)

```text
$ git add check_data.py
$ git commit -m "Check missing values"
[check-data eef02e3] Check missing values
 1 file changed, 4 insertions(+)
 create mode 100644 check_data.py
```

commit แรกของ `check-data` คือ `Check missing values`

**ง. เพิ่มการนับแถวของแต่ละชนิด แล้วรันอีกครั้ง**

`>>` เขียนต่อท้ายไฟล์ บรรทัดเดิมยังอยู่ครบ

```bash
echo 'print("Rows per class:", y.value_counts().sort_index().tolist())' >> check_data.py
python check_data.py
```

![LAB 3 ขั้น 4ง เพิ่มการนับแถวของแต่ละชนิด แล้วรันอีกครั้ง](images/lab3-04d.gif)

```text
$ echo 'print("Rows per class:", y.value_counts().sort_index().tolist())' >> check_data.py
$ python check_data.py
Missing values: 0
Rows per class: [59, 71, 48]
```

ข้อมูลมีไวน์ 3 ชนิด จำนวน `59`, `71` และ `48` แถว

**จ. บันทึก commit ที่สอง**

```bash
git add check_data.py
git commit -m "Check class balance"
```

![LAB 3 ขั้น 4จ บันทึก commit ที่สอง](images/lab3-04e.gif)

```text
$ git add check_data.py
$ git commit -m "Check class balance"
[check-data dae8c15] Check class balance
 1 file changed, 1 insertion(+)
```

ตอนนี้ `check-data` มี commit ใหม่ 2 ตัวที่ `main` ยังไม่มี

## 5. ระหว่างนั้น มินทำงานต่อบน main

**ก. กลับไปที่ main**

```bash
git switch main
ls
```

![LAB 3 ขั้น 5ก กลับไปที่ main](images/lab3-05a.gif)

```text
$ git switch main
Switched to branch 'main'
$ ls
README.md  load_data.py  params.json  train.py
```

`ls` ไม่เห็น `check_data.py` เพราะไฟล์นั้นอยู่บน `check-data`

**ข. บันทึกรายชื่อ library**

`requirements.txt` เก็บชื่อ library ที่โปรเจกต์ต้องใช้

```bash
echo 'scikit-learn' > requirements.txt
git add requirements.txt
git commit -m "Add requirements"
```

![LAB 3 ขั้น 5ข บันทึกรายชื่อ library](images/lab3-05b.gif)

```text
$ echo 'scikit-learn' > requirements.txt
$ git add requirements.txt
$ git commit -m "Add requirements"
[main 9fcdcc9] Add requirements
 1 file changed, 1 insertion(+)
 create mode 100644 requirements.txt
```

**ค. บันทึกผลลง README**

```bash
echo 'Accuracy 0.944 (k=5)' >> README.md
git add README.md
git commit -m "Record accuracy 0.944"
```

![LAB 3 ขั้น 5ค บันทึกผลลง README](images/lab3-05c.gif)

```text
$ echo 'Accuracy 0.944 (k=5)' >> README.md
$ git add README.md
$ git commit -m "Record accuracy 0.944"
[main 6d1d3f2] Record accuracy 0.944
 1 file changed, 1 insertion(+)
```

`>>` เพิ่มบรรทัดใหม่ต่อท้าย `README.md` ตอนนี้ `main` มี commit ใหม่ 2 ตัวของตัวเอง

**ง. ดูกราฟที่แยกเป็นสองทาง**

```bash
git log --oneline --graph --all
```

![LAB 3 ขั้น 5ง ดูกราฟที่แยกเป็นสองทาง](images/lab3-05d.gif)

```text
$ git log --oneline --graph --all
* 6d1d3f2 (HEAD -> main) Record accuracy 0.944
* 9fcdcc9 Add requirements
| * dae8c15 (check-data) Check class balance
| * eef02e3 Check missing values
|/
* 1e4d36b Explain scaling
* 609d509 Scale features
* c1a07d4 Add README
* dcda060 Add KNN baseline
* 1c940b2 Load wine data
```

`main` มี `Add requirements` กับ `Record accuracy 0.944` ส่วน `check-data` มี `Check missing values` กับ `Check class balance` เส้นแยกจาก `Explain scaling` ทั้งสอง branch มีงานที่อีกฝั่งไม่มี

![main มี commit 4 และ 5 ส่วน check-data มี D1 และ D2 เส้นประวัติแยกจาก S2](images/lab3-05-graph-v2.png)

## 6. Merge แบบที่ Git สร้าง commit ให้

![มินส่ง README.md ก้องส่ง check_data.py รวมลงโฟลเดอร์ main](images/lab3-scene.png)

**ก. รวม check-data เข้า main**

ตอนนี้ HEAD อยู่บน `main` ซึ่งเป็นปลายทางแล้ว ใช้คำสั่งเดียวกับขั้น 2

```bash
git merge check-data
```

![LAB 3 ขั้น 6ก รวม check-data เข้า main](images/lab3-06a.gif)

คราวนี้มีหน้าจอ **nano** เปิดขึ้นมา เพราะ Git กำลังจะสร้าง commit ใหม่ และ commit ต้องมีข้อความ บรรทัดบนสุดคือข้อความที่ Git เขียนไว้ให้แล้ว `Merge branch 'check-data'` ไม่ต้องแก้อะไร

**ข. กด Ctrl+X เพื่อออกจาก nano**

กดปุ่ม **Ctrl** ค้างไว้แล้วกด **X** หน้าจอ nano จะปิด และ merge จะทำต่อจนจบ

<!-- key Ctrl+X -->

![LAB 3 ขั้น 6ข กด Ctrl+X เพื่อออกจาก nano](images/lab3-06b.gif)

```text
Merge made by the 'ort' strategy.
 check_data.py | 5 +++++
 1 file changed, 5 insertions(+)
 create mode 100644 check_data.py
```

บรรทัด `Merge made by` บอกว่า Git สร้าง commit ใหม่ให้แล้ว ขั้น 2 ไม่มีหน้าจอนี้ เพราะ Fast-forward แค่เลื่อนป้าย ไม่ได้สร้าง commit

> ถ้าเผลอพิมพ์อะไรลงไปใน nano เมื่อกด `Ctrl+X` แล้วจะขึ้น `Save modified buffer?` ให้กด `N` เพื่อไม่เก็บสิ่งที่พิมพ์ แล้ว Git จะใช้ข้อความเดิม

**ค. ดูกราฟหลัง merge**

```bash
git log --oneline --graph --all
```

![LAB 3 ขั้น 6ค ดูกราฟหลัง merge](images/lab3-06c.gif)

```text
$ git log --oneline --graph --all
*   1c4f5b7 (HEAD -> main) Merge branch 'check-data'
|\
| * dae8c15 (check-data) Check class balance
| * eef02e3 Check missing values
* | 6d1d3f2 Record accuracy 0.944
* | 9fcdcc9 Add requirements
|/
* 1e4d36b Explain scaling
* 609d509 Scale features
* c1a07d4 Add README
* dcda060 Add KNN baseline
* 1c940b2 Load wine data
```

commit บนสุดคือ **merge commit** ที่มี Parent สองตัว ชื่อ `Merge branch 'check-data'` งานรวมได้เองเพราะนับจากจุดแยก `Explain scaling` แต่ละไฟล์ถูกแก้แค่ฝั่งเดียว

![merge commit M1 มี Parent สองตัวคือ 5 และ D2](images/lab3-06-graph-v2.png)

## 7. ตรวจผลหลัง merge แล้วลบ branch

Git รวมไฟล์ให้ แต่ไม่ได้ตรวจว่าโค้ดยังทำงานถูกต้อง ต้องรันเองทุกครั้ง

**ก. ดูว่าไฟล์มาครบ**

```bash
ls
```

![LAB 3 ขั้น 7ก ดูว่าไฟล์มาครบ](images/lab3-07a.gif)

```text
$ ls
README.md  check_data.py  load_data.py  params.json  requirements.txt  train.py
```

มีทั้ง `check_data.py` จากก้อง และ `requirements.txt` จากมิน

**ข. รันทั้งสองโปรแกรม**

```bash
python check_data.py
python train.py
```

![LAB 3 ขั้น 7ข รันทั้งสองโปรแกรม](images/lab3-07b.gif)

```text
$ python check_data.py
Missing values: 0
Rows per class: [59, 71, 48]
$ python train.py
k=5 Accuracy: 0.944
```

ผลของทั้งสองโปรแกรมเหมือนก่อน merge งานที่รวมกันจึงยังใช้ได้

**ค. ลบ branch ที่รวมแล้ว**

```bash
git branch -d check-data
git branch
```

![LAB 3 ขั้น 7ค ลบ branch ที่รวมแล้ว](images/lab3-07c.gif)

```text
$ git branch -d check-data
Deleted branch check-data (was dae8c15).
$ git branch
* main
```

**ตรวจผล** มีครบ 6 ไฟล์ ข้อมูลไม่มีค่าว่าง และโมเดลยังได้ `0.944`

## สรุป

- ยืนที่ `main` แล้วสั่ง `git merge ชื่อ-branch`
- `main` ไม่ขยับ → fast-forward · ขยับทั้งคู่ → merge commit
- merge เสร็จแล้วรันโมเดลซ้ำ แล้วจึงลบ branch ด้วย `-d`

[LAB 4 · แก้ conflict →](../03_LAB4/README.md)

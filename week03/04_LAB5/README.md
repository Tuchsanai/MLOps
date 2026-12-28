# LAB 5 · ทำงานร่วมกันด้วย Pull Request บน GitHub

[← LAB 4](../03_LAB4/README.md) · [Week 03](../README.md)

## วัตถุประสงค์

ใน LAB 4 ก้องแก้ `main` ตรง ๆ แล้วคะแนนตก ทีมจึงตกลงกันใหม่ว่า งานทุกชิ้นต้องมีเพื่อนตรวจก่อนเข้า `main` เครื่องมือที่ใช้คือ **Pull Request (PR)** บน GitHub ซึ่งเป็นคำขอว่า “ช่วยดู branch นี้ แล้วรวมเข้า main ให้หน่อย”

![ก้องส่ง Pull Request ให้มินตรวจก่อนรวม](images/lab5-scene.png)

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. ส่ง `main` และ branch ใหม่ขึ้น GitHub ด้วย `git push -u`
2. เปิด Pull Request และอ่านการเปลี่ยนแปลงใน **Files changed**
3. รวมงานด้วย **Create a merge commit** แล้วรับกลับลงเครื่องด้วย `git pull`
4. ลบ branch ที่จบงานแล้วทั้งบน GitHub และในเครื่อง

## ทฤษฎีที่ใช้ในแล็บนี้

![หลัง git fetch ชื่อ origin/main ขยับ แต่ main ในเครื่องยังอยู่ที่เดิม](images/lab5-theory.png)

โปรเจกต์อยู่สองที่ คือ**เครื่องเรา**กับ **GitHub** แต่ละที่มี `main` ของตัวเอง ส่วน `origin/main` ในเครื่องเราคือตำแหน่งของ `main` บน GitHub เท่าที่เครื่องเรารู้ล่าสุด

| เรื่อง | หลักที่ต้องจำ | เจอในขั้น |
|---|---|---|
| `git push` | ส่ง commit ขึ้น GitHub และ `origin/...` ในเครื่องขยับตาม | 2, 4 |
| Pull Request | ขอให้เพื่อนตรวจก่อน merge เขียนเป็น `base` (ปลายทาง) ← `compare` (branch ที่ส่ง) | 5–6 |
| ปุ่ม Merge | มีสามแบบ กราฟที่ได้ไม่เหมือนกัน แล็บนี้ใช้ **Create a merge commit** | 7 |
| `git pull` | ทำสองอย่างต่อกัน คือ `git fetch` (รับ commit ใหม่และขยับ `origin/...` ไฟล์ของเรายังไม่เปลี่ยน) แล้ว `git merge` เข้า branch ที่เราอยู่ | 8 |

อ่านเพิ่มในสไลด์หน้า [41–43](../Week03_Git_Slides.html#41)

## ภาพรวมของแล็บ

![ภาพรวม LAB 5 แบ่งเป็น 5 ส่วน: 1 เริ่มแล็บ · 2 ส่งงานขึ้น GitHub · 3 ให้เพื่อนตรวจ · 4 รับงานกลับ · 5 ตรวจว่าสองฝั่งตรงกัน](images/lab5-overview.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 9 ขั้นให้ลงมือทำตาม ขั้น 1, 5, 6, 7 ทำในเบราว์เซอร์ ส่วนขั้น 2, 3, 4, 8, 9 พิมพ์ใน devtools เปิดหน้าต่าง SSH ค้างไว้ได้ตลอดแล็บ

| ส่วนในภาพ | ทำอะไร | ทำในขั้น | สไลด์หน้า |
| --- | --- | --- | --- |
| 1 · เริ่มแล็บ | ล็อกอินผ่าน SSH แล้วสร้าง Private repository ว่างในเบราว์เซอร์ | เริ่มแล็บ, 1 | [44–45](../Week03_Git_Slides.html#44) |
| 2 · ส่งงานขึ้น GitHub | ส่ง `main` แล้วเขียนรายงานและส่ง `add-report` | 2–4 | [46](../Week03_Git_Slides.html#46) |
| 3 · ให้เพื่อนตรวจ | เปิด Pull Request ตรวจ แล้วรวมในเบราว์เซอร์ | 5–7 | [47–49](../Week03_Git_Slides.html#47) |
| 4 · รับงานกลับ | `git pull` แล้วลบ branch ที่จบงานแล้ว | 8–9 | [50–51](../Week03_Git_Slides.html#50) |
| 5 · ตรวจผล | `main` ในเครื่องกับบน GitHub อยู่ที่ commit เดียวกัน | 9 | [51](../Week03_Git_Slides.html#51) |

> ⚠️ `OWNER` ในคำสั่งและภาพเป็นชื่อสมมติ ให้เปลี่ยนเป็นชื่อบัญชี GitHub ของคุณ

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้ (ถ้าหน้าต่าง SSH จาก LAB 4 ยังเปิดอยู่ ใช้ต่อได้เลย)

```powershell
ssh -p 2222 root@localhost
```

![หน้าต่าง PowerShell จริง พิมพ์ ssh -p 2222 root@localhost ใส่รหัสผ่าน แล้วตรวจโฟลเดอร์ wine-lab ก่อนเริ่ม LAB 5](images/lab5-ssh.gif)

ใส่รหัสผ่าน `passwd` (พิมพ์แล้วไม่ขึ้นบนจอ) เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว ถ้าขึ้น `Connection refused` ให้พิมพ์ `docker start devtools` ใน PowerShell ก่อน เปิดหน้าต่างนี้ค้างไว้ ขั้นที่ 1 ทำในเบราว์เซอร์ก่อน แล้วกลับมาพิมพ์คำสั่งของขั้นที่ 2 ในหน้าต่างนี้

ในภาพเข้าโฟลเดอร์ `wine-lab` แล้วตรวจต่อด้วย `git status` และ `git branch` เครื่องของคุณต้องอยู่บน `main` (ถ้าไม่ใช่ ให้พิมพ์ `git switch main`) ขึ้น `working tree clean` และมี branch `main` อันเดียว เหมือนกัน

## 1. สร้าง Private repository ว่างบน GitHub

เปิด [github.com/new](https://github.com/new) แล้วทำตามเลขในภาพ

![กรอกชื่อ wine-lab เลือก Private และปิด Add README](images/gh-1-new.png)

1. Repository name ใส่ `wine-lab`
2. Choose visibility เลือก **Private**
3. Add README ต้องเป็น **Off**

แล้วกด **Create repository** ด้านล่าง

> ⚠️ ต้องสร้างแบบ**ว่าง** เพราะเรามีประวัติในเครื่องแล้ว ถ้าเปิด Add README ไว้ GitHub จะมี commit ของตัวเอง และ `git push` ในขั้นที่ 2 จะถูกปฏิเสธ

**เตรียม PAT:** ใช้ token จาก [Week 02 LAB 2](../../week02/01_LAB2/README.md#pat) ได้ ถ้าเป็นแบบ Fine-grained ให้เพิ่ม `wine-lab` และตั้ง **Contents: Read and write**

## 2. เชื่อม origin แล้วส่ง main

**ก. เข้าโฟลเดอร์ แล้วตรวจก่อนส่ง**

```bash
cd /workspace/wine-lab
git status
```

![LAB 5 ขั้น 2ก เข้าโฟลเดอร์ แล้วตรวจก่อนส่ง](images/lab5-02a.gif)

```text
$ git status
On branch main
nothing to commit, working tree clean
```

ต้องอยู่บน `main` และขึ้น `working tree clean` แปลว่าไม่มีงานค้างที่ยังไม่ได้ commit

**ข. ผูก origin**

บอก Git ว่า repository บน GitHub อยู่ที่ไหน โดยตั้งชื่อเรียกว่า `origin`

<!-- skip -->
```bash
git remote add origin https://github.com/OWNER/wine-lab.git
```

![LAB 5 ขั้น 2ข ผูก origin](images/lab5-02b.gif)

```text
$ git remote add origin https://github.com/OWNER/wine-lab.git
```

คำสั่งนี้สำเร็จแล้วไม่พิมพ์อะไร และยังไม่ได้ส่งข้อมูลขึ้นไป

**ค. ส่ง main ขึ้น GitHub**

<!-- skip -->
```bash
git push -u origin main
```

![LAB 5 ขั้น 2ค ส่ง main ขึ้น GitHub](images/lab5-02c.gif)

```text
$ git push -u origin main
Enumerating objects: 40, done.
Counting objects: 100% (40/40), done.
Delta compression using up to 32 threads
Compressing objects: 100% (32/32), done.
Writing objects: 100% (40/40), 3.73 KiB | 1.87 MiB/s, done.
Total 40 (delta 15), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (15/15), done.
To https://github.com/OWNER/wine-lab.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

เมื่อ Git ถาม Username ให้ใส่ชื่อบัญชี GitHub และวาง **PAT** ในช่อง Password (ไม่ขึ้นบนจอ) ในผลรันของคู่มือไม่มีสองบรรทัดนี้เพราะเครื่องที่บันทึกจำการล็อกอินไว้แล้ว

`-u` จำคู่ของ `main` กับ `origin/main` ไว้ ครั้งต่อไปเมื่ออยู่บน `main` จึงพิมพ์แค่ `git push` หรือ `git pull` ได้ ส่วน branch ใหม่ต้องใส่ `-u` ตอน push ครั้งแรก

> ถ้าลืมเปลี่ยน `OWNER` หรือพิมพ์ผิด ให้แก้ด้วย `git remote set-url origin https://github.com/ชื่อบัญชีของคุณ/wine-lab.git` ตรวจด้วย `git remote -v` แล้ว push อีกครั้ง

## 3. ก้องเพิ่มรายงานบน branch ใหม่

Accuracy บอกแค่สัดส่วนที่ทายถูก ไม่บอกว่าไวน์ชนิดไหนถูกทายผิดเป็นชนิดใด ก้องจึงเพิ่ม **confusion matrix** สองบรรทัดใน `train.py`

**ก. สร้าง branch ใหม่แล้วสลับไป**

```bash
git switch -c add-report
```

![LAB 5 ขั้น 3ก สร้าง branch ใหม่แล้วสลับไป](images/lab5-03a.gif)

```text
$ git switch -c add-report
Switched to a new branch 'add-report'
```

`-c` คือสร้างแล้วสลับไปทันที ตอนนี้ HEAD อยู่ที่ `add-report`

**ข. แก้ train.py แล้วดูว่าเปลี่ยนไปกี่บรรทัด**

```bash
cat > train.py <<'EOF'
import json
from sklearn.datasets import load_wine
from sklearn.metrics import confusion_matrix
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
print(confusion_matrix(y_test, model.predict(X_test)))
EOF
git diff --stat
```

![LAB 5 ขั้น 3ข แก้ train.py แล้วดูว่าเปลี่ยนไปกี่บรรทัด](images/lab5-03b.gif)

```text
$ cat > train.py <<'EOF' ...
$ git diff --stat
 train.py | 2 ++
 1 file changed, 2 insertions(+)
```

`2 ++` แปลว่าเพิ่ม 2 บรรทัด คือบรรทัด `import` และบรรทัดที่พิมพ์ตาราง

**ค. รันแล้วอ่านตาราง**

```bash
python train.py
```

![LAB 5 ขั้น 3ค รันแล้วอ่านตาราง](images/lab5-03c.gif)

```text
$ python train.py
k=15 Accuracy: 0.981
[[18  0  0]
 [ 0 20  1]
 [ 0  0 15]]
```

แต่ละแถวคือชนิดจริง แต่ละคอลัมน์คือชนิดที่ทาย ตัวเลขในแนวทแยงคือทายถูก รวม 53 จาก 54 แถว มีไวน์ชนิดที่สองหนึ่งแถวถูกทายเป็นชนิดที่สาม

**ง. บันทึกเป็น commit**

```bash
git add train.py
git commit -m "Add confusion matrix"
```

![LAB 5 ขั้น 3ง บันทึกเป็น commit](images/lab5-03d.gif)

```text
$ git add train.py
$ git commit -m "Add confusion matrix"
[add-report 5244c52] Add confusion matrix
 1 file changed, 2 insertions(+)
```

ในวงเล็บขึ้นต้นด้วย `add-report` แปลว่า commit นี้เข้า branch ใหม่ `main` ยังอยู่ที่เดิม

## 4. ส่ง branch ขึ้น GitHub

<!-- skip -->
```bash
git push -u origin add-report
```

![LAB 5 ขั้น 4 ส่ง branch ขึ้น GitHub](images/lab5-04a.gif)

```text
$ git push -u origin add-report
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 32 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 362 bytes | 362.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (2/2), completed with 2 local objects.
remote: Create a pull request for 'add-report' on GitHub by visiting:
remote:      https://github.com/OWNER/wine-lab/pull/new/add-report
To https://github.com/OWNER/wine-lab.git
 * [new branch]      add-report -> add-report
branch 'add-report' set up to track 'origin/add-report'.
```

![origin/add-report ปรากฏบน GitHub ส่วน main ยังไม่เปลี่ยน](images/lab5-04-graph.png)

`origin/main` และ `origin/add-report` คือตำแหน่งของ branch บน GitHub เท่าที่เครื่องเรารู้ล่าสุด ตอนนี้ `main` ยังไม่มีงานของก้อง

## 5. เปิด Pull Request

GitHub เห็นว่ามี branch ใหม่ จึงขึ้นแถบสีเหลืองที่หน้า repo กด **Compare & pull request**

![แถบแจ้ง branch ใหม่และปุ่ม Compare & pull request](images/gh-5a-banner.png)

ตรวจว่าเป็น `base: main` ← `compare: add-report` แล้วเขียนให้เพื่อนเข้าใจว่าเปลี่ยนอะไรและคะแนนเป็นอย่างไร

![กรอกหัวข้อ คำอธิบาย แล้วกด Create pull request](images/gh-5b-form.png)

1. หัวข้อ: `Add confusion matrix`
2. คำอธิบาย: บอกสิ่งที่เปลี่ยน และคะแนนหลังเปลี่ยน
3. กด **Create pull request**

## 6. มินตรวจงาน

สลับมาเล่นบทมิน ในหน้า PR กดแท็บ **Files changed**

![แท็บ Files changed ในหน้า Pull Request](images/gh-5c-pr.png)

![บรรทัดสีเขียวคือสองบรรทัดที่ก้องเพิ่มใน train.py](images/gh-6-files.png)

บรรทัดสีเขียวที่มี `+` คือสิ่งที่เพิ่ม ก่อนรวมงาน ML ให้ตรวจ 3 ข้อ

- [ ] แก้เฉพาะไฟล์ที่เกี่ยวข้อง (ที่นี่มีแค่ `train.py` เพิ่ม 2 บรรทัด)
- [ ] ไม่ได้เปลี่ยนวิธีแบ่งข้อมูลหรือค่า `k` โดยไม่บอก
- [ ] คะแนนในคำอธิบายตรงกับผลที่รันเอง (ใน devtools ตอนนี้ยังอยู่บน `add-report` พิมพ์ `python train.py` ต้องได้ `0.981`)

> คุณเล่นสองบทด้วยบัญชีเดียว GitHub จึงไม่ให้กด Approve งานของตัวเอง ในทีมจริงเพื่อนจะเป็นคนกด **Submit review → Approve**

## 7. รวมเข้า main บน GitHub

กลับไปแท็บ **Conversation** ข้อความ `No conflicts with base branch` แปลว่ารวมได้เลย กด **Merge pull request**

![ปุ่ม Merge pull request](images/gh-7a-merge.png)

> ปุ่มนี้มีลูกศรให้เลือกวิธีรวม ในแล็บใช้ค่าเริ่มต้น **Create a merge commit** เท่านั้น ถ้าเลือก Squash หรือ Rebase ประวัติจะไม่ตรงกับกราฟในคู่มือ และ `git branch -d` ในขั้นที่ 9 จะขึ้น warning ว่า `not yet merged to HEAD`

กด **Confirm merge**

![ปุ่ม Confirm merge](images/gh-7b-confirm.png)

เมื่อขึ้น `Pull request successfully merged and closed` ให้กด **Delete branch** เพื่อลบ `add-report` บน GitHub

![รวมสำเร็จและปุ่ม Delete branch](images/gh-7c-merged.png)

## 8. รับงานลงเครื่อง

`main` บน GitHub เปลี่ยนแล้ว แต่ `main` และ `origin/main` ในเครื่องยังเป็นรุ่นเดิม `git pull` จะ fetch แล้ว merge ต่อให้

**ก. กลับไป main แล้วรันรุ่นเดิม**

<!-- skip -->
```bash
git switch main
python train.py
```

![LAB 5 ขั้น 8ก กลับไป main แล้วรันรุ่นเดิม](images/lab5-08a.gif)

```text
$ git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ python train.py
k=15 Accuracy: 0.981
```

ได้ `0.981` แต่ไม่มีตาราง เพราะงานของก้องยังไม่ถึง `main` ในเครื่อง คำว่า `up to date` เทียบกับ `origin/main` ที่เครื่องรู้ล่าสุดเท่านั้น

**ข. รับงานจาก GitHub**

<!-- skip -->
```bash
git pull
```

![LAB 5 ขั้น 8ข รับงานจาก GitHub](images/lab5-08b.gif)

```text
$ git pull
remote: Enumerating objects: 1, done.
remote: Counting objects: 100% (1/1), done.
remote: Total 1 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
Unpacking objects: 100% (1/1), 900 bytes | 900.00 KiB/s, done.
From https://github.com/OWNER/wine-lab
   9f42869..c8d931c  main       -> origin/main
Updating 9f42869..c8d931c
Fast-forward
 train.py | 2 ++
 1 file changed, 2 insertions(+)
```

`Fast-forward` แปลว่า `main` ในเครื่องเลื่อนตาม `origin/main` ได้เลย โดยไม่ต้องสร้าง commit ใหม่

![git pull เลื่อน main ในเครื่องไปที่ merge commit ของ PR](images/lab5-07-graph.png)

**ค. รันอีกครั้ง**

<!-- skip -->
```bash
python train.py
```

![LAB 5 ขั้น 8ค รันอีกครั้ง](images/lab5-08c.gif)

```text
$ python train.py
k=15 Accuracy: 0.981
[[18  0  0]
 [ 0 20  1]
 [ 0  0 15]]
```

**ตรวจผล** ก่อน pull รันแล้วไม่มีตาราง หลัง pull มี confusion matrix ขึ้นมา

## 9. ลบ branch ที่จบงานแล้ว

**ก. ลบ branch ในเครื่อง**

<!-- skip -->
```bash
git branch -d add-report
```

![LAB 5 ขั้น 9ก ลบ branch ในเครื่อง](images/lab5-09a.gif)

```text
$ git branch -d add-report
Deleted branch add-report (was 5244c52).
```

`-d` ลบได้โดยไม่เตือนเพราะงานรวมเข้า `main` แล้ว

**ข. ลบป้ายที่ค้าง แล้วดูรายชื่อ**

<!-- skip -->
```bash
git fetch --prune
git branch -a
```

![LAB 5 ขั้น 9ข ลบป้ายที่ค้าง แล้วดูรายชื่อ](images/lab5-09b.gif)

```text
$ git fetch --prune
From https://github.com/OWNER/wine-lab
 - [deleted]         (none)     -> origin/add-report
$ git branch -a
* main
  remotes/origin/HEAD -> origin/main
  remotes/origin/main
```

`git fetch --prune` ลบป้าย `origin/add-report` ที่ค้างในเครื่อง หลังจากเรากดลบ branch บน GitHub ในขั้นที่ 7 ส่วน `git branch -a` แสดงทั้ง branch ในเครื่องและชื่อ `remotes/origin/...` ต้องไม่มี `add-report` เหลือ (`origin/HEAD` บอกว่า branch หลักบน GitHub คือ `main`)

**ค. ดูประวัติทั้งหมด**

<!-- skip -->
```bash
git log --oneline --graph
```

![LAB 5 ขั้น 9ค ดูประวัติทั้งหมด](images/lab5-09c.gif)

```text
$ git log --oneline --graph
*   c8d931c (HEAD -> main, origin/main, origin/HEAD) Merge pull request #1 from OWNER/add-report
|\
| * 5244c52 Add confusion matrix
|/
*   9f42869 Merge min-k15, keep k=15
|\
| * b4d2507 Set k to 15
| * 5115ab0 Try k=11
* | f5fa487 Set k to 75
|/
*   1c4f5b7 Merge branch 'check-data'
|\
| * dae8c15 Check class balance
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

**ตรวจผล** คำว่า `HEAD -> main` กับ `origin/main` อยู่บรรทัดเดียวกัน แปลว่าสองฝั่งตรงกันแล้ว

## สรุป

วงจรที่ใช้ได้กับงานทุกชิ้น: **สร้าง branch → commit → push → เปิด PR → ตรวจ → merge → pull → ลบ branch**

ไปทำ [แบบฝึกหัดท้ายบท](../README.md#exercise) เพื่อทบทวนทั้งสัปดาห์

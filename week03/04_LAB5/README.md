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

## ภาพรวมของแล็บ

![ภาพรวม LAB 5 ทั้ง 9 ขั้น](images/lab5-00-overview.png)

| ฝั่ง | ขั้น |
|---|---|
| ในเบราว์เซอร์ | 1 สร้าง repo · 5 เปิด PR · 6 ตรวจ · 7 รวม |
| ใน devtools | 2 push main · 3 เขียนงาน · 4 push branch · 8 pull · 9 ลบ branch |

> ⚠️ `OWNER` ในคำสั่งและภาพเป็นชื่อสมมติ ให้เปลี่ยนเป็นชื่อบัญชี GitHub ของคุณ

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

```bash
cd /workspace/wine-lab
git status
git remote add origin https://github.com/OWNER/wine-lab.git
git push -u origin main
```

**ผลรันจริง**

![LAB 5 ขั้นที่ 2 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab5-02.gif)

```text
$ git status
On branch main
nothing to commit, working tree clean
$ git remote add origin https://github.com/OWNER/wine-lab.git
$ git push -u origin main
Enumerating objects: 22, done.
Counting objects: 100% (22/22), done.
Delta compression using up to 32 threads
Compressing objects: 100% (18/18), done.
Writing objects: 100% (22/22), 2.21 KiB | 2.21 MiB/s, done.
Total 22 (delta 7), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (7/7), done.
To https://github.com/OWNER/wine-lab.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

เมื่อ Git ถาม Username ให้ใส่ชื่อบัญชี GitHub และวาง **PAT** ในช่อง Password (ไม่ขึ้นบนจอ) ในผลรันของคู่มือไม่มีสองบรรทัดนี้เพราะเครื่องที่บันทึกจำการล็อกอินไว้แล้ว

`-u` จำคู่ของ `main` กับ `origin/main` ไว้ ครั้งต่อไปเมื่ออยู่บน `main` จึงพิมพ์แค่ `git push` หรือ `git pull` ได้ ส่วน branch ใหม่ต้องใส่ `-u` ตอน push ครั้งแรก

> ถ้าลืมเปลี่ยน `OWNER` หรือพิมพ์ผิด ให้แก้ด้วย `git remote set-url origin https://github.com/ชื่อบัญชีของคุณ/wine-lab.git` ตรวจด้วย `git remote -v` แล้ว push อีกครั้ง

## 3. ก้องเพิ่มรายงานบน branch ใหม่

Accuracy บอกแค่สัดส่วนที่ทายถูก ไม่บอกว่าไวน์ชนิดไหนถูกทายผิดเป็นชนิดใด ก้องจึงเพิ่ม **confusion matrix** สองบรรทัดใน `train.py`

```bash
git switch -c add-report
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
python train.py
git add train.py
git commit -m "Add confusion matrix"
```

**ผลรันจริง**

![LAB 5 ขั้นที่ 3 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab5-03.gif)

```text
$ git switch -c add-report
Switched to a new branch 'add-report'
$ cat > train.py <<'EOF' ...
$ git diff --stat
 train.py | 2 ++
 1 file changed, 2 insertions(+)
$ python train.py
k=15 Accuracy: 0.981
[[18  0  0]
 [ 0 20  1]
 [ 0  0 15]]
$ git add train.py
$ git commit -m "Add confusion matrix"
[add-report c1cc55f] Add confusion matrix
 1 file changed, 2 insertions(+)
```

แต่ละแถวคือชนิดจริง แต่ละคอลัมน์คือชนิดที่ทาย ตัวเลขในแนวทแยงคือทายถูก รวม 53 จาก 54 แถว มีไวน์ชนิดที่สองหนึ่งแถวถูกทายเป็นชนิดที่สาม

## 4. ส่ง branch ขึ้น GitHub

```bash
git push -u origin add-report
```

**ผลรันจริง**

![LAB 5 ขั้นที่ 4 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab5-04.gif)

```text
$ git push -u origin add-report
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 32 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 361 bytes | 361.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (2/2), completed with 2 local objects.
remote: Create a pull request for 'add-report' on GitHub by visiting:
remote:      https://github.com/OWNER/wine-lab/pull/new/add-report
To https://github.com/OWNER/wine-lab.git
 * [new branch]      add-report -> add-report
branch 'add-report' set up to track 'origin/add-report'.
```

![origin/add-report ปรากฏบน GitHub ส่วน main ยังไม่เปลี่ยน](images/lab5-04-graph.png)

`origin/main` และ `origin/add-report` คือป้ายที่จำว่า branch บน GitHub อยู่ที่ commit ไหน ตอนนี้ `main` ยังไม่มีงานของก้อง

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

`main` บน GitHub เปลี่ยนแล้ว แต่ `main` ในเครื่องยังเป็นรุ่นเดิม

```bash
git switch main
python train.py
git pull
python train.py
```

**ผลรันจริง**

![LAB 5 ขั้นที่ 8 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab5-08.gif)

```text
$ git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
$ python train.py
k=15 Accuracy: 0.981
$ git pull
remote: Enumerating objects: 1, done.
remote: Counting objects: 100% (1/1), done.
remote: Total 1 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
From https://github.com/OWNER/wine-lab
   4728099..6bc86d1  main       -> origin/main
Updating 4728099..6bc86d1
Fast-forward
 train.py | 2 ++
 1 file changed, 2 insertions(+)
$ python train.py
k=15 Accuracy: 0.981
[[18  0  0]
 [ 0 20  1]
 [ 0  0 15]]
```

![git pull เลื่อน main ในเครื่องไปที่ merge commit ของ PR](images/lab5-07-graph.png)

**ตรวจผล** ก่อน pull รันแล้วไม่มีตาราง หลัง pull มี confusion matrix ขึ้นมา

## 9. ลบ branch ที่จบงานแล้ว

```bash
git branch -d add-report
git fetch --prune
git branch -a
git log --oneline --graph
```

**ผลรันจริง**

![LAB 5 ขั้นที่ 9 พิมพ์ทีละคำสั่งพร้อมผลลัพธ์](images/lab5-09.gif)

```text
$ git branch -d add-report
Deleted branch add-report (was c1cc55f).
$ git fetch --prune
From https://github.com/OWNER/wine-lab
 - [deleted]         (none)     -> origin/add-report
$ git branch -a
* main
  remotes/origin/HEAD -> origin/main
  remotes/origin/main
$ git log --oneline --graph
*   6bc86d1 (HEAD -> main, origin/main, origin/HEAD) Merge pull request #1 from OWNER/add-report
|\
| * c1cc55f Add confusion matrix
|/
*   4728099 Merge min-k15, keep k=15
|\
| * c481b45 Set k to 15
* | 8f9bae2 Set k to 75
|/
*   64bef71 Merge branch 'check-data'
|\
| * 39ecf67 Add data check
* | 4faba0c Record result in README
|/
* 58994a7 Scale features before KNN
* 4d1ec7f Add KNN baseline
```

`-d` ลบได้โดยไม่เตือนเพราะงานรวมเข้า `main` แล้ว ส่วน `git fetch --prune` ลบป้าย `origin/add-report` ที่ค้างในเครื่อง หลังจากเรากดลบ branch บน GitHub ในขั้นที่ 7

## สรุป

วงจรที่ใช้ได้กับงานทุกชิ้น: **สร้าง branch → commit → push → เปิด PR → ตรวจ → merge → pull → ลบ branch**

ไปทำ [แบบฝึกหัดท้ายบท](../README.md#exercise) เพื่อทบทวนทั้งสัปดาห์

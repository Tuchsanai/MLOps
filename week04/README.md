# Week 04 — ย้อนการเปลี่ยนแปลง และตั้งชื่อรุ่นของโมเดล

**Machine Learning Operations (MLOps)** · Git สำหรับงาน ML สัปดาห์ที่ 3 จาก 3

สัปดาห์นี้ผู้เรียนจะแก้ความผิดพลาด 4 ระดับ ตั้งแต่ไฟล์ที่แก้พังแต่ยังไม่ได้ commit ไปจนถึงโมเดลรุ่นที่ผิดซึ่ง push ขึ้น GitHub ไปแล้ว และปิดหัวข้อ Git ด้วยการติดป้ายชื่อให้รุ่นที่ทีมตกลงใช้

ทุก LAB ทำต่อจาก repository `complaint-urgency` ของ [Week 03](../week03/README.md) ใน container `devtools` พิมพ์คำสั่งใน **Terminal ของ JupyterLab** ที่ `localhost:8885/lab`

ข้อมูล ณ วันที่ 9 ธันวาคม 2026 · ผลลัพธ์ของคำสั่งในบทนี้ได้จากการรันจริงใน image `tuchsanai/devtools:2569_2` (git 2.56.1, scikit-learn 1.9.1) · ภาพเคลื่อนไหวของ Terminal บันทึกจาก JupyterLab จริง ใช้ธีมสีเข้มเพื่อให้อ่านง่าย หน้าจอของผู้เรียนเป็นพื้นขาวตามค่าเริ่มต้น · คำสั่ง `git push` ในบทนี้เขียนตามรูปแบบผลลัพธ์มาตรฐานของ Git และยังไม่ได้บันทึกภาพจากเครื่องจริง

> **สไลด์ประกอบการสอน:** [Week04_Git_Slides.html](Week04_Git_Slides.html) (98 หน้า · Single-file HTML เปิดในเบราว์เซอร์ได้ทันที · ลูกศรเปลี่ยนหน้า · ปุ่ม O เปิดสารบัญ · คลิกภาพเพื่อขยาย)

## ลำดับของบท

| ส่วน | เรื่อง | ผลที่ต้องได้ |
|---|---|---|
| [1](#1-ทฤษฎี-git) | ทฤษฎี Git | เลือกคำสั่งย้อนให้ตรงกับว่างานไปถึงไหนแล้ว |
| [2](#2-ทฤษฎี-mlops-เมื่อโมเดลรุ่นใหม่แย่กว่าเดิม) | ทฤษฎี MLOps | อธิบาย overfitting, คำตอบที่หลุดเข้า feature และ rollback ได้ |
| [3](#3-git-ช่วยงาน-ml-ตรงไหน) | Git ช่วยงาน ML ตรงไหน | จับคู่ปัญหา ML กับคำสั่ง Git ได้ |
| [4](#4-สถานการณ์ของสัปดาห์นี้-รุ่นที่ปล่อยไปแล้วผิด) | สถานการณ์ของสัปดาห์นี้ | เข้าใจโจทย์ก่อนลงมือ |
| [LAB 1](#lab-1--คืนไฟล์-ถอนไฟล์-และย้อนไปดูรุ่นเก่า) | `restore`, `restore --staged`, `checkout` | คืนไฟล์ที่พังได้ และยืนยันผลของรุ่นเก่าได้ |
| [LAB 2](#lab-2--ถอย-commit-ที่ยังไม่ได้-push-ด้วย-reset) | `reset --soft`, `reset --hard`, `reflog` | แก้ commit ที่พลาด และทิ้งการทดลองที่ไม่ใช้ |
| [LAB 3](#lab-3--ย้อนรุ่นที่-push-แล้วด้วย-revert-และติด-tag) | `revert`, `tag` | `main` กลับเป็นรุ่นที่เชื่อได้ และมีป้าย `v1.0` |

---

## 1. ทฤษฎี Git

### 1.1 เลือกวิธีย้อนตามว่างานไปถึงไหนแล้ว

Week 02 สอนว่างานเดินผ่าน 4 จุด: working directory → staging area → repository ในเครื่อง → GitHub การย้อนก็มี 4 ระดับ และแต่ละระดับใช้คำสั่งต่างกัน

| งานที่ผิดอยู่ที่ไหน | คำสั่ง | ประวัติเปลี่ยนไหม |
|---|---|---|
| แก้ไฟล์แล้ว ยังไม่ได้ `add` | `git restore <ไฟล์>` | ไม่เกี่ยวกับประวัติ |
| `add` ไปแล้ว ยังไม่ได้ `commit` | `git restore --staged <ไฟล์>` | ไม่เกี่ยวกับประวัติ |
| `commit` แล้ว ยังไม่ได้ `push` | `git reset` | commit ถูกถอดออกจากประวัติ |
| `push` ไปแล้ว | `git revert` | ประวัติเดิมอยู่ครบ และมี commit ใหม่เพิ่ม |

หลักที่ต้องจำ: **commit ที่ push ไปแล้วเป็นของทีม** ห้ามถอดออกด้วย `reset` เพราะเพื่อนที่ดึงไปแล้วจะมีประวัติไม่ตรงกับเรา ให้ใช้ `revert`

### 1.2 `git restore`: คืนไฟล์เป็นรุ่นของ commit ล่าสุด

```text
Working directory        Staging area
train.py (พัง)     ◄────  train.py (รุ่นที่ Git จำไว้)
            git restore train.py
```

`git restore <ไฟล์>` เขียนทับไฟล์ใน working directory ด้วยรุ่นที่อยู่ใน staging area ถ้ายังไม่ได้ `git add` ไฟล์นั้น รุ่นใน staging area คือรุ่นของ commit ล่าสุด ถ้า `add` ไปแล้วต้องถอนด้วย `git restore --staged` ก่อน (หัวข้อ 1.3) การแก้ที่ทิ้งไปกู้คืนไม่ได้ จึงควรดู `git diff` ก่อนเสมอ

### 1.3 `git restore --staged`: ถอนไฟล์ออกจาก staging area

```text
Working directory        Staging area
ไฟล์ยังอยู่        ◄────  ไฟล์ที่ add ผิด
            git restore --staged <ไฟล์>
```

คำสั่งนี้ยกเลิกเฉพาะ `git add` ตัวไฟล์ใน working directory ไม่ถูกแตะ

### 1.4 `git checkout <commit>`: ย้อนไปดูรุ่นเก่า

ปกติ HEAD ชี้ที่ branch เมื่อสั่ง `git checkout` ตามด้วยรหัส commit HEAD จะชี้ที่ commit นั้นโดยตรง ไฟล์ทั้งโฟลเดอร์กลับเป็นรุ่นของ commit นั้น สถานะนี้เรียกว่า **detached HEAD**

```text
af1c8f3 ── … ── f1f4b8a ── … ── 2a40b16
                   ▲               ▲
                 HEAD             main
```

สถานะนี้ใช้สำหรับ "เข้าไปดู" เช่น รันโค้ดรุ่นเก่าเพื่อยืนยันผล ไม่มีอะไรถูกลบ และออกได้ด้วย `git switch main` คำสั่งนี้จึงไม่ใช่การย้อน 4 ระดับในหัวข้อ 1.1 ข้อต่างจาก `git reset` คือ `checkout` ย้ายเฉพาะ HEAD ส่วนป้าย `main` อยู่ที่เดิม แต่ `reset` ย้ายป้าย `main` จริง

### 1.5 `git reset`: ถอยป้ายของ branch กลับไป

`git reset HEAD~1` ย้ายป้ายของ branch ถอยไป 1 commit commit ที่ถูกข้ามจะไม่อยู่ในประวัติของ branch อีก ตัวเลือกกำหนดว่างานใน commit นั้นจะไปอยู่ที่ไหน

| คำสั่ง | ประวัติ | Staging area | Working directory | ใช้เมื่อ |
|---|---|---|---|---|
| `git reset --soft HEAD~1` | ถอย 1 commit | งานยังอยู่ พร้อม commit ใหม่ | ไม่เปลี่ยน | commit เร็วไป ลืมไฟล์ หรือข้อความไม่ดี |
| `git reset --hard HEAD~1` | ถอย 1 commit | ล้าง | เขียนทับเป็นรุ่นก่อน | ทิ้งการทดลองทั้งหมด |

`--hard` ลบการแก้ไขในไฟล์ด้วย แต่ commit ที่ถูกถอดยังค้างอยู่ในเครื่องอีกระยะหนึ่ง คำสั่ง `git reflog` แสดงรายการตำแหน่งที่ HEAD เคยอยู่ จึงใช้หารหัส commit ที่เพิ่งถอดออกได้ สิ่งที่กู้ได้มีเฉพาะงานที่เคย commit แล้ว การแก้ไขที่ยังไม่ได้ commit ซึ่งถูก `--hard` ลบจะกู้คืนไม่ได้

### 1.6 `git revert`: ย้อนด้วยการเพิ่ม commit ใหม่

```text
ก่อน   … ── 2a40b16 ── c64a626 (ผิด)
หลัง   … ── 2a40b16 ── c64a626 (ผิด) ── ee9586f (Revert: ทำตรงข้ามกับ c64a626)
```

`git revert <commit>` สร้าง commit ใหม่ที่เปลี่ยนไฟล์กลับในทางตรงข้ามกับ commit ที่ระบุ commit ที่ผิดยังอยู่ในประวัติ ทุกคนในทีมจึงเห็นว่าเคยเกิดอะไรขึ้นและถูกแก้เมื่อไร

### 1.7 `git tag`: ป้ายชื่อที่ไม่เลื่อน

branch คือป้ายที่เลื่อนตาม commit ใหม่ ส่วน **tag** คือป้ายที่ติดอยู่กับ commit เดิมตลอดไป ใช้ตั้งชื่อรุ่นที่ทีมตกลงใช้ เช่น `v1.0`

| คำสั่ง | ทำอะไร |
|---|---|
| `git tag -a v1.0 -m "ข้อความ"` | สร้าง tag พร้อมข้อความ ผู้สร้าง และเวลา |
| `git tag` | แสดงรายชื่อ tag |
| `git push origin v1.0` | ส่ง tag ขึ้น GitHub (`git push` ปกติไม่ส่ง tag) |

---

## 2. ทฤษฎี MLOps: เมื่อโมเดลรุ่นใหม่แย่กว่าเดิม

### 2.1 rollback เป็นเรื่องปกติของระบบ ML

โมเดลรุ่นใหม่แย่กว่ารุ่นเดิมได้ด้วยหลายสาเหตุ และบ่อยครั้งเรารู้หลังจากปล่อยไปแล้ว ทีมที่ทำ MLOps จึงต้องทำ 2 อย่างให้ได้เสมอ: บอกได้ว่ารุ่นใดคือรุ่นที่ดีล่าสุด และกลับไปรุ่นนั้นได้เร็ว การกลับไปใช้รุ่นก่อนเรียกว่า **rollback**

### 2.2 overfitting: จำข้อมูลเทรนได้ แต่ใช้กับข้อมูลใหม่ไม่ได้

**Overfitting** คือการที่โมเดลจำชุดเทรนได้ละเอียดเกินไป จนทำนายข้อมูลที่ไม่เคยเห็นได้แย่ลง วิธีตรวจคือเทียบผลบนชุดเทรนกับชุดทดสอบ

| โมเดล | accuracy บนชุดเทรน | accuracy บนชุดทดสอบ | recall |
|---|---|---|---|
| LogisticRegression (`main`) | 0.857 | 0.854 | 0.843 |
| DecisionTree ไม่จำกัดความลึก | 1.000 | 0.802 | 0.578 |

DecisionTree ตอบชุดเทรนถูกทุกข้อ แต่บนชุดทดสอบแย่กว่ารุ่นบน `main` ทั้งสองตัววัด ช่องว่างระหว่าง 1.000 กับ 0.802 คือสัญญาณของ overfitting

### 2.3 คำตอบหลุดเข้า feature

Week 03 เจอ data leakage แบบที่แถวเดียวกันอยู่ทั้งใน train และ test สัปดาห์นี้เจออีกแบบ: **feature ที่รู้ค่าได้หลังจากรู้คำตอบแล้ว**

คอลัมน์ `refund_approved` บอกว่าคำร้องนี้ได้รับอนุมัติคืนเงินหรือไม่ เจ้าหน้าที่กรอกค่านี้หลังจากจัดความเร่งด่วนและดำเนินการแล้ว

```text
ตอนเก็บข้อมูลย้อนหลัง   คำร้อง ──► จัดว่าเร่งด่วน ──► อนุมัติคืนเงิน      มีค่า refund_approved ครบทุกแถว
ตอนใช้งานจริง          คำร้องใหม่ ──► โมเดลต้องทำนาย ──► ?              ยังไม่มีค่า refund_approved
```

| รุ่น | accuracy | recall |
|---|---|---|
| ไม่ใช้ `refund_approved` (`main`) | 0.854 | 0.843 |
| ใช้ `refund_approved` เป็น feature | 0.962 | 0.951 |

ผลดีขึ้นมากจากการเพิ่มคอลัมน์เดียว ซึ่งเป็นสัญญาณเตือนแบบเดียวกับ Week 03 โมเดลรุ่นนี้ใช้งานจริงไม่ได้ เพราะตอนที่คำร้องเข้ามายังไม่มีค่าของคอลัมน์นี้ คำถามที่ต้องถามกับทุก feature คือ "ตอนที่โมเดลต้องทำนาย เรารู้ค่านี้แล้วหรือยัง"

### 2.4 รุ่นของโมเดล: tag บอกรุ่นของโค้ด

tag `v1.0` บอกว่าโค้ดและค่าที่ตั้งของ commit นี้คือรุ่นที่ทีมตกลงใช้ ใครก็กลับมาที่จุดนี้และเทรนซ้ำได้

สิ่งที่ tag ยังไม่ได้เก็บคือไฟล์โมเดล `model.pkl` และข้อมูล `complaints.csv` เพราะทั้งสองไม่อยู่ใน Git การเก็บรุ่นของข้อมูลเป็นหน้าที่ของ DVC และการเก็บรุ่นของโมเดลเป็นหน้าที่ของ Model Registry ใน MLflow ซึ่งเป็นหัวข้อถัดไปของวิชา

---

## 3. Git ช่วยงาน ML ตรงไหน

| สถานการณ์ในงาน ML | Git ตอบด้วย | LAB |
|---|---|---|
| ลองแก้โค้ดแล้วรันไม่ผ่าน | `git restore` | 1 |
| เผลอเลือกไฟล์ข้อมูลเข้า commit | `git restore --staged` | 1 |
| ต้องยืนยันตัวเลขที่เคยรายงาน | `git checkout <commit>` แล้วรันซ้ำ | 1 |
| ทดลองโมเดลแล้วไม่ใช้ ยังไม่ได้ push | `git reset` | 2 |
| รุ่นที่ผิดถูก push ไปแล้ว | `git revert` | 3 |
| ต้องบอกได้ว่ารุ่นใดคือรุ่นที่ใช้ | `git tag` | 3 |

สิ่งที่ Git **ไม่ได้** ช่วย: การย้อนโค้ดไม่ได้ย้อนโมเดลที่กำลังให้บริการอยู่ ในวิชานี้เรายังไม่ได้นำโมเดลขึ้นให้บริการ เมื่อถึงหัวข้อ deploy การ rollback จะรวมถึงการเปลี่ยนรุ่นของโมเดลที่ระบบใช้งานด้วย

---

## 4. สถานการณ์ของสัปดาห์นี้: "รุ่นที่ปล่อยไปแล้วผิด"

> หลังจบ Week 03 โมเดลบน `main` ได้ recall 0.843 ทีมยังอยากได้ผลที่ดีกว่านี้
>
> สัปดาห์นี้คุณลองหลายอย่าง: เพิ่ม feature ใหม่ เปลี่ยนเป็น DecisionTree และเพิ่มคอลัมน์ `refund_approved` การทดลองบางอย่างพังตั้งแต่ยังไม่ได้ commit บางอย่างดูดีจนคุณ push ขึ้น `main` ไปแล้ว
>
> สองวันต่อมา พี่เลี้ยงพบว่า `refund_approved` ถูกกรอกหลังจากคำร้องถูกจัดว่าเร่งด่วนแล้ว รุ่นที่อยู่บน `main` ตอนนี้จึงใช้งานจริงไม่ได้ และเพื่อนในทีมดึงรุ่นนี้ไปแล้ว
>
> ระหว่างนั้น หัวหน้าทีมบริการลูกค้าขอให้ยืนยันอีกครั้งว่า รุ่นแรกที่รายงานไว้ได้ 0.880 จริงหรือไม่

LAB 1 จัดการความผิดพลาดที่ยังไม่ได้ commit และยืนยันผลรุ่นเก่า LAB 2 จัดการ commit ที่ยังอยู่ในเครื่อง LAB 3 จัดการรุ่นที่ push ไปแล้ว

---

## LAB 1 · คืนไฟล์ ถอนไฟล์ และย้อนไปดูรุ่นเก่า

**สถานการณ์ ก** เพิ่ม feature ใหม่แล้วโค้ดรันไม่ผ่าน ยังไม่ได้ commit

**สถานการณ์ ข** พิมพ์ `git add .` แล้วไฟล์ตัวอย่างข้อมูลติดเข้า staging area

**สถานการณ์ ค** ต้องพิสูจน์ว่ารุ่นท้าย Week 02 ได้ accuracy 0.880 จริง

**ผลที่ต้องได้** `git status` ขึ้น `working tree clean` และรันโค้ดรุ่นเก่าได้ 0.880 แล้วกลับมาที่ `main` ได้

เริ่มที่โฟลเดอร์ `/workspace/complaint-urgency` บน branch `main`

**ข้อควรระวังตลอดสัปดาห์นี้** ปิดแท็บ `train.py` ใน JupyterLab ก่อนใช้คำสั่งที่เขียนทับไฟล์ ได้แก่ `git restore`, `git checkout`, `git reset --hard`, `git revert` และ `curl -fo train.py` แล้วเปิดใหม่เมื่อจะแก้ และเตรียม token ไว้ เพราะ `git push` ใน LAB 3 จะถาม token ใหม่ถ้า container เคยหยุดทำงาน

ถ้าสร้าง container ใหม่จนโฟลเดอร์นี้หาย ให้ `git clone` repository ของตัวเองลงมาอีกครั้งตาม Week 02 LAB 1 ขั้นที่ 10 แล้วสร้างข้อมูลด้วย `python make_data.py`

### ขั้นที่ 1 ตรวจจุดเริ่มต้น

```bash
cd /workspace/complaint-urgency
git status
python train.py
```

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

```text
accuracy = 0.854
recall = 0.843
```

### ขั้นที่ 2 สถานการณ์ ก: เพิ่ม feature แล้วโค้ดพัง

คุณคิดว่าจำนวนวันนับจากวันสั่งซื้อน่าจะช่วยโมเดล จึงเพิ่มชื่อคอลัมน์เข้าไปโดยยังไม่ได้ตรวจว่ามีในข้อมูล

เปิด `train.py` เพิ่ม `, "days_since_order"` ท้ายรายการ `FEATURES` แล้วกด `Ctrl+S`

```python
FEATURES = ["order_value", "days_late", "prev_complaints",
            "contact_count", "message_length", "is_vip", "days_since_order"]
```

![ภาพเคลื่อนไหว python train.py ขึ้น KeyError แล้ว git status เห็น modified จากนั้น git restore train.py และรันผ่านอีกครั้ง](assets/lab1-a-restore.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ที่พิมพ์คำสั่งจริงใน `devtools` แถบคำแนะนำเพิ่มเข้าไปภายหลัง ครอบคลุมขั้นที่ 2 ถึง 4 (14 วินาที วนซ้ำ)*

```bash
python train.py
```

บรรทัดสุดท้ายของข้อความ error

```text
KeyError: "['days_since_order'] not in index"
```

ข้อมูลไม่มีคอลัมน์นี้ โค้ดจึงรันไม่ผ่าน

### ขั้นที่ 3 ดูก่อนว่าแก้อะไรไป

```bash
git status
git diff
```

```text
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   train.py
```

```text
-            "contact_count", "message_length", "is_vip"]
+            "contact_count", "message_length", "is_vip", "days_since_order"]
```

`git status` บอกคำสั่งที่ใช้ทิ้งการแก้ไขไว้ในวงเล็บแล้ว: `git restore <file>`

### ขั้นที่ 4 คืนไฟล์ด้วย `git restore`

ปิดแท็บ `train.py` ใน JupyterLab ก่อน แล้วสั่ง

```bash
git restore train.py
git status
python train.py
```

```text
nothing to commit, working tree clean
```

```text
accuracy = 0.854
recall = 0.843
```

ไฟล์กลับเป็นรุ่นของ commit ล่าสุด การแก้ที่ทิ้งไปกู้คืนไม่ได้ จึงควรดู `git diff` ก่อนสั่ง `git restore` ทุกครั้ง

### ขั้นที่ 5 สถานการณ์ ข: เผลอ add ไฟล์ข้อมูล

คุณตัดข้อมูล 50 แถวแรกออกมาดู แล้วใช้ `git add .` ซึ่งเลือกทุกไฟล์ในโฟลเดอร์

![ภาพเคลื่อนไหว git add . แล้ว git status เห็น complaints_sample.csv ใน staging จากนั้น git restore --staged และ git status](assets/lab1-b-unstage.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 5 และ 6 (12 วินาที วนซ้ำ)*

```bash
head -51 complaints.csv > complaints_sample.csv
git add .
git status
```

```text
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	new file:   complaints_sample.csv
```

`.gitignore` กันไว้เฉพาะชื่อ `complaints.csv` ไฟล์ชื่อใหม่จึงหลุดเข้า staging area ถ้า commit ตอนนี้ ข้อมูลลูกค้าจะเข้าไปอยู่ในประวัติ

### ขั้นที่ 6 ถอนไฟล์ด้วย `git restore --staged`

```bash
git restore --staged complaints_sample.csv
git status
rm complaints_sample.csv
```

```text
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	complaints_sample.csv
```

ไฟล์ออกจาก staging area แต่ยังอยู่ในโฟลเดอร์ เราลบทิ้งด้วย `rm` เพราะไม่ใช้แล้ว แนวปฏิบัติที่ปลอดภัยกว่า `git add .` คือระบุชื่อไฟล์ และดู `git status` ก่อน commit ทุกครั้ง

### ขั้นที่ 7 สถานการณ์ ค: ย้อนไปที่รุ่นท้าย Week 02

หา commit ที่มีข้อความ `Put days_late back: accuracy returns to 0.880` จากประวัติ

![ภาพเคลื่อนไหว git checkout f1f4b8a ขึ้น detached HEAD แล้ว python train.py ได้ 0.880 และ git switch main](assets/lab1-c-old-commit.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 7 และ 8 (12 วินาที วนซ้ำ)*

```bash
git log --oneline
```

บรรทัดที่ต้องหา (กด `q` เพื่อออกจากรายการ)

```text
f1f4b8a Put days_late back: accuracy returns to 0.880
```

รหัส commit ในเครื่องของคุณอาจไม่ใช่ `f1f4b8a` ให้ใช้รหัสที่เห็นในเครื่องตัวเองแทนในคำสั่งถัดไป

```bash
git checkout f1f4b8a
```

```text
Note: switching to 'f1f4b8a'.

You are in 'detached HEAD' state. You can look around, make experimental
changes and commit them, and you can discard any commits you make in this
state without impacting any branches by switching back to a branch.
…
HEAD is now at f1f4b8a Put days_late back: accuracy returns to 0.880
```

ข้อความยาวที่ขึ้นมาไม่ใช่ error แต่เป็นคำอธิบายว่าเรากำลังอยู่ที่ commit เก่าโดยไม่ได้อยู่บน branch ใด

### ขั้นที่ 8 รันโค้ดรุ่นเก่า แล้วกลับมา `main`

```bash
python train.py
git switch main
python train.py
```

บรรทัดสุดท้ายของการรันครั้งแรก (มีคำเตือน `ConvergenceWarning` เพราะรุ่นนั้นยังไม่ปรับสเกล)

```text
accuracy = 0.880
```

```text
Previous HEAD position was f1f4b8a Put days_late back: accuracy returns to 0.880
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

```text
accuracy = 0.854
recall = 0.843
```

คำตอบสำหรับหัวหน้าทีมบริการลูกค้า: รุ่นท้าย Week 02 ได้ 0.880 จริง และพิสูจน์ซ้ำได้ เพราะโค้ดของรุ่นนั้นอยู่ใน Git และตั้ง `random_state` ไว้

**ถ้าไม่ได้ผลตามนี้**

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| หลัง `git restore` ไฟล์ในแท็บยังเป็นของเดิม | แท็บ `train.py` เปิดค้างอยู่ ให้ปิดแล้วเปิดใหม่ ถ้าขึ้นกล่อง **File Changed** ให้กด **Revert** |
| `error: pathspec 'f1f4b8a' did not match` | รหัส commit ในเครื่องคุณไม่ใช่ค่านี้ ให้ใช้รหัสจากผลของ `git log` |
| `git switch main` ขึ้น `Your local changes would be overwritten` | มีไฟล์ถูกแก้ระหว่างอยู่ที่ commit เก่า ให้สั่ง `git restore .` แล้วลองใหม่ |
| `git status` ขึ้น `HEAD detached at …` | ยังไม่ได้กลับมาที่ branch ให้สั่ง `git switch main` |

---

## LAB 2 · ถอย commit ที่ยังไม่ได้ push ด้วย reset

**สถานการณ์** คุณลองเปลี่ยนเป็น DecisionTree บน `main` โดยลืมแยก branch และ commit ไปแบบรีบ ๆ ตอนแรกคุณอยากเก็บผลการทดลองไว้ให้ทีมดู จึงแก้ commit ให้เรียบร้อยด้วย `--soft` เมื่อทีมดูผลแล้วตัดสินใจไม่ใช้ จึงถอดออกด้วย `--hard` ทั้งหมดนี้ยังอยู่ในเครื่อง ไม่ได้ push

**ผลที่ต้องได้** ประวัติของ `main` ไม่มี commit ของ DecisionTree และ `python train.py` กลับมาได้ 0.854 / 0.843

### ขั้นที่ 1 ลอง DecisionTree

ปิดแท็บ `train.py` แล้วดึงไฟล์ [`train_v9_tree_overfit.py`](starter/train_v9_tree_overfit.py) มาแทนที่ `train.py` ไฟล์นี้เปลี่ยนโมเดลเป็น `DecisionTreeClassifier(random_state=42)` และพิมพ์ accuracy บนชุดเทรนเพิ่มอีกหนึ่งบรรทัด

```bash
curl -fo train.py https://raw.githubusercontent.com/Tuchsanai/MLOps/main/week04/starter/train_v9_tree_overfit.py
python train.py
```

```text
train accuracy = 1.000
accuracy = 0.802
recall = 0.578
```

### ขั้นที่ 2 commit แบบรีบ

![ภาพเคลื่อนไหว git add train.py แล้ว git commit ข้อความ wip จากนั้น git reset --soft HEAD~1 และ git status](assets/lab2-a-soft.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 2 และ 3 (12 วินาที วนซ้ำ)*

```bash
git add train.py
git commit -m "wip"
git status --short
git log --oneline -3
```

```text
[main 640d4e0] wip
 1 file changed, 4 insertions(+), 4 deletions(-)
```

```text
 M result.txt
```

```text
640d4e0 (HEAD -> main) wip
2a40b16 (origin/main, origin/HEAD) Merge pull request #1 from student/exp/oversample
4cd0187 Remove leakage: use class_weight balanced instead of oversampling
```

commit นี้มีปัญหา 2 อย่าง: ข้อความ `wip` ไม่บอกอะไร และลืม `result.txt` (` M` คือไฟล์ที่แก้แล้วแต่ไม่ได้อยู่ใน commit) โค้ดกับผลจึงไม่ได้อยู่ด้วยกัน

### ขั้นที่ 3 ถอย commit โดยเก็บงานไว้ด้วย `--soft`

```bash
git reset --soft HEAD~1
git status
```

```text
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   train.py

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   result.txt
```

commit `wip` หายจากประวัติ แต่การแก้ `train.py` ยังอยู่ใน staging area เหมือนตอนก่อน commit

### ขั้นที่ 4 commit ใหม่ให้ครบ

![ภาพเคลื่อนไหว git add result.txt แล้ว git commit ข้อความใหม่ จากนั้น git reset --hard HEAD~1 และ git log](assets/lab2-b-hard.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 4 และ 5 (14 วินาที วนซ้ำ)*

```bash
git add result.txt
git commit -m "Try DecisionTree without depth limit"
```

```text
[main 90d304a] Try DecisionTree without depth limit
 2 files changed, 6 insertions(+), 6 deletions(-)
```

### ขั้นที่ 5 อ่านผล แล้วทิ้งการทดลองด้วย `--hard`

กลับไปดูผลของขั้นที่ 1: บนชุดเทรนได้ 1.000 แต่บนชุดทดสอบได้ 0.802 และ recall ลดจาก 0.843 เหลือ 0.578 โมเดลนี้ overfit และแย่กว่า `main` ทีมตัดสินใจไม่ใช้

ปิดแท็บ `train.py` ก่อน แล้วสั่ง

```bash
git reset --hard HEAD~1
git log --oneline -2
```

```text
HEAD is now at 2a40b16 Merge pull request #1 from student/exp/oversample
```

```text
2a40b16 (HEAD -> main, origin/main, origin/HEAD) Merge pull request #1 from student/exp/oversample
4cd0187 Remove leakage: use class_weight balanced instead of oversampling
```

`--hard` ถอย commit และเขียนทับไฟล์กลับเป็นรุ่นของ `2a40b16` ด้วย

### ขั้นที่ 6 ตรวจว่ากลับมารุ่นเดิม

```bash
git status
python train.py
```

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

```text
accuracy = 0.854
recall = 0.843
```

### ขั้นที่ 7 ตาข่ายนิรภัย: `git reflog`

```bash
git reflog -4
```

```text
2a40b16 (HEAD -> main, origin/main, origin/HEAD) HEAD@{0}: reset: moving to HEAD~1
90d304a HEAD@{1}: commit: Try DecisionTree without depth limit
2a40b16 (HEAD -> main, origin/main, origin/HEAD) HEAD@{2}: reset: moving to HEAD~1
640d4e0 HEAD@{3}: commit: wip
```

`reflog` บันทึกทุกตำแหน่งที่ HEAD เคยอยู่ในเครื่องนี้ commit `90d304a` ที่เพิ่งถอดออกยังอยู่ในรายการ ถ้าสั่ง `reset --hard` ผิด เรากลับไปได้ด้วย `git reset --hard 90d304a` (ไม่ต้องสั่งใน LAB นี้) รายการนี้อยู่ในเครื่องเท่านั้นและถูกล้างเมื่อเวลาผ่านไป จึงไม่ใช่ที่เก็บงาน และกู้ได้เฉพาะสิ่งที่เคย commit แล้ว

**ถ้าไม่ได้ผลตามนี้**

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| `curl` ขึ้น `404` | พิมพ์ URL ผิด ให้คัดลอกคำสั่งทั้งบรรทัด |
| หลัง `--soft` ไม่เห็น `train.py` ใต้ `Changes to be committed` | ใช้ `--hard` ไปแล้ว งานถูกลบ ให้ทำขั้นที่ 1 ใหม่ |
| `fatal: ambiguous argument 'HEAD…'` | พิมพ์เครื่องหมาย `~` ผิด ให้สลับแป้นเป็นภาษาอังกฤษ แล้วกด `Shift` พร้อมปุ่มใต้ `Esc` หรือคัดลอกคำสั่งไปวาง |
| หน้าจอค้างและขึ้นเครื่องหมาย `>` | พิมพ์ `` ` `` แทน `~` (ลืมกด `Shift`) ให้กด `Ctrl+C` แล้วพิมพ์ใหม่ |
| หลัง `--hard` สถานะขึ้น `Your branch is behind 'origin/main'` | ถอยเกินไปถึง commit ที่ push แล้ว ให้สั่ง `git pull` เพื่อกลับมา |

---

## LAB 3 · ย้อนรุ่นที่ push แล้วด้วย revert และติด tag

**สถานการณ์ ก** รุ่นที่ใช้ `refund_approved` ถูก push ขึ้น `main` ไปแล้ว และเพื่อนดึงไปแล้ว ภายหลังพบว่าคอลัมน์นี้ทำให้คำตอบหลุดเข้า feature

**สถานการณ์ ข** ทีมตกลงใช้รุ่นที่ได้ recall 0.843 และต้องการให้ทุกคนอ้างถึงรุ่นนี้ได้ตรงกัน

**ผลที่ต้องได้** `git log` มีทั้ง commit ที่ผิดและ commit `Revert` ผลกลับเป็น 0.854 / 0.843 และมี tag `v1.0` บน GitHub

### ขั้นที่ 1 สถานการณ์ ก: เพิ่ม `refund_approved` แล้ว push

ปิดแท็บ `train.py` แล้วดึงไฟล์ [`train_v10_refund_leak.py`](starter/train_v10_refund_leak.py) มาแทนที่ `train.py` ไฟล์นี้ต่างจากรุ่นบน `main` จุดเดียว คือเพิ่ม `"refund_approved"` ท้ายรายการ `FEATURES`

```bash
curl -fo train.py https://raw.githubusercontent.com/Tuchsanai/MLOps/main/week04/starter/train_v10_refund_leak.py
python train.py
git add train.py result.txt
git commit -m "Add refund_approved as a feature"
git push
```

```text
accuracy = 0.962
recall = 0.951
```

ทุกคนดีใจกับตัวเลขนี้ และรุ่นนี้ขึ้นไปอยู่บน GitHub แล้ว

### ขั้นที่ 2 สองวันต่อมา: พบว่ารุ่นนี้ผิด

พี่เลี้ยงตรวจที่มาของคอลัมน์แล้วพบว่า `refund_approved` ถูกกรอกหลังจากคำร้องถูกจัดว่าเร่งด่วน (หัวข้อ 2.3) ต้องเอารุ่นนี้ออกจาก `main`

![ภาพเคลื่อนไหว git log เห็น commit ที่ผิดอยู่บนสุด แล้ว git revert HEAD กด Ctrl+X ออกจาก nano จากนั้น cat result.txt และ git log](assets/lab3-a-revert.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 2 ถึง 4 (19 วินาที วนซ้ำ) รหัส commit ในภาพต่างจากในข้อความ เพราะบันทึกคนละรอบ ให้เทียบข้อความของ commit แทน*

```bash
git log --oneline -3
```

```text
c64a626 (HEAD -> main, origin/main, origin/HEAD) Add refund_approved as a feature
2a40b16 Merge pull request #1 from student/exp/oversample
4cd0187 Remove leakage: use class_weight balanced instead of oversampling
```

ป้าย `origin/main` อยู่ที่ commit ที่ผิด แปลว่า GitHub มี commit นี้แล้ว จึงใช้ `reset` ไม่ได้ตามหลักในหัวข้อ 1.1

### ขั้นที่ 3 ย้อนด้วย `git revert`

ปิดแท็บ `train.py` ก่อน แล้วสั่ง

```bash
git revert HEAD
```

หน้าจอ `nano` เปิดขึ้นมา พร้อมข้อความของ commit ที่ Git เขียนไว้ให้แล้ว ไม่ต้องแก้อะไร กด **Ctrl+X** เพื่อออก แล้วจะได้ผลนี้

```text
[main ee9586f] Revert "Add refund_approved as a feature"
 2 files changed, 3 insertions(+), 3 deletions(-)
```

Git สร้าง commit ใหม่ที่ทำตรงข้ามกับ commit ล่าสุด หน้าจอ `nano` เปิดเพราะ commit ใหม่ต้องมีข้อความ เหมือนตอนสร้าง merge commit ใน Week 03 LAB 3

### ขั้นที่ 4 ตรวจไฟล์และประวัติ

```bash
cat result.txt
git log --oneline -4
```

```text
accuracy = 0.854
recall = 0.843
```

```text
ee9586f (HEAD -> main) Revert "Add refund_approved as a feature"
c64a626 (origin/main, origin/HEAD) Add refund_approved as a feature
2a40b16 Merge pull request #1 from student/exp/oversample
4cd0187 Remove leakage: use class_weight balanced instead of oversampling
```

ทั้ง `train.py` และ `result.txt` กลับเป็นรุ่นก่อนหน้า โดยไม่ต้องเทรนใหม่ เพราะเรา commit ไฟล์ผลไว้คู่กับโค้ดมาตั้งแต่ Week 02 ประวัติยังมี commit ที่ผิดอยู่ครบ

### ขั้นที่ 5 ส่ง commit ที่ย้อนขึ้น GitHub

```bash
git push
```

`git push` ครั้งนี้เป็นการ push ปกติ และต้องจบด้วย `main -> main` เพื่อนในทีมสั่ง `git pull` แล้วได้รุ่นที่ถูกโดยไม่มีอะไรขัดกัน ข้อความของ commit `Revert "Add refund_approved as a feature"` บอกเองว่าย้อน commit ใด

### ขั้นที่ 6 สถานการณ์ ข: ติด tag ให้รุ่นที่ทีมตกลงใช้

![ภาพเคลื่อนไหว git tag -a v1.0 พร้อมข้อความ แล้ว git tag และ git log --oneline -2 เห็นป้าย tag: v1.0](assets/lab3-b-tag.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab (10 วินาที วนซ้ำ)*

```bash
git tag -a v1.0 -m "First agreed model: recall 0.843 without leakage"
git tag
git log --oneline -2
```

```text
v1.0
```

ถ้าต้องการเห็นข้อความของ tag ด้วย ใช้ `git tag -n` ซึ่งจะแสดง `v1.0            First agreed model: recall 0.843 without leakage`

```text
ee9586f (HEAD -> main, tag: v1.0, origin/main, origin/HEAD) Revert "Add refund_approved as a feature"
c64a626 Add refund_approved as a feature
```

ป้าย `tag: v1.0` ติดอยู่ที่ commit นี้ และจะไม่เลื่อนเมื่อมี commit ใหม่ (ในภาพเคลื่อนไหวยังไม่ได้ push จึงเห็น `origin/main` อยู่ที่ commit ก่อนหน้า)

### ขั้นที่ 7 ส่ง tag ขึ้น GitHub

```bash
git push origin v1.0
```

ผลต้องมีบรรทัดรูปแบบ ` * [new tag]         v1.0 -> v1.0`

เปิดหน้า repository บน GitHub คลิกที่จำนวน tag ข้างปุ่มเลือก branch (เช่น **1 Tag**) แล้วคลิกชื่อ **v1.0** จะเห็นข้อความของ tag และ commit ที่ tag ชี้อยู่ ลิงก์ของหน้านี้คือสิ่งที่ต้องส่ง ต่อจากนี้เมื่อทีมพูดถึง "รุ่น v1.0" ทุกคนหมายถึง commit เดียวกัน

**ถ้าไม่ได้ผลตามนี้**

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| เผลอพิมพ์อะไรลงไปใน `nano` | กด `Ctrl+X` แล้วกด `N` เพื่อไม่เก็บสิ่งที่พิมพ์ Git จะใช้ข้อความเดิม |
| `error: Your local changes … would be overwritten by merge` หรือ `… by revert` | มีไฟล์ที่แก้ค้างอยู่ ให้สั่ง `git restore --staged .` ตามด้วย `git restore .` แล้ว revert ใหม่ |
| `git push` ถาม `Username` แล้วขึ้น `Authentication failed` | วาง token ผิดหรือ token หมดอายุ ดู Week 02 LAB 1 |
| `fatal: tag 'v1.0' already exists` | เคยสร้างแล้ว ตรวจด้วย `git tag` |
| บน GitHub ไม่เห็น tag | ยังไม่ได้สั่ง `git push origin v1.0` |

---

## สรุปของสัปดาห์

| ความผิดพลาด | งานไปถึงไหน | คำสั่งที่ใช้ |
|---|---|---|
| เพิ่ม feature แล้วโค้ดพัง | ยังไม่ได้ `add` | `git restore` |
| ไฟล์ข้อมูลติดเข้า staging area | `add` แล้ว | `git restore --staged` |
| commit ไม่ครบ ข้อความไม่ดี | `commit` แล้ว ยังไม่ `push` | `git reset --soft` |
| โมเดล overfit ไม่ใช้ | `commit` แล้ว ยังไม่ `push` | `git reset --hard` |
| คำตอบหลุดเข้า feature | `push` แล้ว | `git revert` |

คำสั่งอีก 3 ตัวของสัปดาห์นี้ไม่ได้ย้อนงาน: `git checkout <commit>` เข้าไปดูรุ่นเก่า, `git reflog` หารหัส commit ที่ถอดออกไปแล้ว และ `git tag` ตั้งชื่อรุ่น

## สรุปหัวข้อ Git ทั้ง 3 สัปดาห์

| สัปดาห์ | คำถามของงาน ML | Git ที่ใช้ |
|---|---|---|
| 02 | โค้ดอยู่ที่ไหน ผลมาจากรุ่นใด อะไรเปลี่ยน | `clone`, `add`, `commit`, `push`, `diff`, `log`, `.gitignore` |
| 03 | ทดลองและรวมงานอย่างไรไม่ให้รุ่นหลักพัง | `branch`, `switch`, `merge`, conflict, pull request |
| 04 | รุ่นที่ผิดจะย้อนอย่างไร รุ่นใดคือรุ่นที่ใช้ | `restore`, `reset`, `revert`, `tag` |

ตลอด 3 สัปดาห์ Git เก็บรุ่นของโค้ดและผลวัดขนาดเล็ก สิ่งที่ยังไม่มีที่เก็บรุ่นคือข้อมูลและไฟล์โมเดล ซึ่งเป็นหัวข้อถัดไปของวิชา

## สิ่งที่ต้องส่ง

1. ลิงก์หน้า tag `v1.0` บน GitHub
2. ภาพหน้าจอผลของ `git log --oneline -6` ที่เห็น commit `Revert` และป้าย `tag: v1.0`
3. คำตอบสั้น ๆ 2 ข้อ: (ก) ทำไม LAB 3 จึงใช้ `revert` แทน `reset` (ข) `refund_approved` ผิดตรงไหน ทั้งที่ทำให้ผลดีขึ้น

## อ้างอิง

- Git, [git-restore](https://git-scm.com/docs/git-restore), [git-reset](https://git-scm.com/docs/git-reset), [git-revert](https://git-scm.com/docs/git-revert), [git-reflog](https://git-scm.com/docs/git-reflog) และ [git-tag](https://git-scm.com/docs/git-tag)
- scikit-learn, [Common pitfalls: data leakage](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage)

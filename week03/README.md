# Week 03 — branch, merge และ pull request ในงาน ML

**Machine Learning Operations (MLOps)** · Git สำหรับงาน ML สัปดาห์ที่ 2 จาก 3

สัปดาห์นี้ผู้เรียนจะทดลองปรับโมเดลบน **branch** แยก รวมงานกลับด้วย **merge** แก้ **conflict** เมื่อสองคนแก้บรรทัดเดียวกัน และใช้ **pull request** เป็นด่านตรวจก่อนโมเดลรุ่นใหม่เข้า `main`

ทุก LAB ทำต่อจาก repository `complaint-urgency` ของ [Week 02](../week02/README.md) ใน container `devtools` พิมพ์คำสั่งใน **Terminal ของ JupyterLab** ที่ `localhost:8885/lab`

ข้อมูล ณ วันที่ 9 ธันวาคม 2026 · ผลลัพธ์ของคำสั่งในบทนี้ได้จากการรันจริงใน image `tuchsanai/devtools:2569_2` (git 2.56.1, scikit-learn 1.9.1) · ภาพหน้า GitHub เป็นภาพหน้าจอจริงจาก pull request ทดสอบ เปลี่ยนชื่อบัญชีเป็น `student` · ภาพเคลื่อนไหวของ Terminal ใช้ธีมสีเข้มเพื่อให้อ่านง่าย หน้าจอของผู้เรียนเป็นพื้นขาวตามค่าเริ่มต้น ข้อความที่แสดงเหมือนกัน · คำสั่ง `git push` และ `git pull` ในบทนี้เขียนตามรูปแบบผลลัพธ์มาตรฐานของ Git และยังไม่ได้บันทึกภาพจากเครื่องจริง

> **สไลด์ประกอบการสอน:** [Week03_Git_Slides.html](Week03_Git_Slides.html) (100 หน้า · Single-file HTML เปิดในเบราว์เซอร์ได้ทันที · ลูกศรเปลี่ยนหน้า · ปุ่ม O เปิดสารบัญ · คลิกภาพเพื่อขยาย)

## ลำดับของบท

| ส่วน | เรื่อง | ผลที่ต้องได้ |
|---|---|---|
| [1](#1-ทฤษฎี-git) | ทฤษฎี Git | อธิบาย branch, HEAD, merge สองแบบ, conflict และ pull request ได้ |
| [2](#2-ทฤษฎี-mlops-ทดลองอย่างไรไม่ให้ของที่ใช้อยู่พัง) | ทฤษฎี MLOps | อธิบายได้ว่าทำไม accuracy อย่างเดียวไม่พอ และ data leakage คืออะไร |
| [3](#3-git-ช่วยงาน-ml-ตรงไหน) | Git ช่วยงาน ML ตรงไหน | จับคู่ปัญหา ML กับคำสั่ง Git ได้ |
| [4](#4-สถานการณ์ของสัปดาห์นี้-สองคนแก้โมเดลเดียวกัน) | สถานการณ์ของสัปดาห์นี้ | เข้าใจโจทย์ก่อนลงมือ |
| [LAB 1](#lab-1--ทดลองบน-branch-แล้ว-merge-กลับ) | `branch`, `switch`, `merge` | `main` มีทั้งการปรับสเกล การวัด recall และเอกสารของเพื่อน |
| [LAB 2](#lab-2--แก้-conflict-และตรวจงานด้วย-pull-request) | conflict, `push` branch, pull request, `pull` | แก้ conflict ได้ และ pull request ที่ตรวจแล้วถูก merge เข้า `main` |

---

## 1. ทฤษฎี Git

### 1.1 branch คือป้ายที่ชี้ไปยัง commit

ใน Week 02 ทุก commit ต่อกันเป็นสายเดียวบน `main` คำว่า `main` คือชื่อของ **branch** และ branch คือป้ายชื่อที่ชี้ไปยัง commit หนึ่งตัว

```text
af1c8f3 ── ed212b4 ── bfc8b3e ── b0a5430 ── f1f4b8a
                                              ▲
                                             main
```

เมื่อเรา commit ใหม่ ป้ายของ branch ที่เราอยู่จะเลื่อนตามไปที่ commit ใหม่ การสร้าง branch จึงเป็นแค่การเพิ่มป้ายอีกหนึ่งใบ ไม่ได้คัดลอกไฟล์

### 1.2 HEAD บอกว่าเราอยู่บน branch ใด

**HEAD** คือตัวชี้ที่บอกว่าตอนนี้เราทำงานอยู่บน branch ใด commit ใหม่จะไปต่อท้าย branch ที่ HEAD ชี้อยู่

```text
af1c8f3 ── … ── f1f4b8a ── b37feed
                   ▲          ▲
                  main   fix/scaling ◄── HEAD
```

ชื่อ branch และรหัส commit ในแผนภาพของบทนี้คืองานที่จะทำจริงใน LAB ในภาพนี้เราอยู่บน `fix/scaling` commit `b37feed` จึงอยู่บน branch นี้เท่านั้น ส่วน `main` ยังชี้ที่ `f1f4b8a` เหมือนเดิม

| คำสั่ง | ทำอะไร |
|---|---|
| `git branch` | แสดงรายชื่อ branch เครื่องหมาย `*` คือ branch ที่ HEAD ชี้อยู่ |
| `git switch <ชื่อ>` | ย้าย HEAD ไป branch นั้น ไฟล์ในโฟลเดอร์จะเปลี่ยนเป็นรุ่นของ branch นั้น |
| `git switch -c <ชื่อ>` | สร้าง branch ใหม่ที่ commit ปัจจุบัน แล้วย้ายไปทันที |
| `git branch -d <ชื่อ>` | ลบป้ายของ branch ที่รวมแล้ว commit ยังอยู่ครบ |

### 1.3 merge แบบ fast-forward

**merge** คือการนำงานของอีก branch เข้ามารวมกับ branch ที่เราอยู่ ถ้า `main` ไม่มี commit ใหม่เลยตั้งแต่แยก branch ออกไป Git แค่เลื่อนป้าย `main` ไปข้างหน้า เรียกว่า **fast-forward**

```text
ก่อน   … ── f1f4b8a ── b37feed            หลัง   … ── f1f4b8a ── b37feed
               ▲          ▲                                         ▲
              main   fix/scaling                           main, fix/scaling
```

ไม่มี commit ใหม่เกิดขึ้น ประวัติยังเป็นเส้นตรง

### 1.4 merge แบบ 3-way

ถ้าทั้งสอง branch มี commit ของตัวเองหลังจุดที่แยกกัน Git เลื่อนป้ายเฉย ๆ ไม่ได้ จึงสร้าง **merge commit** ที่มี commit ก่อนหน้าสองตัว

```text
            ┌── 1cf15f8 ───────────┐
b37feed ────┤   (วัด recall)        ├── 37100a4 (merge commit)
            └── 3023e05 ───────────┘        ▲
                (เอกสารของเพื่อน)           main
```

ชื่อ 3-way มาจากการที่ Git เทียบ 3 จุด คือปลายของสอง branch และ commit ร่วมตัวล่าสุด ถ้าสองฝั่งแก้คนละไฟล์หรือคนละส่วนของไฟล์ Git รวมให้เอง

### 1.5 conflict เกิดเมื่อสองฝั่งแก้บรรทัดเดียวกัน

ถ้าสอง branch แก้ **บรรทัดเดียวกัน** เป็นคนละแบบ Git ไม่รู้ว่าควรเก็บแบบใด จึงหยุดและใส่เครื่องหมายไว้ในไฟล์ให้เราตัดสิน

```text
<<<<<<< HEAD
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
=======
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
>>>>>>> exp/test-size-30
```

| ส่วน | ความหมาย |
|---|---|
| ระหว่าง `<<<<<<< HEAD` กับ `=======` | ของ branch ที่เราอยู่ |
| ระหว่าง `=======` กับ `>>>>>>> exp/test-size-30` | ของ branch ที่กำลังรวมเข้ามา |

วิธีแก้มี 3 ขั้น: แก้ไฟล์ให้เหลือเนื้อหาที่ต้องการและลบเครื่องหมายทั้งสามบรรทัด, `git add` ไฟล์นั้น, แล้ว `git commit`

### 1.6 remote branch และ pull request

branch ที่สร้างในเครื่องยังไม่อยู่บน GitHub จนกว่าจะ `git push` branch นั้นขึ้นไป

**pull request** คือคำขอบน GitHub ให้รวม branch หนึ่งเข้ากับอีก branch หนึ่ง ก่อนรวม คนในทีมเปิดดูได้ว่าบรรทัดใดเปลี่ยน เขียนความเห็นที่บรรทัดนั้น และขอให้แก้ pull request จึงเป็นด่านตรวจก่อนงานเข้า `main`

| คำสั่งหรือปุ่ม | ทำอะไร |
|---|---|
| `git push -u origin <ชื่อ>` | ส่ง branch ขึ้น GitHub ครั้งแรก และจำไว้ว่า branch นี้คู่กับ branch บน GitHub |
| **Compare & pull request** | เปิด pull request จาก branch ที่เพิ่ง push |
| **Files changed** | ดูความต่างของทุกไฟล์ และเขียนความเห็นรายบรรทัด |
| **Merge pull request** | รวม branch เข้า `main` บน GitHub |
| `git pull` | ดึง commit ใหม่จาก GitHub ลงมารวมในเครื่อง |

---

## 2. ทฤษฎี MLOps: ทดลองอย่างไรไม่ให้ของที่ใช้อยู่พัง

### 2.1 การทดลองหนึ่งแนว = หนึ่ง branch

งาน ML คือการทดลองซ้ำ: ลองปรับข้อมูล ลองโมเดลใหม่ ลองตัววัดใหม่ ส่วนใหญ่ได้ผลไม่ดีกว่าเดิม ถ้าทดลองบน `main` ตรง ๆ รุ่นที่ใช้ได้จะปนกับรุ่นที่ยังไม่รู้ผล

แนวปฏิบัติคือให้ `main` เป็นรุ่นที่ทีมยอมรับแล้วเสมอ การทดลองแต่ละแนวอยู่บน branch ของตัวเอง ได้ผลดีจึง merge กลับ ได้ผลไม่ดีก็ทิ้ง branch นั้นไปโดย `main` ไม่ถูกแตะ

### 2.2 accuracy อย่างเดียวหลอกเราได้

โมเดลบน `main` ตอนจบ Week 02 (`test_size=0.2` ยังไม่ปรับสเกล) ได้ accuracy 0.880 ฟังดูดี แต่ในชุดทดสอบ 400 เรื่อง มีคำร้องเร่งด่วนจริง 80 เรื่อง

| ตัววัด | ถามว่า | ค่าของโมเดลตอนจบ Week 02 |
|---|---|---|
| accuracy | ทำนายถูกกี่เรื่องจากทั้งหมด | 0.880 |
| recall | คำร้องเร่งด่วนจริง 80 เรื่อง โมเดลจับได้กี่เรื่อง | 0.637 (จับได้ 51 พลาด 29) |

โมเดลที่ตอบ "ไม่เร่งด่วน" ทุกเรื่องได้ accuracy ถึง 0.800 เพราะคำร้องส่วนใหญ่ไม่เร่งด่วน เมื่อข้อมูลสองกลุ่มมีจำนวนต่างกันมาก (**ข้อมูลไม่สมดุล**) เราต้องดูตัววัดที่ตรงกับเป้าของงาน งานนี้ต้องการไม่ให้คำร้องเร่งด่วนหลุด จึงต้องดู **recall**

### 2.3 data leakage: ผลดีเพราะโมเดลเห็นคำตอบล่วงหน้า

**Data leakage** คือการที่ข้อมูลของชุดทดสอบหลุดเข้าไปในการเทรน ผลวัดจึงสูงกว่าที่จะได้เมื่อใช้งานจริง

ตัวอย่างที่ใช้ใน LAB 2: เพื่อนแก้ปัญหาข้อมูลไม่สมดุลด้วยการคัดลอกแถวคำร้องเร่งด่วนเพิ่มอีก 3 ชุด (รวมเป็น 4 เท่าของเดิม) แต่ทำ **ก่อน** แบ่ง train/test

```text
ทำผิดลำดับ   ข้อมูล ──► คัดลอกแถวเร่งด่วน ──► แบ่ง train/test     แถวเดียวกันอยู่ทั้งสองฝั่ง
ทำถูกลำดับ   ข้อมูล ──► แบ่ง train/test ──► ปรับเฉพาะฝั่ง train     ชุดทดสอบไม่ถูกแตะ
```

| วิธี | accuracy | recall |
|---|---|---|
| โมเดลบน `main` ตอนเริ่ม LAB 2 (ปรับสเกลแล้ว `test_size=0.25`) | 0.882 | 0.627 |
| คัดลอกแถวก่อนแบ่งข้อมูล + RandomForest (รั่ว) | 0.937 | 0.991 |
| ใช้ `class_weight="balanced"` ไม่คัดลอกแถว (ไม่รั่ว) | 0.854 | 0.843 |

ตัวเลขของโมเดลบน `main` ในตารางนี้ต่างจากหัวข้อ 2.2 เล็กน้อย เพราะระหว่างทางเราจะปรับสเกลใน LAB 1 และเปลี่ยน `test_size` ใน LAB 2

ตัวเลข 0.991 ไม่ใช่ความสามารถของโมเดล แต่เป็นผลจากการที่โมเดลเคยเห็นแถวเดียวกับในชุดทดสอบมาแล้ว สัญญาณเตือนคือผลที่ดีขึ้นมากผิดปกติจากการแก้เพียงไม่กี่บรรทัด

### 2.4 ไฟล์ผลที่สร้างจากโค้ด ไม่ต้องแก้ด้วยมือ

`result.txt` ถูกเขียนโดย `train.py` ถ้าไฟล์นี้เกิด conflict เราไม่เลือกตัวเลขด้วยมือ ให้แก้ `train.py` ให้ถูกก่อน แล้วรันใหม่ ไฟล์ผลจะถูกสร้างใหม่ตรงกับโค้ดเสมอ

---

## 3. Git ช่วยงาน ML ตรงไหน

| สิ่งที่ต้องการในงาน ML | Git ตอบด้วย | LAB |
|---|---|---|
| ทดลองโดยไม่ทำให้รุ่นที่ใช้อยู่เสียหาย | branch ต่อหนึ่งการทดลอง | 1 |
| นำการทดลองที่ได้ผลเข้ารุ่นหลัก | `git merge` | 1 |
| รวมงานของหลายคนที่ทำพร้อมกัน | merge แบบ 3-way | 1 |
| สองคนตั้งค่าไม่ตรงกัน | conflict บังคับให้ทีมตัดสิน | 2 |
| ตรวจหาความผิดพลาดก่อนโมเดลเข้ารุ่นหลัก | pull request และความเห็นรายบรรทัด | 2 |

สิ่งที่ Git **ไม่ได้** ช่วย: Git แสดงว่าบรรทัดใดเปลี่ยน แต่ไม่บอกว่าการเปลี่ยนนั้นถูกหลัก ML หรือไม่ data leakage ใน LAB 2 ถูกพบเพราะมีคนอ่านโค้ด ไม่ใช่เพราะ Git เตือน

---

## 4. สถานการณ์ของสัปดาห์นี้: "สองคนแก้โมเดลเดียวกัน"

> หัวหน้าทีมบริการลูกค้าแจ้งว่า โมเดลที่รายงานว่าได้ accuracy 0.880 ปล่อยคำร้องเร่งด่วนหลุดไปเกินหนึ่งในสาม
>
> พี่เลี้ยงให้คุณกับเพื่อนฝึกงานช่วยกันแก้ โดยมีเงื่อนไขข้อเดียว: โมเดลบน `main` ต้องใช้งานได้ตลอดเวลา
>
> งานของคุณคือแก้คำเตือน `ConvergenceWarning` ที่ค้างมาจากสัปดาห์ก่อน และเพิ่มการวัด recall ส่วนเพื่อนจะเขียนเอกสารอธิบายข้อมูล แล้วลองวิธีเพิ่ม recall

ใน LAB ผู้เรียนคนเดียวเล่นทั้งสองบทบาท โดยสลับ branch แทนการสลับคน

---

## LAB 1 · ทดลองบน branch แล้ว merge กลับ

**สถานการณ์ ก** ต้องแก้คำเตือน `ConvergenceWarning` โดยไม่แตะรุ่นบน `main` จนกว่าจะรู้ว่าแก้แล้วได้ผล

**สถานการณ์ ข** คุณเพิ่มการวัด recall ส่วนเพื่อนเขียนเอกสารใน `README.md` ในเวลาเดียวกัน แล้วต้องรวมงานของสองคนเข้า `main`

**ผลที่ต้องได้** `git log --oneline --graph` บน `main` เห็นเส้นแยกเป็นสองทางแล้วรวมกัน และ `python train.py` พิมพ์ทั้ง accuracy และ recall โดยไม่มีคำเตือน

เริ่มที่โฟลเดอร์ `/workspace/complaint-urgency` ซึ่งอยู่ที่ commit สุดท้ายของ Week 02 (ถ้า Git ถาม token ระหว่าง LAB ให้วาง token เดิม)

**ข้อควรระวังตลอดสัปดาห์นี้** เมื่อสั่ง `git switch` หรือ `git merge` ไฟล์ในโฟลเดอร์จะเปลี่ยน แต่แท็บ `train.py` ที่เปิดค้างไว้ใน JupyterLab ยังแสดงเนื้อหาเดิม ให้ **ปิดแท็บ `train.py` ก่อนสลับ branch ทุกครั้ง** แล้วเปิดใหม่เมื่อจะแก้ ถ้า JupyterLab ขึ้นกล่อง **File Changed** ให้กด **Revert** ห้ามกด **Overwrite**

### ขั้นที่ 1 ดู branch ที่มี แล้วสร้าง branch ใหม่

![ภาพเคลื่อนไหว git branch เห็น main แล้ว git switch -c fix/scaling และ git branch อีกครั้ง](assets/lab1-a-branch-create.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ที่พิมพ์คำสั่งจริงใน `devtools` แถบคำแนะนำเพิ่มเข้าไปภายหลัง (12 วินาที วนซ้ำ)*

```bash
cd /workspace/complaint-urgency
git branch
```

```text
* main
```

มี branch เดียว และ `*` บอกว่าเราอยู่บน `main` (ถ้าหน้าจอค้างที่ `(END)` ให้กด `q`) จากนั้นสร้าง branch สำหรับการทดลอง

```bash
git switch -c fix/scaling
git branch
```

```text
Switched to a new branch 'fix/scaling'
```

```text
* fix/scaling
  main
```

ชื่อ branch ควรบอกว่าทำอะไร วิชานี้ใช้คำนำหน้า `fix/` สำหรับการแก้ปัญหา `metric/` สำหรับตัววัด `docs/` สำหรับเอกสาร และ `exp/` สำหรับการทดลองโมเดล

### ขั้นที่ 2 สถานการณ์ ก: ปรับสเกลข้อมูลเพื่อแก้คำเตือน

คำเตือนของ scikit-learn แนะนำเองว่า `You might also want to scale the data` สาเหตุคือ `order_value` มีค่าหลักพัน ขณะที่ `is_vip` มีค่า 0 หรือ 1

เปิด `train.py` แก้ 2 จุด แล้วกด `Ctrl+S`

เพิ่ม 2 บรรทัดต่อจากบรรทัด import เดิม

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
```

เปลี่ยนบรรทัดสร้างโมเดล

```python
model = make_pipeline(StandardScaler(), LogisticRegression())
```

![ภาพเคลื่อนไหว python train.py ไม่มีคำเตือนแล้ว git add git commit และ git log --oneline --graph --all](assets/lab1-b-scaling-commit.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 2 ถึง 4 (14 วินาที วนซ้ำ)*

```bash
python train.py
```

```text
accuracy = 0.877
```

คำเตือนหายไป `StandardScaler` ปรับทุก feature ให้อยู่ในช่วงใกล้กันก่อนส่งให้โมเดล ส่วน `make_pipeline` ทำให้การปรับสเกลเรียนรู้จากชุด train เท่านั้น accuracy เปลี่ยนจาก 0.880 เป็น 0.877 ซึ่งต่างกันเพียง 1 เรื่องจาก 400 เรื่อง

ไฟล์เต็มของขั้นนี้: [`starter/train_v3_scaling.py`](starter/train_v3_scaling.py)

### ขั้นที่ 3 commit บน branch

```bash
git add train.py result.txt
git commit -m "Scale features to fix ConvergenceWarning"
```

```text
[fix/scaling b37feed] Scale features to fix ConvergenceWarning
 2 files changed, 4 insertions(+), 2 deletions(-)
```

ชื่อในวงเล็บเหลี่ยมคือ `fix/scaling` commit นี้อยู่บน branch ของเรา

### ขั้นที่ 4 ดูประวัติของทุก branch

```bash
git log --oneline --graph --all
```

```text
* b37feed (HEAD -> fix/scaling) Scale features to fix ConvergenceWarning
* f1f4b8a (origin/main, origin/HEAD, main) Put days_late back: accuracy returns to 0.880
* b0a5430 Experiment: train without days_late
* bfc8b3e Ignore data and model files, track result
* ed212b4 Add training script with fixed random_state
* af1c8f3 Initial commit
```

| ตัวเลือก | ทำอะไร |
|---|---|
| `--graph` | วาดเส้นเชื่อม commit ด้วยเครื่องหมาย `*` |
| `--all` | แสดงทุก branch ไม่ใช่เฉพาะ branch ที่เราอยู่ |

`fix/scaling` อยู่ข้างหน้า `main` หนึ่ง commit

### ขั้นที่ 5 กลับไป `main` แล้วดูว่าไฟล์เปลี่ยนตาม

![ภาพเคลื่อนไหว git switch main แล้ว cat result.txt ได้ 0.880 และ grep -c StandardScaler train.py ได้ 0](assets/lab1-c-switch-back.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab (12 วินาที วนซ้ำ)*

```bash
git switch main
cat result.txt
grep -c StandardScaler train.py
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

```text
accuracy = 0.880
```

```text
0
```

ไฟล์ในโฟลเดอร์กลับเป็นรุ่นของ `main`: ผลยังเป็น 0.880 และ `grep -c` นับคำว่า `StandardScaler` ได้ 0 บรรทัด งานบน `fix/scaling` ไม่ได้หายไป แค่อยู่บนอีก branch

### ขั้นที่ 6 merge แบบ fast-forward แล้วลบ branch

![ภาพเคลื่อนไหว git merge fix/scaling ขึ้น Fast-forward แล้ว git log และ git branch -d fix/scaling](assets/lab1-d-merge-ff.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab (12 วินาที วนซ้ำ)*

```bash
git merge fix/scaling
```

```text
Updating f1f4b8a..b37feed
Fast-forward
 result.txt | 2 +-
 train.py   | 4 +++-
 2 files changed, 4 insertions(+), 2 deletions(-)
```

คำว่า **Fast-forward** บอกว่า Git แค่เลื่อนป้าย `main` ไปที่ `b37feed` เพราะ `main` ไม่มี commit ใหม่หลังจากแยก branch จากนั้นลบ branch ที่รวมแล้ว

```bash
git branch -d fix/scaling
```

```text
Deleted branch fix/scaling (was b37feed).
```

สิ่งที่ถูกลบคือป้ายชื่อ commit `b37feed` ยังอยู่ใน `main`

### ขั้นที่ 7 สถานการณ์ ข: งานของคุณ เพิ่มการวัด recall

```bash
git switch -c metric/recall
```

เปิด `train.py` แก้ 2 จุด แล้วกด `Ctrl+S`

เปลี่ยนบรรทัด import ของ `accuracy_score`

```python
from sklearn.metrics import accuracy_score, recall_score
```

แทนที่ส่วนท้ายของไฟล์ ตั้งแต่บรรทัด `accuracy = ...` ลงไป ด้วยโค้ดนี้

```python
pred = model.predict(X_test)
accuracy = accuracy_score(y_test, pred)
recall = recall_score(y_test, pred)

joblib.dump(model, "model.pkl")
with open("result.txt", "w") as f:
    f.write(f"accuracy = {accuracy:.3f}\n")
    f.write(f"recall = {recall:.3f}\n")

print(f"accuracy = {accuracy:.3f}")
print(f"recall = {recall:.3f}")
```

![ภาพเคลื่อนไหว บน branch metric/recall รัน python train.py ได้ accuracy และ recall แล้ว git add และ git commit](assets/lab1-e-recall-branch.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab (10 วินาที วนซ้ำ)*

```bash
python train.py
git add train.py result.txt
git commit -m "Report recall next to accuracy"
```

```text
accuracy = 0.877
recall = 0.625
```

```text
[metric/recall 1cf15f8] Report recall next to accuracy
 2 files changed, 7 insertions(+), 2 deletions(-)
```

recall 0.625 ยืนยันสิ่งที่หัวหน้าทีมบริการลูกค้าแจ้ง: คำร้องเร่งด่วน 80 เรื่องในชุดทดสอบ โมเดลจับได้ 50 เรื่อง

ไฟล์เต็มของขั้นนี้: [`starter/train_v4_recall.py`](starter/train_v4_recall.py)

### ขั้นที่ 8 สถานการณ์ ข: งานของเพื่อน เขียนเอกสารข้อมูล

สลับไปเล่นบทเพื่อน (ปิดแท็บ `train.py` ก่อน) เพื่อนเริ่มงานจาก `main` เช่นกัน จึงยังไม่เห็นงาน recall ของคุณ

```bash
git switch main
git switch -c docs/data-columns
```

เปิด `README.md` ของ repository คัดลอกข้อความนี้ไปวางต่อท้ายไฟล์ แล้วกด `Ctrl+S`

```markdown

ทำนายว่าคำร้องของลูกค้าเรื่องใดเร่งด่วน

| คอลัมน์ | ความหมาย |
|---|---|
| order_value | มูลค่าคำสั่งซื้อ (บาท) |
| days_late | จำนวนวันที่ส่งของช้า |
| urgent | คำตอบ: 1 = เร่งด่วน |
```

```bash
git add README.md
git commit -m "Describe data columns in README"
git switch main
```

```text
[docs/data-columns 3023e05] Describe data columns in README
 1 file changed, 8 insertions(+)
```

ตอนนี้มีสอง branch ที่แยกจาก `main` จุดเดียวกัน และแต่ละ branch มี commit ของตัวเอง

### ขั้นที่ 9 รวมงานของสองคน

![ภาพเคลื่อนไหว git merge metric/recall แบบ Fast-forward แล้ว git merge --no-edit docs/data-columns ได้ merge commit และ git log --graph](assets/lab1-f-three-way.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 9 และ 10 (12 วินาที วนซ้ำ)*

```bash
git merge metric/recall
git merge --no-edit docs/data-columns
```

```text
Updating b37feed..1cf15f8
Fast-forward
 result.txt | 1 +
 train.py   | 8 ++++++--
 2 files changed, 7 insertions(+), 2 deletions(-)
```

```text
Merge made by the 'ort' strategy.
 README.md | 8 ++++++++
 1 file changed, 8 insertions(+)
```

การ merge ครั้งแรกเป็น fast-forward ครั้งที่สองทำแบบนั้นไม่ได้ เพราะ `main` เลื่อนไปแล้ว Git จึงสร้าง merge commit สองฝั่งแก้คนละไฟล์ Git จึงรวมให้เองโดยไม่มี conflict

`--no-edit` บอก Git ให้ใช้ข้อความ merge ที่ตั้งให้อัตโนมัติ ถ้าไม่ใส่ Git จะเปิดโปรแกรมแก้ข้อความขึ้นมา

### ขั้นที่ 10 ดูประวัติที่แยกแล้วรวม

```bash
git log --oneline --graph
git branch -d metric/recall docs/data-columns
git push
```

```text
*   37100a4 (HEAD -> main) Merge branch 'docs/data-columns'
|\  
| * 3023e05 (docs/data-columns) Describe data columns in README
* | 1cf15f8 (metric/recall) Report recall next to accuracy
|/  
* b37feed Scale features to fix ConvergenceWarning
* f1f4b8a (origin/main, origin/HEAD) Put days_late back: accuracy returns to 0.880
* b0a5430 Experiment: train without days_late
* bfc8b3e Ignore data and model files, track result
* ed212b4 Add training script with fixed random_state
* af1c8f3 Initial commit
```

เส้นแยกออกเป็นสองทางที่ `b37feed` แล้วกลับมารวมที่ merge commit `37100a4` ซึ่งตรงกับภาพในหัวข้อ 1.4 คำสั่ง `git push` ส่ง 4 commit ใหม่ขึ้น GitHub ต้องจบด้วยบรรทัดรูปแบบ `f1f4b8a..37100a4  main -> main`

**ถ้าไม่ได้ผลตามนี้**

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| `error: Your local changes to the following files would be overwritten by checkout` | มีไฟล์ที่แก้แล้วยังไม่ได้ commit ให้ commit ก่อนสลับ branch |
| `fatal: a branch named 'fix/scaling' already exists` | เคยสร้างแล้ว ใช้ `git switch fix/scaling` (ไม่มี `-c`) |
| `git merge` ขึ้น `Already up to date.` | อยู่ผิด branch ให้ `git switch main` ก่อน merge |
| หลัง merge ครั้งที่สอง หน้าจอเปลี่ยนเป็นโปรแกรมแก้ข้อความ (`nano`) | ลืมใส่ `--no-edit` ให้กด `Ctrl+X` เพื่อออกและยอมรับข้อความเดิม |
| `error: the branch 'metric/recall' is not fully merged` | ยังไม่ได้ merge branch นั้นเข้า `main` |

---

## LAB 2 · แก้ conflict และตรวจงานด้วย pull request

**สถานการณ์ ก** คุณกับเพื่อนตั้ง `test_size` ในบรรทัดเดียวกันเป็นคนละค่า

**สถานการณ์ ข** เพื่อนส่งงานที่ทำให้ recall ขึ้นจาก 0.627 เป็น 0.991 ต้องมีคนตรวจก่อนรวมเข้า `main`

**ผลที่ต้องได้** `main` บน GitHub มี merge commit ของ pull request และ `result.txt` เป็น `accuracy = 0.854`, `recall = 0.843`

### ขั้นที่ 1 สถานการณ์ ก: เพื่อนลอง `test_size=0.3` บน branch

```bash
git switch -c exp/test-size-30
```

เปิด `train.py` เปลี่ยน `test_size=0.2` เป็น `test_size=0.3` แล้วกด `Ctrl+S`

```bash
python train.py
git add train.py result.txt
git commit -m "Try test_size 0.3"
```

```text
accuracy = 0.882
recall = 0.636
```

### ขั้นที่ 2 สถานการณ์ ก: ทีมตกลงใช้ `test_size=0.25` บน `main`

```bash
git switch main
```

เปิด `train.py` (ตอนนี้กลับเป็น `test_size=0.2`) เปลี่ยนเป็น `test_size=0.25` แล้วกด `Ctrl+S`

```bash
python train.py
git add train.py result.txt
git commit -m "Use test_size 0.25 as agreed by the team"
```

```text
accuracy = 0.882
recall = 0.627
```

สอง branch แก้บรรทัดเดียวกันของ `train.py` เป็นคนละค่า และ `result.txt` ของสองฝั่งก็ต่างกัน

### ขั้นที่ 3 merge แล้วเจอ conflict และอ่านเครื่องหมาย

![ภาพเคลื่อนไหว git merge exp/test-size-30 ขึ้น CONFLICT สองไฟล์ แล้ว git status เห็น both modified](assets/lab2-a-conflict.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab (8 วินาที วนซ้ำ)*

```bash
git merge exp/test-size-30
git status
```

```text
Auto-merging result.txt
CONFLICT (content): Merge conflict in result.txt
Auto-merging train.py
CONFLICT (content): Merge conflict in train.py
Automatic merge failed; fix conflicts and then commit the result.
```

```text
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   result.txt
	both modified:   train.py
```

conflict ไม่ใช่ความผิดพลาดของ Git แต่เป็นการแจ้งว่ามีเรื่องที่คนต้องตัดสิน ถ้าต้องการยกเลิกการ merge ทั้งหมด ใช้ `git merge --abort` จากนั้นอ่านเครื่องหมาย conflict ในไฟล์

![ภาพเคลื่อนไหว grep หาเครื่องหมาย conflict ใน train.py และ cat result.txt ที่มีเครื่องหมาย conflict](assets/lab2-b-markers.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab (8 วินาที วนซ้ำ)*

```bash
grep -n -A4 '<<<<<<<' train.py
cat result.txt
```

```text
16:<<<<<<< HEAD
17-X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
18-=======
19-X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
20->>>>>>> exp/test-size-30
```

```text
accuracy = 0.882
<<<<<<< HEAD
recall = 0.627
=======
recall = 0.636
>>>>>>> exp/test-size-30
```

บรรทัด 17 คือของ `main` และบรรทัด 19 คือของ `exp/test-size-30` ส่วน `result.txt` ขัดกันเฉพาะบรรทัด recall เพราะ accuracy ของสองฝั่งเท่ากันพอดี

### ขั้นที่ 4 แก้ conflict แล้วปิดการ merge

1. เปิด `train.py` ลบ 4 บรรทัด คือบรรทัด `<<<<<<< HEAD`, บรรทัด `=======`, บรรทัดที่มี `test_size=0.3` และบรรทัด `>>>>>>> exp/test-size-30` ให้เหลือบรรทัด `test_size=0.25` บรรทัดเดียวตามที่ทีมตกลง แล้วกด `Ctrl+S` (เลขบรรทัดดูได้จากผลของ `grep -n` ในขั้นที่ 3)
2. ไม่ต้องแก้ `result.txt` ด้วยมือ ให้รันโค้ดใหม่ ไฟล์จะถูกเขียนทับ

![ภาพเคลื่อนไหว python train.py สร้าง result.txt ใหม่ แล้ว git add git commit --no-edit และ git log --graph](assets/lab2-c-resolve.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab (14 วินาที วนซ้ำ)*

```bash
python train.py
git add train.py result.txt
git commit --no-edit
git log --oneline --graph -6
```

```text
accuracy = 0.882
recall = 0.627
```

```text
[main 3e369df] Merge branch 'exp/test-size-30'
```

```text
*   3e369df (HEAD -> main) Merge branch 'exp/test-size-30'
|\  
| * 73f155c (exp/test-size-30) Try test_size 0.3
* | ed5424c Use test_size 0.25 as agreed by the team
|/  
*   37100a4 (origin/main, origin/HEAD) Merge branch 'docs/data-columns'
|\  
| * 3023e05 Describe data columns in README
* | 1cf15f8 Report recall next to accuracy
|/  
```

`git add` หลังแก้ไฟล์ คือการบอก Git ว่า conflict ของไฟล์นั้นแก้แล้ว ประวัติเก็บไว้ทั้งสองทาง จึงย้อนดูได้ว่าเคยมีคนลอง 0.3

### ขั้นที่ 5 ส่ง `main` ขึ้น GitHub

```bash
git branch -d exp/test-size-30
git push
```

`git push` ต้องจบด้วยบรรทัดรูปแบบ `37100a4..3e369df  main -> main`

### ขั้นที่ 6 สถานการณ์ ข: เพื่อนส่งงานเพิ่ม recall

สลับไปเล่นบทเพื่อน เพื่อนอ่านเจอว่าข้อมูลไม่สมดุลแก้ได้ด้วยการเพิ่มจำนวนแถวของกลุ่มน้อย

```bash
git switch -c exp/oversample
```

ปิดแท็บ `train.py` แล้วดึงไฟล์ของเพื่อน [`train_v6_oversample_leak.py`](starter/train_v6_oversample_leak.py) มาแทนที่ `train.py`

```bash
curl -fo train.py https://raw.githubusercontent.com/Tuchsanai/MLOps/main/week03/starter/train_v6_oversample_leak.py
```

ส่วนที่ต่างจากเดิมคือ

```python
from sklearn.ensemble import RandomForestClassifier
```

```python
df = pd.read_csv("complaints.csv")
urgent_rows = df[df["urgent"] == 1]
df = pd.concat([df, urgent_rows, urgent_rows, urgent_rows], ignore_index=True)
```

```python
model = RandomForestClassifier(random_state=42)
```

```bash
python train.py
git add train.py result.txt
git commit -m "Oversample urgent rows and use RandomForest"
git push -u origin exp/oversample
```

```text
accuracy = 0.937
recall = 0.991
```

ผลของ `git push` มีบรรทัดรูปแบบนี้

```text
 * [new branch]      exp/oversample -> exp/oversample
branch 'exp/oversample' set up to track 'origin/exp/oversample'.
```

recall 0.991 ดีกว่า `main` มาก เพื่อนจึงอยากรวมเข้า `main` ทันที

### ขั้นที่ 7 เปิด pull request

![ภาพเคลื่อนไหว หน้า repository ขึ้นแถบ Compare and pull request กรอกชื่อและคำอธิบาย แล้วได้ pull request สถานะ Open](assets/lab2-d-open-pr.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ GitHub 3 ภาพ กรอบแดงและแถบคำอธิบายเพิ่มเข้าไปภายหลัง (12 วินาที วนซ้ำ)*

1. เปิดหน้า repository บน GitHub จะเห็นแถบสีเหลืองว่า `exp/oversample had recent pushes` กด **Compare & pull request**

![หน้า repository มีแถบสีเหลืองและปุ่ม Compare and pull request](assets/lab2-pr-01-banner.png)

2. ตรวจว่าด้านบนเป็น `base: main` ← `compare: exp/oversample` ตั้งชื่อ เขียนผลที่ได้และวิธีที่ใช้ แล้วกด **Create pull request**

![ฟอร์มเปิด pull request มีชื่อ คำอธิบายผล และปุ่ม Create pull request](assets/lab2-pr-02-form.png)

3. ได้ pull request หมายเลข 1 สถานะ **Open**

![หน้า pull request สถานะ Open มีแท็บ Conversation Commits Checks และ Files changed](assets/lab2-pr-03-created.png)

*ภาพชุดนี้มาจาก pull request ทดสอบสองรายการ เลขของ pull request ในภาพนี้จึงเป็น #2 ของผู้เรียนจะเป็น #1*

คำอธิบายที่ดีของ pull request ในงาน ML มี 2 อย่าง: ผลวัดก่อนและหลัง และวิธีที่ทำให้ได้ผลนั้น

### ขั้นที่ 8 ตรวจโค้ดในแท็บ Files changed

สลับกลับมาเล่นบทของคุณ ซึ่งเป็นผู้ตรวจ

![ภาพเคลื่อนไหว แท็บ Files changed แสดงบรรทัดที่เปลี่ยน เขียนความเห็นที่บรรทัดคัดลอกแถว แล้วความเห็นติดอยู่กับบรรทัดนั้น](assets/lab2-e-review.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ GitHub 3 ภาพ (12 วินาที วนซ้ำ)*

1. คลิกแท็บ **Files changed** บรรทัดพื้นแดงคือของเดิมที่ถูกลบ บรรทัดพื้นเขียวคือของใหม่

![แท็บ Files changed แสดงความต่างของ result.txt และ train.py มีกรอบที่สองบรรทัดที่คัดลอกแถวคำร้องเร่งด่วน](assets/lab2-pr-04-files.png)

2. อ่านลำดับของโค้ด: บรรทัด 11–12 คัดลอกแถวคำร้องเร่งด่วน และบรรทัด 16 จึงแบ่ง train/test แถวที่คัดลอกจึงกระจายไปอยู่ทั้งสองฝั่ง นี่คือ data leakage ตามหัวข้อ 2.3
3. ชี้เมาส์ที่บรรทัด 12 กดปุ่ม **+** สีน้ำเงินที่ขึ้นมา เขียนสิ่งที่พบ แล้วกด **Comment** (บางหน้าจอใช้ชื่อ **Add single comment**) อย่ากดปุ่มสีเขียว **Start a review** เพราะความเห็นจะค้างเป็น Pending ถ้าเผลอกด ให้กด **Submit review** ที่มุมขวาบนเพื่อส่ง

![กล่องเขียนความเห็นที่บรรทัด 12 และปุ่ม Comment](assets/lab2-pr-05-comment.png)

![ความเห็นที่ส่งแล้วแสดงอยู่ใต้บรรทัด 12 ของ train.py](assets/lab2-pr-06-posted.png)

pull request ยังไม่ถูกรวม `main` จึงยังปลอดภัย ถ้าไม่มีขั้นตรวจนี้ ทีมจะรายงาน recall 0.991 ให้หัวหน้าทีมบริการลูกค้า แล้วพบภายหลังว่าใช้งานจริงไม่ได้ผลแบบนั้น

### ขั้นที่ 9 แก้บน branch เดิม แล้ว push

สลับไปเล่นบทเพื่อน เพื่อนอ่านความเห็นแล้วเปลี่ยนวิธี: ไม่คัดลอกแถว แต่ให้โมเดลให้น้ำหนักกับกลุ่มน้อยมากขึ้นด้วย `class_weight="balanced"`

ตรวจก่อนว่ายังอยู่บน `exp/oversample` แล้วดึงไฟล์ [`train_v7_balanced.py`](starter/train_v7_balanced.py) มาแทนที่ `train.py`

```bash
git branch
curl -fo train.py https://raw.githubusercontent.com/Tuchsanai/MLOps/main/week03/starter/train_v7_balanced.py
```

`git branch` ต้องมี `*` อยู่หน้า `exp/oversample` ไฟล์ใหม่นี้เหมือนรุ่นบน `main` ทุกบรรทัด ยกเว้นบรรทัดสร้างโมเดล

```python
model = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced"))
```

```bash
python train.py
git add train.py result.txt
git commit -m "Remove leakage: use class_weight balanced instead of oversampling"
git push
```

```text
accuracy = 0.854
recall = 0.843
```

recall 0.843 ต่ำกว่า 0.991 แต่เป็นตัวเลขที่เชื่อได้ และยังดีกว่า `main` ที่ได้ 0.627 อย่างชัดเจน accuracy ลดจาก 0.882 เป็น 0.854 ซึ่งเป็นราคาที่ทีมยอมจ่ายเพื่อไม่ให้คำร้องเร่งด่วนหลุด

ไม่ต้องเปิด pull request ใหม่ commit ที่ push เพิ่มบน branch เดิมจะเข้าไปใน pull request เดิมเอง

### ขั้นที่ 10 merge pull request บน GitHub

![ภาพเคลื่อนไหว pull request มี commit ที่แก้แล้ว กด Merge pull request กด Confirm merge แล้วขึ้น successfully merged](assets/lab2-f-merge.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ GitHub 3 ภาพ (12 วินาที วนซ้ำ)*

1. กลับไปที่หน้า pull request แท็บ **Conversation** จะเห็น commit ใหม่ต่อท้าย และข้อความ **No conflicts with base branch** กด **Merge pull request** (ในภาพมี commit ที่แก้ 2 รายการ เพราะโค้ดกับไฟล์ผลถูกส่งแยกกัน ของผู้เรียนจะมี 1 รายการ)

![หน้า pull request แสดง commit ที่แก้แล้ว และปุ่ม Merge pull request](assets/lab2-pr-07-updated.png)

2. กด **Confirm merge**

![กล่องยืนยันการ merge และปุ่ม Confirm merge](assets/lab2-pr-08-confirm.png)

3. เมื่อขึ้น **Pull request successfully merged and closed** กด **Delete branch** เพื่อลบ `exp/oversample` บน GitHub

![ข้อความ Pull request successfully merged and closed และปุ่ม Delete branch](assets/lab2-pr-09-merged.png)

### ขั้นที่ 11 ดึงผลลงมาที่เครื่อง

การ merge เกิดบน GitHub เครื่องของเรายังไม่มี merge commit นั้น

```bash
git switch main
git pull
git branch -d exp/oversample
cat result.txt
```

`git pull` ต้องขึ้นคำว่า `Fast-forward` และรายการไฟล์ `result.txt`, `train.py`

```text
accuracy = 0.854
recall = 0.843
```

`main` ทั้งบน GitHub และในเครื่องเป็นรุ่นที่ผ่านการตรวจแล้ว

**ถ้าไม่ได้ผลตามนี้**

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| ขั้นที่ 3 ไม่ขึ้น `CONFLICT` | ในขั้นที่ 1 หรือ 2 ลืมบันทึกไฟล์ก่อน commit สอง branch จึงไม่ได้แก้บรรทัดเดียวกัน |
| `python train.py` ขึ้น `SyntaxError` ที่บรรทัด `<<<<<<<` | ยังลบเครื่องหมาย conflict ไม่ครบใน `train.py` |
| `error: Committing is not possible because you have unmerged files` | ยังไม่ได้ `git add` ไฟล์ที่แก้ conflict แล้ว |
| ไม่เห็นแถบ **Compare & pull request** | คลิกแท็บ **Pull requests** แล้วกด **New pull request** เลือก `compare: exp/oversample` |
| `git push` ขึ้น 403 ตอนส่ง branch | token ไม่มีสิทธิ์ Contents แบบ Read and write ดูวิธีแก้ใน Week 02 LAB 2 |
| `git pull` ขึ้น `Already up to date.` แต่ `result.txt` ยังเป็น 0.627 | ยังไม่ได้กด **Confirm merge** บน GitHub |

---

## สรุปของสัปดาห์

| ปัญหา | สิ่งที่ทำ | ผล |
|---|---|---|
| คำเตือน `ConvergenceWarning` | ปรับสเกลบน `fix/scaling` แล้ว merge แบบ fast-forward | คำเตือนหาย |
| ไม่รู้ว่าคำร้องเร่งด่วนหลุดเท่าไร | เพิ่ม recall บน `metric/recall` | recall 0.625: หลุดราวหนึ่งในสาม |
| สองคนทำงานพร้อมกัน | merge แบบ 3-way | งานทั้งสองอยู่ใน `main` |
| ตั้ง `test_size` ไม่ตรงกัน | แก้ conflict และรันใหม่ | ใช้ 0.25 ตามที่ทีมตกลง |
| recall 0.991 จากข้อมูลรั่ว | ตรวจใน pull request แล้วแก้ก่อน merge | recall 0.843 ที่เชื่อได้ |

สิ่งที่จะทำใน Week 04: เมื่อรุ่นที่ผิดหลุดเข้า `main` ไปแล้ว เราจะย้อนกลับอย่างไรโดยไม่ทำลายประวัติของทีม

## สิ่งที่ต้องส่ง

1. ลิงก์ pull request ที่ merge แล้ว
2. ภาพหน้าจอผลของ `git log --oneline --graph -10` บน `main`
3. คำตอบสั้น ๆ 2 ข้อ: (ก) ทำไม recall 0.991 จึงเชื่อไม่ได้ (ข) ถ้า `result.txt` เกิด conflict ควรทำอย่างไร

## อ้างอิง

- Git, [git-branch](https://git-scm.com/docs/git-branch), [git-switch](https://git-scm.com/docs/git-switch) และ [git-merge](https://git-scm.com/docs/git-merge)
- GitHub Docs, [About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
- scikit-learn, [Common pitfalls: data leakage](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage) และ [recall_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.recall_score.html)

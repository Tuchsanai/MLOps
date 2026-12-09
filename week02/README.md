# Week 02 — เริ่มใช้ Git กับ GitHub ในงาน ML

**Machine Learning Operations (MLOps)** · Git สำหรับงาน ML สัปดาห์ที่ 1 จาก 3

สัปดาห์นี้ผู้เรียนจะเก็บโค้ดเทรนโมเดลขึ้น GitHub เป็นครั้งแรก และใช้ Git ตอบคำถามสามข้อที่งาน ML ถูกถามเสมอ: โค้ดอยู่ที่ไหน ผลที่รายงานมาจากโค้ดรุ่นใด และระหว่างสองรุ่นมีอะไรเปลี่ยน

ทุก LAB ทำใน container `devtools` ที่สร้างไว้ใน [Week 01](../week01/01_Docker_VSCode_Setup/README.md) พิมพ์คำสั่งใน **Terminal ของ JupyterLab** ที่ `localhost:8885/lab`

ข้อมูล ณ วันที่ 9 ธันวาคม 2026 · ผลลัพธ์ของคำสั่งในบทนี้ได้จากการรันจริงใน image `tuchsanai/devtools:2569_2` (git 2.56.1, Python 3.12.3, scikit-learn 1.9.1) · ข้อมูลคำร้องเป็นข้อมูลสมมติที่สร้างด้วยสคริปต์ · ภาพหน้า GitHub เป็นภาพหน้าจอจริง เปลี่ยนชื่อบัญชีเป็น `student` และแทนค่า token ด้วยตัวอักษร `X` · ภาพเคลื่อนไหวของ Terminal ใช้ธีมสีเข้มเพื่อให้อ่านง่าย หน้าจอของผู้เรียนเป็นพื้นขาวตามค่าเริ่มต้น ข้อความที่แสดงเหมือนกัน

> **สไลด์ประกอบการสอน:** [Week02_Git_Slides.html](Week02_Git_Slides.html) (103 หน้า · Single-file HTML เปิดในเบราว์เซอร์ได้ทันที · ลูกศรเปลี่ยนหน้า · ปุ่ม O เปิดสารบัญ · คลิกภาพเพื่อขยาย)

## ลำดับของบท

| ส่วน | เรื่อง | ผลที่ต้องได้ |
|---|---|---|
| [1](#1-ทฤษฎี-git) | ทฤษฎี Git | บอกได้ว่าทำไมต้องมี Git และอธิบาย commit, พื้นที่ 3 ส่วน, local กับ remote และ token ได้ |
| [2](#2-ทฤษฎี-mlops-ผลของโมเดลขึ้นกับอะไร) | ทฤษฎี MLOps | บอกได้ว่าผลของโมเดลขึ้นกับอะไร และอะไรไม่ควรอยู่ใน Git |
| [3](#3-git-ช่วยงาน-ml-ตรงไหน) | Git ช่วยงาน ML ตรงไหน | จับคู่ปัญหา ML กับคำสั่ง Git ได้ |
| [4](#4-สถานการณ์ของสัปดาห์นี้-งานอยู่ในเครื่องเดียว) | สถานการณ์ของสัปดาห์นี้ | เข้าใจโจทย์ก่อนลงมือ |
| [LAB 1](#lab-1--สร้าง-private-repository-และ-token-แล้ว-clone-เข้า-devtools) | private repository, token, `config`, `clone` | มีโฟลเดอร์ `/workspace/complaint-urgency` ที่ต่อกับ GitHub |
| [LAB 2](#lab-2--commit-แรก-โค้ดเทรนที่ทำซ้ำได้) | `status`, `add`, `commit`, `push` | โค้ดเทรนที่ได้ผลเท่ากันทุกครั้งอยู่บน GitHub |
| [LAB 3](#lab-3--หาว่าอะไรเปลี่ยน-และกันไฟล์ที่ไม่ควรขึ้น-repository) | `diff`, `log`, `.gitignore` | บอกได้ว่าบรรทัดใดทำให้ผลเปลี่ยน และ GitHub ไม่มีไฟล์ข้อมูลกับโมเดล |

---

## 1. ทฤษฎี Git

ส่วนนี้เล่าตามลำดับ 3 ช่วง: ปัญหาที่เกิดเมื่อไม่มี Git (1.1–1.2) สิ่งที่เราต้องการจากเครื่องมือ (1.3) และวิธีที่ Git ทำสิ่งนั้น (1.4–1.6)

### 1.1 เริ่มจากปัญหา: โฟลเดอร์งานหลังเทรนโมเดลสองสัปดาห์

![ภาพจำลอง นักศึกษานั่งกุมศีรษะหน้าจอตอนดึก บนจอมีไฟล์ train.py, train_v2.py, train_v2_fix.py, train_final.py และ train_final_ใช้อันนี้.py](assets/git-01-pain.jpg)

*ภาพจำลองสร้างด้วย AI (cyolo1) ไม่ใช่ภาพเหตุการณ์จริง*

สมมติว่าเราเทรนโมเดลมาสองสัปดาห์ ทุกครั้งที่จะแก้โค้ด เรากลัวว่าของเดิมที่ใช้ได้จะพัง จึงคัดลอกไฟล์เก็บไว้ก่อนแล้วตั้งชื่อใหม่ โฟลเดอร์งานจึงมีหน้าตาแบบนี้

```text
train.py
train_v2.py
train_v2_fix.py
train_final.py
train_final_ใช้อันนี้.py
```

วิธีนี้คือ **การเก็บรุ่นด้วยชื่อไฟล์** ใช้ได้ในสองสามวันแรก แต่เมื่อไฟล์เพิ่มขึ้น ชื่อไฟล์บอกไม่ได้ว่าไฟล์ใดใหม่กว่า และไฟล์ใดคือตัวที่ใช้จริง

### 1.2 ปัญหา 3 ข้อของการเก็บรุ่นด้วยชื่อไฟล์

![การ์ตูน 3 ช่อง ช่องแรกถามว่าไฟล์ไหนคือรุ่นในรายงาน ช่องสองถามว่าต่างกันตรงบรรทัดไหน ช่องสามเครื่องเสียและงานอยู่ในเครื่องเดียว](assets/git-02-three-problems.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

| ข้อ | ปัญหา | ตัวอย่างในงาน ML |
|---|---|---|
| 1 | ไม่รู้ว่าไฟล์ใดคือรุ่นที่ให้ผลในรายงาน | รายงาน accuracy 0.905 ไปแล้ว แต่บอกไม่ได้ว่าได้จาก `train_v2_fix.py` หรือ `train_final.py` |
| 2 | ไม่รู้ว่าสองไฟล์ต่างกันตรงบรรทัดใด | ต้องเปิด `train_v2.py` กับ `train_final.py` แล้วเทียบด้วยตาทีละบรรทัด |
| 3 | งานทั้งหมดอยู่ในเครื่องเดียว | เครื่องเสียหรือ container ถูกลบ งานสองสัปดาห์หายทั้งหมด |

### 1.3 สิ่งที่เราต้องการ และเหตุผลที่ต้องมี Git

จากปัญหา 3 ข้อ เราต้องการเครื่องมือที่ทำ 4 อย่างนี้แทนเรา

| สิ่งที่ต้องการ | แก้ปัญหาข้อ | Git ทำให้ด้วย | อ่านต่อ |
|---|---|---|---|
| มี `train.py` ไฟล์เดียว แต่ย้อนดูทุกรุ่นได้ | 1 | commit | 1.4 |
| รู้ว่าแต่ละรุ่นแก้อะไร ใครแก้ และเมื่อไร | 1, 2 | ข้อความของ commit และ `git diff` | 1.4 |
| เลือกได้ว่ารุ่นนี้จะเก็บไฟล์ใด | 1 | พื้นที่ 3 ส่วน | 1.5 |
| มีสำเนาของงานอยู่นอกเครื่อง | 3 | GitHub และ `git push` | 1.6 |

เครื่องมือที่ทำงานแบบนี้เรียกว่า **version control** คือระบบที่จดประวัติการแก้ไขของไฟล์ให้ วิชานี้ใช้ **Git** ซึ่งเป็นระบบที่ใช้กันมากที่สุด

### 1.4 commit คือภาพถ่ายของงาน ณ เวลาหนึ่ง

![การ์ตูน นักศึกษาถือกล้องถ่ายโฟลเดอร์ที่มี train.py ไฟล์เดียว ด้านขวาเป็นภาพถ่าย 3 ใบเรียงจากเก่าไปใหม่ af1c8f3 Initial commit, ed212b4 Add training script, bfc8b3e Ignore data and model](assets/git-03-commit-snapshot.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

แทนที่จะคัดลอกไฟล์แล้วตั้งชื่อใหม่ เราสั่งให้ Git ถ่ายภาพของโฟลเดอร์งานเก็บไว้ ภาพถ่ายหนึ่งใบเรียกว่า **commit** โฟลเดอร์งานจึงมี `train.py` ไฟล์เดียวเสมอ ส่วนรุ่นเก่าอยู่ในประวัติ

| แบบเก็บรุ่นด้วยชื่อไฟล์ | แบบ Git |
|---|---|
| `train.py`, `train_v2.py`, `train_final.py` อยู่ปนกันในโฟลเดอร์ | `train.py` ไฟล์เดียว กับ commit 3 ตัวในประวัติ |
| ชื่อไฟล์เป็นคำอธิบายเดียวที่มี | ทุก commit มีข้อความอธิบาย ชื่อผู้ทำ และเวลา |

หนึ่ง commit มี 4 อย่าง

| ส่วนของ commit | ตัวอย่าง |
|---|---|
| สภาพของทุกไฟล์ ณ ตอนนั้น | `train.py` รุ่นที่ตั้ง `random_state=42` |
| ข้อความอธิบาย | `Add training script with fixed random_state` |
| ใครทำ และเมื่อไร | `Somchai Student`, 9 ธ.ค. 2026 08:02 |
| commit ก่อนหน้า | `af1c8f3` |

แต่ละ commit มีรหัสประจำตัว เช่น `ed212b4` และจำได้ว่า commit ก่อนหน้าคือตัวใด ประวัติของโปรเจกต์จึงเป็นสายต่อกันจากเก่า (ซ้ายของภาพ) ไปใหม่ (ขวาของภาพ) รหัสทั้ง 3 ตัวในภาพคือ commit ที่ผู้เรียนจะสร้างใน LAB ของสัปดาห์นี้ รหัสของผู้เรียนจะต่างจากในภาพ

### 1.5 พื้นที่ 3 ส่วนของ Git

ถ้า Git ถ่ายทุกไฟล์ในโฟลเดอร์ทุกครั้ง ไฟล์ที่ทดลองค้างอยู่และไฟล์โมเดลขนาดใหญ่จะติดเข้าไปใน commit ด้วย Git จึงให้เรา **เลือกก่อนถ่าย** โดยแบ่งพื้นที่เป็น 3 ส่วน

![การ์ตูน พื้นที่ 3 ส่วนของ Git ซ้ายคือ Working directory เป็นโต๊ะทำงานมี train.py กับ model.pkl กลางคือ Staging area เป็นกล่องที่มี train.py ขวาคือ Repository เป็นชั้นเก็บกล่อง af1c8f3 มีลูกศร git add และ git commit](assets/git-04-three-areas.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

ภาพนี้เปรียบกับการแพ็กของส่ง ซึ่งมี 3 จังหวะเหมือนกัน

| พื้นที่ | เปรียบกับ | คืออะไรใน Git | คำสั่งที่ใช้ดู |
|---|---|---|---|
| 1 · Working directory | โต๊ะทำงาน | โฟลเดอร์งานที่เราเห็นและแก้ไฟล์ | `git status` |
| 2 · Staging area | กล่องที่เลือกของใส่แล้ว แต่ยังไม่ปิด | รายการไฟล์ที่เลือกไว้สำหรับ commit ถัดไป | `git status`, `git diff --staged` |
| 3 · Repository | ชั้นเก็บกล่องที่ปิดแล้ว | ประวัติ commit ทั้งหมด อยู่ในโฟลเดอร์ซ่อน `.git` | `git log` |

ไฟล์ขยับด้วยคำสั่ง 2 คำสั่ง และเราเป็นคนสั่งเอง

1. `git add train.py` ใส่สำเนาของ `train.py` ลงกล่อง ไฟล์จริงยังอยู่บนโต๊ะให้แก้ต่อได้ ส่วน `model.pkl` ไม่ได้ลงกล่องเพราะเราไม่ได้เลือก
2. `git commit` ปิดกล่อง ติดรหัสใหม่ แล้วนำขึ้นชั้น กล่องบนชั้นคือ commit หนึ่งตัว และแก้ของข้างในไม่ได้อีก

กล่อง `af1c8f3` ที่อยู่บนชั้นในภาพคือ commit แรกซึ่งมีอยู่ก่อนแล้ว กล่องของ `train.py` จะได้รหัสของตัวเองและวางต่อจากกล่องนี้

### 1.6 Git กับ GitHub: เครื่องเรา กับที่เก็บกลาง

**Git** คือโปรแกรมที่ทำงานในเครื่องของเรา ส่วน **GitHub** คือเว็บไซต์ที่เก็บ repository ไว้บน internet ให้ทีมเข้าถึงร่วมกัน

```mermaid
flowchart LR
    subgraph L["devtools (local)"]
        R["Repository ในเครื่อง"]
    end
    subgraph G["GitHub (remote)"]
        O["Repository บน GitHub<br>เรียกว่า origin"]
    end
    O -- "git clone (ครั้งแรก)" --> R
    R -- "git push" --> O
```

| คำ | ความหมาย |
|---|---|
| local | repository ในเครื่องของเรา ในวิชานี้คือใน container `devtools` |
| remote | repository บน GitHub ชื่อที่ Git ตั้งให้คือ `origin` |
| `git clone` | คัดลอก repository จาก GitHub ลงมาในเครื่อง ทำครั้งเดียว |
| `git push` | ส่ง commit ใหม่จากเครื่องขึ้น GitHub |
| private repository | repository ที่เห็นได้เฉพาะเจ้าของและคนที่ได้รับเชิญ |

commit ที่ยังไม่ได้ `push` อยู่ในเครื่องเราเท่านั้น ใน `devtools` ถ้าลบ container ก่อน `push` งานส่วนนั้นจะหาย

### 1.7 token: กุญแจที่ใช้แทนรหัสผ่าน

GitHub ไม่รับรหัสผ่านบัญชีเมื่อใช้ Git ผ่าน HTTPS เราต้องใช้ **personal access token** แทน token เป็นข้อความยาวที่ขึ้นต้นด้วย `github_pat_`

วิชานี้ใช้ token ชนิด **fine-grained** เพราะจำกัดได้ 3 อย่าง

| จำกัด | ค่าที่ใช้ใน LAB | เหตุผล |
|---|---|---|
| repository ที่เข้าถึงได้ | เฉพาะ `complaint-urgency` | ถ้า token หลุด repository อื่นไม่ถูกกระทบ |
| สิทธิ์ | **Contents: Read and write** | พอสำหรับ `clone` และ `push` |
| อายุ | 90 วัน | ครอบคลุมช่วงที่เรียนเรื่อง Git และหมดอายุเอง |

token มีค่าเท่ากับรหัสผ่าน จึงมีข้อห้าม 3 ข้อ

- ห้ามใส่ token ใน URL เช่น `https://<token>@github.com/...` เพราะ Git จะบันทึกลงไฟล์ `.git/config` และคำสั่งจะค้างในประวัติของ shell
- ห้ามเขียน token ลงในไฟล์ของโปรเจกต์
- ห้ามส่ง token ให้ผู้อื่นหรือถ่ายภาพหน้าจอที่เห็น token

### 1.8 คำสั่งของสัปดาห์นี้

| คำสั่ง | ทำอะไร | ใช้ใน |
|---|---|---|
| `git config` | ตั้งค่าของ Git เช่น ชื่อและอีเมลของผู้ commit | LAB 1 |
| `git clone <url>` | คัดลอก repository จาก GitHub ลงเครื่อง | LAB 1 |
| `git status` | ดูว่าไฟล์ใดเปลี่ยน และอยู่ในพื้นที่ใด | LAB 2, 3 |
| `git add <ไฟล์>` | ย้ายไฟล์เข้า staging area | LAB 2, 3 |
| `git commit -m "ข้อความ"` | สร้าง commit จากไฟล์ใน staging area | LAB 2, 3 |
| `git push` | ส่ง commit ขึ้น GitHub | LAB 2, 3 |
| `git log` | ดูประวัติ commit | LAB 2, 3 |
| `git diff` | ดูว่าบรรทัดใดเปลี่ยน | LAB 3 |
| ไฟล์ `.gitignore` | รายชื่อไฟล์ที่ Git ไม่ต้องติดตาม | LAB 3 |

รวม 8 คำสั่งกับ 1 ไฟล์ตั้งค่า สัปดาห์นี้ยังไม่ใช้ branch ทุก commit อยู่บน `main`

---

## 2. ทฤษฎี MLOps: ผลของโมเดลขึ้นกับอะไร

### 2.1 โค้ดอย่างเดียวไม่พอจะได้ผลเดิม

ในซอฟต์แวร์ทั่วไป โค้ดรุ่นเดียวกันให้ผลเหมือนกันทุกครั้ง ในงาน ML ผลของการเทรนขึ้นกับ 4 อย่าง

| ปัจจัย | ตัวอย่างในบทนี้ | ใครเก็บรุ่น |
|---|---|---|
| โค้ด | `train.py` | Git |
| ค่าที่ตั้ง | `test_size=0.2`, รายชื่อ feature | Git (อยู่ในโค้ด) |
| ข้อมูล | `complaints.csv` | DVC (หลังจบหัวข้อ Git) |
| การสุ่ม | การแบ่ง train/test | ตั้ง `random_state` ให้คงที่ |

### 2.2 reproducibility

**Reproducibility** คือการที่คนอื่นหรือตัวเราในอนาคตรันซ้ำแล้วได้ผลเท่าเดิม ถ้าทำซ้ำไม่ได้ เราจะตอบไม่ได้ว่าโมเดลรุ่นใหม่ดีขึ้นจริง หรือแค่การสุ่มรอบนี้เข้าข้าง

ผลจากการรัน `train.py` ของบทนี้โดยไม่ตั้ง `random_state` สามครั้งติดกัน

| ครั้งที่ | accuracy |
|---|---|
| 1 | 0.865 |
| 2 | 0.905 |
| 3 | 0.885 |

โค้ดและข้อมูลเหมือนเดิมทุกครั้ง ต่างกันแค่การสุ่มแบ่งข้อมูล ผลจึงแกว่งถึง 0.04

### 2.3 อะไรควรอยู่ใน Git

![การ์ตูน กล่อง Git รับ train.py result.txt และ .gitignore ส่วน complaints.csv model.pkl และ token ถูกกันไว้ข้างนอก](assets/story-02.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

| ไฟล์ | อยู่ใน Git | เหตุผล |
|---|---|---|
| โค้ด เช่น `train.py`, `make_data.py` | ควร | ไฟล์ข้อความขนาดเล็ก ดูความต่างรายบรรทัดได้ |
| ผลวัดขนาดเล็ก เช่น `result.txt` | ควร | ทำให้เห็นว่า commit ใดได้ผลเท่าไร |
| ข้อมูล เช่น `complaints.csv` | ไม่ควร | ข้อมูลจริงมีขนาดใหญ่ และ GitHub ปฏิเสธไฟล์เกิน 100 MB |
| โมเดล เช่น `model.pkl` | ไม่ควร | เป็นไฟล์ที่สร้างใหม่ได้จากโค้ดกับข้อมูล และ Git แสดงความต่างของไฟล์ชนิดนี้ไม่ได้ |
| ความลับ เช่น token, ไฟล์ `.env` | ห้าม | ใครเข้าถึง repository ได้ก็เห็น และลบออกจากประวัติยาก |

---

## 3. Git ช่วยงาน ML ตรงไหน

| คำถามในงาน ML | Git ตอบด้วย | LAB |
|---|---|---|
| โค้ดเทรนอยู่ที่ไหน นอกจากในเครื่องเรา | private repository บน GitHub และ `git push` | 1, 2 |
| ผลที่รายงานมาจากโค้ดรุ่นใด | commit ที่มีทั้ง `train.py` และ `result.txt` | 2, 3 |
| ผลตกจากเมื่อวาน เราแก้อะไรไป | `git status` และ `git diff` | 3 |
| รุ่นก่อนหน้าได้ผลเท่าไร | `git log` และ `git diff HEAD~1 HEAD` | 3 |
| กันโมเดลกับข้อมูลไม่ให้ขึ้น repository | `.gitignore` | 3 |

สิ่งที่ Git **ไม่ได้** ช่วย: Git ไม่เก็บรุ่นของข้อมูลและโมเดล ถ้า `complaints.csv` เปลี่ยน ประวัติใน Git จะไม่บอกอะไร เรื่องนี้แก้ด้วย DVC หลังจบหัวข้อ Git

---

## 4. สถานการณ์ของสัปดาห์นี้: "งานอยู่ในเครื่องเดียว"

เราใช้เรื่องเดียวกับ [Week 01](../week01/00_theory/README.md): ร้านค้าออนไลน์ได้รับคำร้องจากลูกค้าวันละหลายพันเรื่อง ทีม ML ต้องการโมเดลที่ทำนายว่า **คำร้องเรื่องใดเร่งด่วน** เพื่อส่งให้เจ้าหน้าที่ดูแลก่อน

คุณเป็นนักศึกษาฝึกงานในทีม ML

![การ์ตูน นักศึกษาฝึกงานนั่งหน้าเครื่องที่มี devtools และ train.py ผลวันศุกร์ 0.905 วันจันทร์ 0.865 พี่เลี้ยงถามสามข้อ](assets/story-01.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1) เพื่อเล่าสถานการณ์ ไม่ใช่ภาพเหตุการณ์จริง*

> วันศุกร์คุณเทรนโมเดลเสร็จใน `devtools` ได้ accuracy 0.905 และรายงานพี่เลี้ยงไปแล้ว
>
> วันจันทร์พี่เลี้ยงขอดูโค้ด คุณรันซ้ำให้ดู ได้ 0.865
>
> พี่เลี้ยงถามสามข้อ
>
> 1. ตัวเลขไหนคือของจริง
> 2. โค้ดอยู่ที่ไหน นอกจากในเครื่องของคุณ
> 3. ถ้า container นี้ถูกลบ งานที่ทำมาจะเหลืออะไร

ข้อมูลที่ใช้คือ `complaints.csv` จำนวน 2,000 แถว หนึ่งแถวคือหนึ่งคำร้อง

| คอลัมน์ | ความหมาย |
|---|---|
| `order_value` | มูลค่าคำสั่งซื้อ (บาท) |
| `days_late` | จำนวนวันที่ส่งของช้า |
| `prev_complaints` | จำนวนครั้งที่ลูกค้าคนนี้เคยร้องเรียน |
| `contact_count` | จำนวนครั้งที่ติดต่อเข้ามาเรื่องนี้ |
| `message_length` | ความยาวข้อความ |
| `is_vip` | ลูกค้า VIP หรือไม่ |
| `refund_approved` | อนุมัติคืนเงินแล้วหรือไม่ (ยังไม่ใช้ในสัปดาห์นี้) |
| `urgent` | คำตอบ: 1 = เร่งด่วน มี 23.1% ของทั้งหมด |

LAB 1 เตรียมที่เก็บกลางบน GitHub, LAB 2 ตอบข้อ 1 และนำโค้ดขึ้น GitHub ซึ่งตอบข้อ 2 กับ 3, LAB 3 ตอบคำถามที่จะตามมาคือ "แล้วทำไมผลถึงเปลี่ยน"

---

## LAB 1 · สร้าง private repository และ token แล้ว clone เข้า devtools

**สถานการณ์** โค้ดเทรนอยู่ใน container เครื่องเดียว ทีมต้องมีที่เก็บกลางที่คนนอกมองไม่เห็น และ `devtools` ต้องส่งงานขึ้นไปได้โดยไม่ใช้รหัสผ่านบัญชี

**ผลที่ต้องได้** โฟลเดอร์ `/workspace/complaint-urgency` ใน `devtools` ที่ `git status` ขึ้น `Your branch is up to date with 'origin/main'`

ขั้นที่ 1–7 ทำในเบราว์เซอร์ที่ [github.com](https://github.com) (ต้องมีบัญชีและเข้าสู่ระบบแล้ว) ขั้นที่ 8–11 ทำใน Terminal ของ JupyterLab

### ขั้นที่ 1 สร้าง private repository

![ภาพเคลื่อนไหว สร้าง repository: พิมพ์ชื่อ complaint-urgency เลือก Private เปิด Add README แล้วกด Create repository](assets/lab1-a-create-repo.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ GitHub 4 ภาพ กรอบแดง เลขกำกับ และแถบคำอธิบายเพิ่มเข้าไปภายหลัง (14 วินาที วนซ้ำ)*

1. เปิด `github.com/new` (หรือกดปุ่ม **+** มุมขวาบน แล้วเลือก **New repository**)
2. ช่อง **Repository name** พิมพ์ `complaint-urgency` รอจนขึ้นข้อความสีเขียว `complaint-urgency is available.`

![ช่อง Repository name พิมพ์ complaint-urgency และมีข้อความสีเขียวว่าใช้ชื่อนี้ได้](assets/lab1-01-repo-name.png)

3. ที่ **Choose visibility** คลิกปุ่ม **Public** แล้วเลือก **Private**

![เมนู Choose visibility เปิดอยู่ มีตัวเลือก Public และ Private](assets/lab1-02-repo-private.png)

4. เปิดสวิตช์ **Add README** ให้เป็น **On** แล้วกด **Create repository**

![หน้าสร้าง repository ตั้งเป็น Private เปิด Add README และปุ่ม Create repository](assets/lab1-03-repo-readme-create.png)

| ค่าที่ตั้ง | เหตุผล |
|---|---|
| Private | โค้ดและผลของทีมไม่ควรเปิดให้ทุกคนเห็น |
| Add README | ทำให้ repository มี commit แรก จึง `clone` ลงมาแล้วมี branch `main` พร้อมใช้ |

### ขั้นที่ 2 ตรวจ repository ที่ได้

![หน้า repository complaint-urgency มีป้าย Private และไฟล์ README.md](assets/lab1-04-repo-created.png)

ต้องเห็น 2 อย่าง: ป้าย **Private** ข้างชื่อ repository และไฟล์ `README.md` ในรายการไฟล์

### ขั้นที่ 3 ไปที่หน้าสร้าง token

![ภาพเคลื่อนไหว จากรูปโปรไฟล์ไปที่ Settings, Developer settings, Fine-grained tokens แล้วกด Generate new token](assets/lab1-b-token-menu.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ GitHub 4 ภาพ (14 วินาที วนซ้ำ)*

1. คลิก **รูปโปรไฟล์** มุมขวาบน แล้วเลือก **Settings**

![เมนูโปรไฟล์เปิดอยู่ มีรายการ Settings](assets/lab1-05-menu-settings.png)

2. เลื่อนเมนูด้านซ้ายลงล่างสุด คลิก **Developer settings**

![ส่วนล่างของเมนูซ้ายในหน้า Settings มีรายการ Developer settings](assets/lab1-06-developer-settings.png)

3. คลิก **Personal access tokens** แล้วเลือก **Fine-grained tokens**

![เมนู Developer settings ขยายหัวข้อ Personal access tokens เห็น Fine-grained tokens](assets/lab1-07-fine-grained.png)

4. กด **Generate new token**

![หน้า Fine-grained personal access tokens มีปุ่ม Generate new token](assets/lab1-08-generate-new.png)

ทางลัด: พิมพ์ `github.com/settings/personal-access-tokens/new` ในแถบที่อยู่ จะไปถึงฟอร์มเดียวกัน

### ขั้นที่ 4 ตั้งชื่อและอายุของ token

![ภาพเคลื่อนไหว กรอกฟอร์ม token: ตั้งชื่อ เลือกอายุ 90 วัน เลือก Only select repositories และเลือก complaint-urgency](assets/lab1-c-token-form.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ GitHub 4 ภาพ ครอบคลุมขั้นที่ 4 และ 5 (14 วินาที วนซ้ำ)*

1. ช่อง **Token name** พิมพ์ `devtools-mlops`

![ช่อง Token name พิมพ์ devtools-mlops](assets/lab1-09-token-name.png)

2. ที่ **Expiration** คลิกปุ่ม แล้วเลือก **90 days**

![เมนู Expiration เปิดอยู่ เลือก 90 days](assets/lab1-10-token-expiration.png)

ช่อง **Resource owner** ปล่อยเป็นชื่อบัญชีของเรา

### ขั้นที่ 5 จำกัดให้ token เข้าถึง repository เดียว

1. ที่ **Repository access** เลือก **Only select repositories**
2. คลิก **Select repositories** พิมพ์ `complaint-urgency` ในช่องค้นหา แล้วติ๊กเลือก

![เลือก Only select repositories แล้วค้นหาและติ๊ก complaint-urgency](assets/lab1-11-token-repo.png)

3. ปิดหน้าต่างเลือก แล้วตรวจว่าขึ้น **Selected 1 repository.** และชื่อ repository ของเรา

![ใต้ปุ่ม Select repositories ขึ้น Selected 1 repository และชื่อ complaint-urgency](assets/lab1-12-token-repo-selected.png)

### ขั้นที่ 6 ให้สิทธิ์ Contents แบบ Read and write

![ภาพเคลื่อนไหว เพิ่มสิทธิ์ Contents ตั้งเป็น Read and write กด Generate token ยืนยัน แล้วคัดลอก token](assets/lab1-d-token-permission.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ GitHub 5 ภาพ ครอบคลุมขั้นที่ 6 และ 7 ค่า token ในภาพถูกแทนด้วยตัวอักษร X (15 วินาที วนซ้ำ)*

1. ที่หัวข้อ **Permissions** กด **Add permissions** พิมพ์ `Contents` แล้วติ๊กเลือก

![เมนู Add permissions ค้นหาคำว่า Contents และติ๊กเลือก](assets/lab1-13-token-permission.png)

2. ที่แถว **Contents** คลิกปุ่ม **Access: Read-only** แล้วเลือก **Read and write**

![เมนู Access ของแถว Contents เลือก Read and write](assets/lab1-14-token-read-write.png)

GitHub เพิ่มสิทธิ์ **Metadata: Read-only** ให้เองหนึ่งแถว ไม่ต้องแก้

### ขั้นที่ 7 สร้าง token และคัดลอกเก็บไว้

1. ตรวจว่าแถว Contents เป็น **Read and write** แล้วกด **Generate token**

![ส่วน Permissions มี Contents เป็น Read and write และปุ่ม Generate token](assets/lab1-15-token-generate.png)

2. GitHub แสดงสรุป: 2 permissions for 1 repository กด **Generate token** อีกครั้ง

![หน้าต่างยืนยัน New personal access token แสดงสิทธิ์ Contents Read and write และ Metadata Read-only](assets/lab1-16-token-confirm.png)

3. กดปุ่มคัดลอกท้ายช่อง token แล้ววางเก็บไว้ในที่ปลอดภัยบนเครื่องของเรา เช่น โปรแกรมจัดการรหัสผ่าน ห้ามเก็บไว้ในโฟลเดอร์ของโปรเจกต์ และต้องใช้ token นี้อีกใน Week 03 และ 04

![หน้ารายการ token แสดงค่า token ที่สร้างใหม่และปุ่มคัดลอก](assets/lab1-17-token-created.png)

**GitHub แสดง token ให้เห็นครั้งเดียว** ถ้าปิดหน้านี้ก่อนคัดลอก ต้องลบ token แล้วสร้างใหม่ตั้งแต่ขั้นที่ 3

### ขั้นที่ 8 ตั้งชื่อและอีเมลของผู้ commit

![ภาพเคลื่อนไหว ใน Terminal ของ JupyterLab พิมพ์ git config 4 คำสั่ง แล้วตรวจด้วย git config --global --list](assets/lab1-e-git-config.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ที่พิมพ์คำสั่งจริงใน `devtools` แถบคำแนะนำด้านล่างเพิ่มเข้าไปภายหลัง ครอบคลุมขั้นที่ 8 และ 9 (12 วินาที วนซ้ำ)*

เปิด JupyterLab ที่ `localhost:8885/lab` คลิก **Terminal** แล้วพิมพ์ทีละคำสั่ง ใช้ชื่อและอีเมลของตัวเอง

```bash
git config --global user.name "Somchai Student"
git config --global user.email "student@example.com"
git config --global init.defaultBranch main
```

| คำสั่ง | ทำอะไร |
|---|---|
| `user.name`, `user.email` | ชื่อและอีเมลที่จะถูกบันทึกในทุก commit ควรใช้อีเมลเดียวกับบัญชี GitHub |
| `init.defaultBranch main` | ให้ repository ที่สร้างใหม่ในเครื่องใช้ชื่อ branch หลักว่า `main` เหมือน GitHub ตั้งครั้งเดียวแล้วใช้ได้ตลอดวิชา |

### ขั้นที่ 9 ให้ Git จำ token ไว้ในหน่วยความจำ

```bash
git config --global credential.helper "cache --timeout=14400"
git config --global --list
```

ผลที่ต้องได้

```text
user.name=Somchai Student
user.email=student@example.com
init.defaultbranch=main
credential.helper=cache --timeout=14400
```

`credential.helper cache` ทำให้ Git จำ token ไว้ในหน่วยความจำ 14,400 วินาที (4 ชั่วโมง) เราจึงวาง token ครั้งเดียวต่อคาบ และ Git ไม่เขียน token ลงไฟล์

### ขั้นที่ 10 clone repository

เปลี่ยน `<ชื่อผู้ใช้>` เป็นชื่อบัญชี GitHub ของตัวเอง

```bash
cd /workspace
git clone https://github.com/<ชื่อผู้ใช้>/complaint-urgency.git
```

Git จะถาม 2 อย่าง

```text
Cloning into 'complaint-urgency'...
Username for 'https://github.com': <ชื่อผู้ใช้>
Password for 'https://<ชื่อผู้ใช้>@github.com':
```

1. ที่ `Username` พิมพ์ชื่อบัญชี GitHub แล้วกด Enter
2. ที่ `Password` **วาง token** (ไม่ใช่รหัสผ่านบัญชี) ด้วย `Ctrl+V` หรือคลิกขวาแล้วเลือก **Paste** จากนั้นกด Enter ขณะวางจะไม่มีตัวอักษรขึ้นบนจอ ให้วางครั้งเดียว

### ขั้นที่ 11 ตรวจว่าเชื่อมต่อแล้ว

![ภาพเคลื่อนไหว เข้าโฟลเดอร์ complaint-urgency แล้วพิมพ์ git status และ git log --oneline](assets/lab1-f-check-clone.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab (10 วินาที วนซ้ำ)*

```bash
cd /workspace/complaint-urgency
git status
git log --oneline
```

ผลที่ต้องได้ (รหัส commit ของแต่ละคนไม่เหมือนกัน)

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

```text
af1c8f3 (HEAD -> main, origin/main, origin/HEAD) Initial commit
```

`Initial commit` คือ commit ที่ GitHub สร้างให้ตอนเราเปิด **Add README** ในขั้นที่ 1 ข้อความในวงเล็บคือป้ายบอกตำแหน่ง: `HEAD -> main` คือจุดที่เราอยู่ และ `origin/main` คือจุดที่ GitHub อยู่ ตอนนี้ทั้งสองอยู่ที่ commit เดียวกัน

**ถ้าไม่ได้ผลตามนี้**

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| `remote: Invalid username or token` หรือ `Authentication failed` | วางรหัสผ่านบัญชีแทน token, วาง token ซ้ำสองครั้ง หรือ token หมดอายุ ให้สั่ง `git clone` ใหม่แล้ววาง token ครั้งเดียว |
| `remote: Repository not found` | ชื่อผู้ใช้ใน URL ผิด หรือ token ไม่ได้เลือก repository นี้ในขั้นที่ 5 |
| `fatal: destination path 'complaint-urgency' already exists` | เคย clone แล้ว ใช้ `cd /workspace/complaint-urgency` ได้เลย |
| ไม่ถาม `Username` แต่แจ้ง error ทันที | Git จำ token ที่ผิดไว้ ให้สั่ง `git credential-cache exit` แล้ว clone ใหม่ |

---

## LAB 2 · commit แรก: โค้ดเทรนที่ทำซ้ำได้

**สถานการณ์** พี่เลี้ยงถามว่าระหว่าง 0.905 กับ 0.865 ตัวเลขไหนคือของจริง

**ผลที่ต้องได้** `train.py` ที่รันกี่ครั้งก็ได้ `accuracy = 0.880` อยู่บน GitHub เป็น commit ของเรา

ทำต่อใน Terminal ของ JupyterLab ที่โฟลเดอร์ `/workspace/complaint-urgency`

### ขั้นที่ 1 สร้างไฟล์ข้อมูล

![ภาพเคลื่อนไหว พิมพ์ python make_data.py แล้วรัน python train.py สองครั้ง ได้ accuracy ไม่เท่ากัน](assets/lab2-a-not-reproducible.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 1 และ 3 ผลในภาพคือ 0.880 กับ 0.907 ผลของผู้เรียนจะต่างจากนี้เพราะเป็นการสุ่ม (12 วินาที วนซ้ำ)*

```bash
cd /workspace/complaint-urgency
curl -fO https://raw.githubusercontent.com/Tuchsanai/MLOps/main/week02/starter/make_data.py
python make_data.py
```

ผลที่ต้องได้

```text
saved complaints.csv  rows=2000  urgent=23.1%
```

สคริปต์ [`make_data.py`](starter/make_data.py) สร้างข้อมูลสมมติด้วย seed คงที่ ทุกเครื่องจึงได้ `complaints.csv` เหมือนกัน

### ขั้นที่ 2 เขียนโค้ดเทรน

1. ในแถบไฟล์ด้านซ้ายของ JupyterLab ดับเบิลคลิกเข้าโฟลเดอร์ `workspace` แล้ว `complaint-urgency`
2. กดปุ่ม **+** สีน้ำเงินเหนือแถบไฟล์เพื่อเปิด Launcher แล้วคลิก **Python File** จะได้ไฟล์ `untitled.py` ในโฟลเดอร์นี้
3. คลิกขวาที่ `untitled.py` เลือก **Rename** แล้วพิมพ์ `train.py`
4. คัดลอกโค้ดด้านล่างไปวางในไฟล์ แล้วกด `Ctrl+S`

```python
import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

FEATURES = ["order_value", "days_late", "prev_complaints",
            "contact_count", "message_length", "is_vip"]

df = pd.read_csv("complaints.csv")
X = df[FEATURES]
y = df["urgent"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LogisticRegression()
model.fit(X_train, y_train)

accuracy = accuracy_score(y_test, model.predict(X_test))

joblib.dump(model, "model.pkl")
with open("result.txt", "w") as f:
    f.write(f"accuracy = {accuracy:.3f}\n")

print(f"accuracy = {accuracy:.3f}")
```

| ส่วนของโค้ด | ทำอะไร |
|---|---|
| `train_test_split(..., test_size=0.2)` | แบ่งข้อมูล 80% ไว้เทรน และ 20% ไว้วัดผล |
| `LogisticRegression()` | โมเดลจำแนกแบบพื้นฐานของ scikit-learn |
| `joblib.dump(model, "model.pkl")` | บันทึกโมเดลที่เทรนแล้วเป็นไฟล์ |
| `result.txt` | บันทึกผลวัดเป็นไฟล์ข้อความ เพื่อเก็บคู่กับโค้ดใน Git |

### ขั้นที่ 3 สถานการณ์: รันสองครั้ง ได้ผลไม่เท่ากัน

```bash
python train.py
python train.py
```

แต่ละครั้งพิมพ์คำเตือนหลายบรรทัด แล้วจบด้วยบรรทัดผล ผลของแต่ละคนและแต่ละครั้งไม่เท่ากัน เช่น

```text
accuracy = 0.865
```

```text
accuracy = 0.905
```

นี่คือสิ่งที่เกิดกับคุณในวันศุกร์และวันจันทร์ โค้ดและข้อมูลเหมือนเดิม แต่ `train_test_split` สุ่มแบ่งข้อมูลใหม่ทุกครั้ง ชุดทดสอบจึงไม่ใช่ชุดเดิม

คำเตือนที่ขึ้นต้นด้วย `ConvergenceWarning: lbfgs failed to converge` ยังไม่ต้องแก้ในสัปดาห์นี้ เราจะแก้ใน Week 03

### ขั้นที่ 4 ทำให้ผลทำซ้ำได้

![ภาพเคลื่อนไหว หลังเพิ่ม random_state=42 รัน python train.py สองครั้ง ได้ 0.880 เท่ากัน](assets/lab2-b-fixed-seed.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab (12 วินาที วนซ้ำ)*

เปิด `train.py` แก้บรรทัดที่แบ่งข้อมูล โดยเพิ่ม `random_state=42` แล้วกด `Ctrl+S`

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```

รันสองครั้งอีกรอบ

```bash
python train.py
python train.py
```

ทั้งสองครั้งต้องได้ผลเท่ากัน และเท่ากับของเพื่อนทุกคน

```text
accuracy = 0.880
```

`random_state` คือเลขตั้งต้นของการสุ่ม เมื่อเลขเท่าเดิม การแบ่งข้อมูลก็เหมือนเดิม คำตอบของพี่เลี้ยงข้อ 1 คือ: ทั้ง 0.905 และ 0.865 ไม่ใช่ตัวเลขที่ใช้อ้างอิงได้ ตัวเลขที่ทำซ้ำได้คือ **0.880**

### ขั้นที่ 5 ดูสถานะด้วย `git status`

![ภาพเคลื่อนไหว git status เห็น Untracked files แล้ว git add สองไฟล์ และ git status อีกครั้งเห็น Changes to be committed](assets/lab2-c-status-add.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 5 และ 6 (10 วินาที วนซ้ำ)*

```bash
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	complaints.csv
	make_data.py
	model.pkl
	result.txt
	train.py

nothing added to commit but untracked files present (use "git add" to track)
```

**Untracked files** คือไฟล์ที่อยู่ใน working directory แต่ Git ยังไม่ได้ติดตาม ตอนนี้ทั้ง 5 ไฟล์ยังไม่อยู่ในประวัติ

### ขั้นที่ 6 เลือกไฟล์เข้า staging area ด้วย `git add`

เราเลือกเฉพาะไฟล์โค้ด 2 ไฟล์

```bash
git add train.py make_data.py
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	new file:   make_data.py
	new file:   train.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	complaints.csv
	model.pkl
	result.txt
```

**Changes to be committed** คือ staging area ไฟล์ 2 ตัวนี้จะเข้า commit ถัดไป ส่วนอีก 3 ไฟล์ยังอยู่ที่เดิม: ไฟล์ข้อมูลกับโมเดลไม่ควรเข้า Git และ `result.txt` เราจะเก็บใน LAB 3 พร้อมกับการตั้ง `.gitignore`

### ขั้นที่ 7 สร้าง commit

![ภาพเคลื่อนไหว git commit พร้อมข้อความ แล้ว git log --oneline และ git status](assets/lab2-d-commit-log.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 7 และ 8 (12 วินาที วนซ้ำ)*

```bash
git commit -m "Add training script with fixed random_state"
```

```text
[main ed212b4] Add training script with fixed random_state
 2 files changed, 84 insertions(+)
 create mode 100644 make_data.py
 create mode 100644 train.py
```

ข้อความหลัง `-m` ควรบอกว่า commit นี้ทำอะไร คนที่อ่านประวัติภายหลังจะเห็นข้อความนี้ก่อนเห็นโค้ด

### ขั้นที่ 8 ดูประวัติ และดูว่ายังไม่ได้ส่งขึ้น GitHub

```bash
git log --oneline
git status
```

```text
ed212b4 (HEAD -> main) Add training script with fixed random_state
af1c8f3 (origin/main, origin/HEAD) Initial commit
```

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	complaints.csv
	model.pkl
	result.txt

nothing added to commit but untracked files present (use "git add" to track)
```

ป้ายใน `git log` บอกว่า `main` ในเครื่องเราอยู่ที่ commit ใหม่ ส่วน `origin/main` ยังอยู่ที่ commit เดิม ตรงกับข้อความ `ahead of 'origin/main' by 1 commit`: เครื่องเรามี commit ที่ GitHub ยังไม่มี 1 ตัว ถ้าลบ container ตอนนี้ commit นี้จะหาย

ถ้าคำสั่งใดของ Git ค้างที่เครื่องหมาย `:` หรือ `(END)` แปลว่าผลยาวกว่าหน้าจอ ให้กด `q` เพื่อออก

### ขั้นที่ 9 ส่งขึ้น GitHub ด้วย `git push`

```bash
git push
```

บรรทัดสุดท้ายต้องเป็นรูปแบบนี้

```text
To https://github.com/<ชื่อผู้ใช้>/complaint-urgency.git
   af1c8f3..ed212b4  main -> main
```

Git ไม่ถาม token อีก เพราะจำไว้จากขั้น clone ถ้าเกิน 4 ชั่วโมงแล้ว Git จะถามใหม่ ให้วาง token เดิม

### ขั้นที่ 10 ตรวจบน GitHub

เปิดหน้า repository บน GitHub แล้วกดรีเฟรช ต้องเห็น 3 ไฟล์: `README.md`, `make_data.py`, `train.py` และข้อความ commit ของเรา ต้อง **ไม่** เห็น `complaints.csv` และ `model.pkl`

คำถามของพี่เลี้ยงข้อ 2 และ 3 มีคำตอบแล้ว: โค้ดอยู่บน GitHub และถ้า container ถูกลบ เรา clone กลับมาได้

**ถ้าไม่ได้ผลตามนี้**

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| `FileNotFoundError: complaints.csv` | ยังไม่ได้รัน `python make_data.py` หรืออยู่ผิดโฟลเดอร์ |
| รันสองครั้งแล้วผลยังไม่เท่ากัน | ยังไม่ได้บันทึกไฟล์หลังเพิ่ม `random_state=42` |
| `Author identity unknown` ตอน commit | ยังไม่ได้ตั้ง `user.name` และ `user.email` ใน LAB 1 ขั้นที่ 8 |
| `nothing added to commit` | ยังไม่ได้ `git add` |
| `git push` ขึ้น 403 | token ไม่ได้ตั้งสิทธิ์ Contents เป็น Read and write ให้สร้าง token ใหม่ตาม LAB 1 ขั้นที่ 3–7 แล้วสั่ง `git credential-cache exit` เพื่อให้ Git ลืม token เดิม จากนั้น `git push` และวาง token ใหม่ |

---

## LAB 3 · หาว่าอะไรเปลี่ยน และกันไฟล์ที่ไม่ควรขึ้น repository

**สถานการณ์ ก** `git status` ยังฟ้องไฟล์ข้อมูลกับโมเดลทุกครั้ง และสักวันจะมีคนเผลอ `git add` ไฟล์เหล่านี้ขึ้นไป

**สถานการณ์ ข** ผลของโมเดลตกจาก 0.880 และคุณจำไม่ได้ว่าแก้อะไรไป

**ผลที่ต้องได้** GitHub มีเฉพาะโค้ด `.gitignore` และ `result.txt` และคุณชี้บรรทัดที่ทำให้ผลเปลี่ยนได้

### ขั้นที่ 1 สร้าง `.gitignore`

![ภาพเคลื่อนไหว สร้างไฟล์ .gitignore ดูเนื้อหา แล้ว git status git add และ git commit](assets/lab3-a-gitignore.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 1 ถึง 3 (16 วินาที วนซ้ำ)*

ในโฟลเดอร์ `/workspace/complaint-urgency` สร้างไฟล์ชื่อ `.gitignore` (มีจุดนำหน้า) ด้วยคำสั่งนี้

```bash
printf 'complaints.csv\nmodel.pkl\n__pycache__/\n' > .gitignore
cat .gitignore
```

```text
complaints.csv
model.pkl
__pycache__/
```

แต่ละบรรทัดคือชื่อไฟล์หรือโฟลเดอร์ที่ Git ไม่ต้องติดตาม ส่วน `__pycache__/` คือโฟลเดอร์ที่ Python สร้างเองเมื่อรันโค้ด ไม่ใช่งานของเรา

### ขั้นที่ 2 ดูผลของ `.gitignore`

```bash
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.gitignore
	result.txt

nothing added to commit but untracked files present (use "git add" to track)
```

`complaints.csv` และ `model.pkl` หายไปจากรายการ ไฟล์ยังอยู่ในโฟลเดอร์ แต่ Git ไม่สนใจแล้ว

### ขั้นที่ 3 commit `.gitignore` พร้อมผลวัด

```bash
git add .gitignore result.txt
git commit -m "Ignore data and model files, track result"
```

```text
[main bfc8b3e] Ignore data and model files, track result
 2 files changed, 4 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 result.txt
```

เราเก็บ `result.txt` เพราะเป็นไฟล์ข้อความขนาดเล็ก และทำให้แต่ละ commit บอกได้ว่าโค้ดรุ่นนั้นได้ผลเท่าไร

### ขั้นที่ 4 สถานการณ์: ลองแก้แล้วลืม

จำลองเหตุการณ์เย็นวันศุกร์: คุณอยากรู้ว่าถ้าไม่ใช้จำนวนวันที่ส่งช้า โมเดลจะเป็นอย่างไร

เปิด `train.py` ลบ `"days_late", ` ออกจาก `FEATURES` ให้เหลือแบบนี้ แล้วกด `Ctrl+S`

```python
FEATURES = ["order_value", "prev_complaints",
            "contact_count", "message_length", "is_vip"]
```

```bash
python train.py
```

บรรทัดสุดท้าย

```text
accuracy = 0.858
```

สมมติว่าคุณปิดเครื่องกลับบ้าน และวันจันทร์จำไม่ได้แล้วว่าแก้อะไร รู้แค่ว่าผลไม่ใช่ 0.880

### ขั้นที่ 5 หาสิ่งที่เปลี่ยนด้วย `git status` และ `git diff`

![ภาพเคลื่อนไหว รัน python train.py ได้ 0.858 แล้ว git status เห็น modified และ git diff เห็นบรรทัดที่เปลี่ยน](assets/lab3-b-status-diff.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 4 และ 5 (12 วินาที วนซ้ำ)*

```bash
git status
```

```text
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   result.txt
	modified:   train.py
```

`modified` บอกว่าสองไฟล์นี้ต่างจาก commit ล่าสุด ดูต่อว่าต่างตรงไหน

```bash
git diff
```

```text
diff --git a/result.txt b/result.txt
index 47861fc..c93b5bb 100644
--- a/result.txt
+++ b/result.txt
@@ -1 +1 @@
-accuracy = 0.880
+accuracy = 0.858
diff --git a/train.py b/train.py
index dff7999..acef22b 100644
--- a/train.py
+++ b/train.py
@@ -4,7 +4,7 @@ from sklearn.linear_model import LogisticRegression
 from sklearn.metrics import accuracy_score
 from sklearn.model_selection import train_test_split
 
-FEATURES = ["order_value", "days_late", "prev_complaints",
+FEATURES = ["order_value", "prev_complaints",
             "contact_count", "message_length", "is_vip"]
 
 df = pd.read_csv("complaints.csv")
```

| สัญลักษณ์ | ความหมาย |
|---|---|
| บรรทัดที่ขึ้นต้นด้วย `-` | ของเดิมใน commit ล่าสุด |
| บรรทัดที่ขึ้นต้นด้วย `+` | ของใหม่ใน working directory |
| `@@ -4,7 +4,7 @@` | ตำแหน่งบรรทัดที่เปลี่ยนในไฟล์ |

คำตอบชัดเจน: `days_late` ถูกลบออกจาก `FEATURES` และ accuracy ลดจาก 0.880 เป็น 0.858

### ขั้นที่ 6 เก็บการทดลองนี้เป็น commit

![ภาพเคลื่อนไหว git add สองไฟล์ git commit แล้ว git log --oneline และ git diff HEAD~1 HEAD -- result.txt](assets/lab3-c-log-compare.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Terminal ใน JupyterLab ครอบคลุมขั้นที่ 6 ถึง 8 (14 วินาที วนซ้ำ)*

ผลการทดลองมีค่า แม้จะแย่ลง เราเก็บไว้เป็นหลักฐานว่าเคยลองแล้ว

```bash
git add train.py result.txt
git commit -m "Experiment: train without days_late"
```

```text
[main b0a5430] Experiment: train without days_late
 2 files changed, 2 insertions(+), 2 deletions(-)
```

### ขั้นที่ 7 อ่านประวัติด้วย `git log`

```bash
git log --oneline
```

```text
b0a5430 (HEAD -> main) Experiment: train without days_late
bfc8b3e Ignore data and model files, track result
ed212b4 (origin/main, origin/HEAD) Add training script with fixed random_state
af1c8f3 Initial commit
```

commit ล่าสุดอยู่บนสุด ป้าย `origin/main` อยู่ที่ commit ที่สอง แปลว่า GitHub ยังไม่มี 2 commit บนสุด ถ้าต้องการเห็นผู้ทำและเวลา ใช้ `git log -1` เพื่อดู commit ล่าสุดแบบเต็ม

```bash
git log -1
```

```text
commit b0a543066689d0ddec508b4a3aa58b496a4cf8f4 (HEAD -> main)
Author: Somchai Student <student@example.com>
Date:   Wed Dec 9 08:03:18 2026 +0700

    Experiment: train without days_late
```

### ขั้นที่ 8 เทียบผลของสอง commit

`HEAD` คือ commit ล่าสุด และ `HEAD~1` คือ commit ก่อนหน้าหนึ่งขั้น

```bash
git diff HEAD~1 HEAD -- result.txt
```

```text
diff --git a/result.txt b/result.txt
index 47861fc..c93b5bb 100644
--- a/result.txt
+++ b/result.txt
@@ -1 +1 @@
-accuracy = 0.880
+accuracy = 0.858
```

เพราะเราเก็บ `result.txt` ไว้ใน Git เราจึงถามได้ว่าผลของสองรุ่นต่างกันเท่าไรโดยไม่ต้องเทรนใหม่

### ขั้นที่ 9 ใส่ feature กลับ แล้วส่งขึ้น GitHub

เปิด `train.py` ใส่ `"days_late", ` กลับเข้าไปใน `FEATURES` ให้เหมือนเดิม แล้วกด `Ctrl+S`

```python
FEATURES = ["order_value", "days_late", "prev_complaints",
            "contact_count", "message_length", "is_vip"]
```

```bash
python train.py
```

บรรทัดสุดท้ายต้องกลับเป็น `accuracy = 0.880` ถ้ายังไม่ใช่ ให้ตรวจ `FEATURES` อีกครั้งก่อนไปต่อ เมื่อได้ 0.880 แล้วจึง commit และส่งขึ้น GitHub

```bash
git add train.py result.txt
git commit -m "Put days_late back: accuracy returns to 0.880"
git push
```

`git push` ต้องจบด้วย `main -> main`

### ขั้นที่ 10 ตรวจผลบน GitHub

```bash
git log --oneline
```

```text
f1f4b8a (HEAD -> main, origin/main, origin/HEAD) Put days_late back: accuracy returns to 0.880
b0a5430 Experiment: train without days_late
bfc8b3e Ignore data and model files, track result
ed212b4 Add training script with fixed random_state
af1c8f3 Initial commit
```

ป้าย `origin/main` กลับมาอยู่ที่ commit บนสุด แปลว่า GitHub มีครบทั้ง 5 commit แล้ว

เปิดหน้า repository บน GitHub ต้องเห็น 5 ไฟล์: `.gitignore`, `README.md`, `make_data.py`, `result.txt`, `train.py` และไม่มี `complaints.csv` กับ `model.pkl` กดที่ข้อความ **5 Commits** จะเห็นประวัติตรงกับ `git log --oneline`

**ถ้าไม่ได้ผลตามนี้**

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| `git status` ยังเห็น `complaints.csv` | ชื่อใน `.gitignore` สะกดไม่ตรง หรือไฟล์ชื่อ `gitignore` ไม่มีจุดนำหน้า ถ้าเคย `git add` ไฟล์นั้นไปแล้ว `.gitignore` จะไม่มีผลกับไฟล์นั้น |
| `git diff` ไม่แสดงอะไร | ยังไม่ได้บันทึกไฟล์ หรือ `git add` ไปแล้ว ให้ใช้ `git diff --staged` |
| accuracy ไม่กลับเป็น 0.880 | `FEATURES` ยังไม่เหมือนเดิม ใช้ `git diff HEAD~2 -- train.py` เทียบกับรุ่นที่ถูก |
| `fatal: bad revision 'HEAD~1'` หรือ `fatal: ambiguous argument 'HEAD~1'` | repository มี commit เดียว จึงไม่มี commit ก่อนหน้าให้เทียบ ให้ตรวจด้วย `git log --oneline` |

---

## สรุปของสัปดาห์

| คำถามของพี่เลี้ยง | คำตอบหลังทำ LAB |
|---|---|
| ตัวเลขไหนคือของจริง | 0.880 เพราะตั้ง `random_state` แล้วรันซ้ำได้ผลเท่าเดิม |
| โค้ดอยู่ที่ไหน | private repository `complaint-urgency` บน GitHub |
| ถ้า container ถูกลบ เหลืออะไร | ทุก commit ที่ `push` แล้ว ส่วนข้อมูลสร้างใหม่ได้ด้วย `make_data.py` |
| ทำไมผลถึงเปลี่ยน | `git diff` ชี้ว่า `days_late` ถูกลบออกจาก `FEATURES` |

สิ่งที่ยังค้าง และจะทำใน Week 03: คำเตือน `ConvergenceWarning` ยังอยู่ และ accuracy 0.880 ยังไม่ได้บอกว่าโมเดลจับคำร้องเร่งด่วนได้กี่เรื่อง เราจะแก้ทั้งสองเรื่องบน branch แยก โดยไม่ทำให้รุ่นที่ใช้ได้บน `main` เสียหาย

## สิ่งที่ต้องส่ง

1. ลิงก์ repository `complaint-urgency` (ผู้สอนจะแจ้งวิธีเชิญเข้า repository)
2. ภาพหน้าจอผลของ `git log --oneline` ที่มี 5 commit
3. คำตอบสั้น ๆ 2 ข้อ: (ก) ทำไม `model.pkl` จึงไม่ควรอยู่ใน Git (ข) ถ้าเพื่อนรัน `train.py` ของเราแล้วได้ 0.880 เท่ากัน แปลว่าอะไร

## อ้างอิง

- GitHub Docs, [Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
- GitHub Docs, [About large files on GitHub](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)
- Git, [git-credential-cache](https://git-scm.com/docs/git-credential-cache) และ [gitignore](https://git-scm.com/docs/gitignore)
- scikit-learn, [train_test_split](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html)

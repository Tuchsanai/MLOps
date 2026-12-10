# Week 02 — เริ่มใช้ Git กับ GitHub ในงาน ML

**Machine Learning Operations (MLOps)** · Git สำหรับงาน ML สัปดาห์ที่ 1 จาก 3

สัปดาห์นี้ผู้เรียนจะเก็บโค้ดเทรนโมเดลขึ้น GitHub เป็นครั้งแรก และใช้ Git ตอบคำถามสามข้อที่งาน ML ถูกถามเสมอ: โค้ดอยู่ที่ไหน ผลที่รายงานมาจากโค้ดรุ่นใด และระหว่างสองรุ่นมีอะไรเปลี่ยน

ทุก LAB ทำใน container `devtools` ที่สร้างไว้ใน [Week 01](../week01/01_Docker_VSCode_Setup/README.md) พิมพ์คำสั่งใน **Terminal ของ JupyterLab** ที่ `localhost:8885/lab`

ข้อมูล ณ วันที่ 9 ธันวาคม 2026 · ผลลัพธ์ของคำสั่งในบทนี้ได้จากการรันจริงใน image `tuchsanai/devtools:2569_2` (git 2.56.1, Python 3.12.3, scikit-learn 1.9.1) · ข้อมูลคำร้องเป็นข้อมูลสมมติที่สร้างด้วยสคริปต์ · ภาพหน้า GitHub เป็นภาพหน้าจอจริง เปลี่ยนชื่อบัญชีเป็น `student` และแทนค่า token ด้วยตัวอักษร `X` · ภาพเคลื่อนไหวของ Terminal ใช้ธีมสีเข้มเพื่อให้อ่านง่าย หน้าจอของผู้เรียนเป็นพื้นขาวตามค่าเริ่มต้น ข้อความที่แสดงเหมือนกัน

> **สไลด์ประกอบการสอน:** [Week02_Git_Slides.html](Week02_Git_Slides.html) (113 หน้า · Single-file HTML เปิดในเบราว์เซอร์ได้ทันที · ลูกศรเปลี่ยนหน้า · ปุ่ม O เปิดสารบัญ · คลิกภาพเพื่อขยาย)

## ลำดับของบท

บทนี้สลับทฤษฎีกับการลงมือทำเป็น 3 รอบ แต่ละรอบเรียนเฉพาะแนวคิดที่ LAB ถัดไปต้องใช้ แล้วลงมือทันที

| ส่วน | เรื่อง | ผลที่ต้องได้ |
|---|---|---|
| [1](#1-สถานการณ์ของสัปดาห์นี้-งานอยู่ในเครื่องเดียว) | สถานการณ์ของสัปดาห์นี้ | เข้าใจโจทย์และคำถามสามข้อของพี่เลี้ยงก่อนลงมือ |
| [2](#2-พื้นฐาน-git-github-และ-token) | พื้นฐาน Git, GitHub และ token | บอกได้ว่า Git เกิดจากปัญหาใด Git กับ GitHub ต่างกันอย่างไร และทำไมต้องใช้ personal access token |
| [LAB 1](#lab-1--สร้าง-private-repository-และ-token-แล้ว-clone-เข้า-devtools) | private repository, token, `config`, `clone` | มีโฟลเดอร์ `/workspace/complaint-urgency` ที่ต่อกับ GitHub |
| [3](#3-ผลของโมเดลขึ้นกับอะไร-และ-git-เก็บงานอย่างไร) | reproducibility, commit, พื้นที่ 3 ส่วน, `origin/main` | อธิบายได้ว่าทำไมต้องตั้ง `random_state` และไฟล์เดินทางจากโฟลเดอร์ขึ้น GitHub อย่างไร |
| [LAB 2](#lab-2--commit-แรก-โค้ดเทรนที่ทำซ้ำได้) | `status`, `add`, `commit`, `push` | โค้ดเทรนที่ได้ผลเท่ากันทุกครั้งอยู่บน GitHub |
| [4](#4-คุมสิ่งที่เข้า-git-และไล่หาความต่าง) | อะไรควรอยู่ใน Git, `.gitignore`, Git ช่วยงาน ML ตรงไหน | บอกได้ว่าไฟล์ใดไม่ควรขึ้น repository และใช้คำสั่งใดหาสิ่งที่เปลี่ยน |
| [LAB 3](#lab-3--หาว่าอะไรเปลี่ยน-และกันไฟล์ที่ไม่ควรขึ้น-repository) | `diff`, `log`, `.gitignore` | บอกได้ว่าบรรทัดใดทำให้ผลเปลี่ยน และ GitHub ไม่มีไฟล์ข้อมูลกับโมเดล |
| [ภาคผนวก](#ภาคผนวก-อ้างอิงคำสั่ง-git-ของสัปดาห์นี้) | `fetch`, `pull`, `init`, `config`, สรุปคำสั่ง | เปิดดูเมื่อพบสถานการณ์จริง |

---

## 1. สถานการณ์ของสัปดาห์นี้: "งานอยู่ในเครื่องเดียว"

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

## 2. พื้นฐาน Git, GitHub และ token

หัวข้อนี้ปูพื้นที่ต้องใช้ใน LAB 1: ทำไมต้องมี version control, Git กับ GitHub ต่างกันอย่างไร และทำไม GitHub ต้องใช้ token แทนรหัสผ่าน

### 2.1 ปัญหาของการเก็บรุ่นด้วยชื่อไฟล์

![ภาพจำลอง นักศึกษานั่งกุมศีรษะหน้าจอตอนดึก บนจอมีไฟล์ train.py, train_v2.py, train_v2_fix.py, train_final.py และ train_final_ใช้อันนี้.py](assets/git-01-pain.jpg)

*ภาพจำลองสร้างด้วย AI (cyolo1) ไม่ใช่ภาพเหตุการณ์จริง*

สมมติว่าเราเทรนโมเดลมาสองสัปดาห์ ทุกครั้งที่จะแก้ไขโค้ด เรากลัวว่าโค้ดเดิมที่ใช้ได้จะเสียหาย จึงคัดลอกไฟล์เก็บไว้ก่อนแล้วตั้งชื่อใหม่ โฟลเดอร์งานจึงมีไฟล์ลักษณะนี้

```text
train.py
train_v2.py
train_v2_fix.py
train_final.py
train_final_ใช้อันนี้.py
```

วิธีนี้คือ **การเก็บรุ่นด้วยชื่อไฟล์** ซึ่งใช้ได้ในช่วงสองสามวันแรก แต่เมื่อจำนวนไฟล์เพิ่มขึ้น ชื่อไฟล์ไม่สามารถบอกได้ว่าไฟล์ใดใหม่กว่าและไฟล์ใดตรงกับผลที่รายงาน นอกจากนี้ เมื่อทำงานเป็นทีม การส่งไฟล์คัดลอกไปมาทำให้ไม่มีบันทึกตรวจสอบว่าใครแก้อะไรและเมื่อไร

![การ์ตูน 3 ช่อง ช่องแรกถามว่าไฟล์ไหนคือรุ่นในรายงาน ช่องสองถามว่าต่างกันตรงบรรทัดไหน ช่องสามเครื่องเสียและงานอยู่ในเครื่องเดียว](assets/git-02-three-problems.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

| ข้อ | ปัญหา | ตัวอย่างในงาน ML |
|---|---|---|
| 1 | ไม่รู้ว่าไฟล์ใดคือรุ่นที่ให้ผลในรายงาน | รายงาน `accuracy = 0.905` ไปแล้ว แต่บอกไม่ได้ว่าได้จาก `train_v2_fix.py` หรือ `train_final.py` |
| 2 | ไม่รู้ว่าสองไฟล์ต่างกันตรงบรรทัดใด | ต้องเปิด `train_v2.py` กับ `train_final.py` แล้วเทียบด้วยตาทีละบรรทัด |
| 3 | งานทั้งหมดอยู่ในเครื่องเดียว | เครื่องเสียหรือ container ถูกลบ งานสองสัปดาห์สูญหายทั้งหมด |

แนวคิดการแก้ปัญหาเปรียบได้กับจุดบันทึกในวิดีโอเกม (save point) ที่ให้เราบันทึกสถานะของงานไว้เป็นจุดที่ชัดเจนและตรวจสอบย้อนหลังได้โดยไม่ต้องคัดลอกไฟล์ซ้ำหลายชื่อ

### 2.2 version control และกำเนิดของ Git

เครื่องมือที่ช่วยเปรียบเทียบสิ่งที่แก้ไขและเก็บรุ่นของไฟล์ไว้เปิดดูย้อนหลังเมื่อเราสั่งบันทึกเรียกว่า **version control system (VCS)** ในกรณีของ Git ระบบจะเก็บรุ่นของงานเมื่อเราสั่ง `commit` ซึ่งตอบความต้องการทั้ง 4 ด้านจากปัญหาในข้อ 2.1

| สิ่งที่ต้องการ | แก้ปัญหาข้อ | กลไกของ Git | อ่านต่อ |
|---|---|---|---|
| มี `train.py` ไฟล์เดียว แต่ตรวจสอบรุ่นเก่าได้ทั้งหมด | 1 | `commit` และสายประวัติ | 3.3 |
| รู้ว่าแต่ละรุ่นแก้อะไร ใครแก้ และเมื่อไร | 1, 2 | ข้อความ commit และ `git diff` | 3.3 |
| เลือกได้ว่ารุ่นนี้จะบันทึกไฟล์ใด | 1 | พื้นที่ 3 ส่วน และ `.gitignore` | 3.4, 4.2 |
| มีสำเนาของงานและประวัติอยู่นอกเครื่อง | 3 | GitHub (`origin`) และ `git push` | 2.3, 3.5 |

ระบบ version control แบ่งตามสถาปัตยกรรมได้เป็น 2 แบบ เมื่อพิจารณาในสถานการณ์ที่ไม่มีเครือข่ายจะเห็นความแตกต่างชัดเจน คือ **Centralized VCS** (เช่น Subversion) เก็บประวัติไว้ที่เซิร์ฟเวอร์กลาง ผู้ใช้แก้ไขไฟล์ในเครื่องได้แต่ต้องเชื่อมต่อเซิร์ฟเวอร์กลางจึงจะ commit ได้ ส่วน **Distributed VCS** (เช่น Git และ Mercurial) ให้แต่ละเครื่องมี local repository พร้อมประวัติของโปรเจกต์อยู่ในเครื่องของตนเอง จึงสามารถ commit งานลงในเครื่องได้แม้ไม่มีอินเทอร์เน็ต แล้วค่อยส่งงานขึ้นไปรวมกับทีมเมื่อมีเครือข่าย

![การ์ตูน เปรียบเทียบ Centralized VCS ที่พึ่งพา Central Server เพียงจุดเดียว กับ Distributed VCS (Git) ที่แต่ละเครื่องมี Local Repo และซิงก์กับ Remote origin](assets/git-05-centralized-vs-distributed.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

**Git** ถูกสร้างขึ้นในเดือนเมษายน ค.ศ. 2005 โดย Linus Torvalds ผู้ริเริ่มพัฒนา **Linux kernel** ตั้งแต่ปี ค.ศ. 1991 เดิมชุมชนพัฒนา Linux kernel ใช้ระบบ distributed เชิงพาณิชย์ชื่อ **BitKeeper** ตั้งแต่ปี ค.ศ. 2002 แต่เมื่อบริษัทผู้พัฒนา BitKeeper ยุติการให้สิทธิ์ใช้งานฟรีในปี ค.ศ. 2005 Linus Torvalds จึงพัฒนา Git ขึ้นมาเป็นซอฟต์แวร์ open source ที่ทำงานรวดเร็ว กระจายศูนย์สมบูรณ์ และตรวจสอบความถูกต้องของประวัติได้ด้วยรหัสแฮช ต่อมาในปี ค.ศ. 2008 มีบริการคลาวด์ **GitHub** สำหรับฝาก Git repository และในปี ค.ศ. 2018 บริษัท Microsoft เข้าซื้อกิจการ GitHub ปัจจุบัน Git เป็นฐานของระบบนิเวศ DevOps และ MLOps เช่น GitHub, GitLab และ Bitbucket

![การ์ตูนไทม์ไลน์เส้นทางกำเนิด Git และ GitHub แสดง 5 เหตุการณ์ตั้งแต่ 1991 Linux kernel, 2002 BitKeeper, เม.ย. 2005 Git, 2008 GitHub และ 2018 Microsoft ซื้อ GitHub พร้อมไอคอนรูปคนแบบไม่มีหน้า](assets/git-06-git-origin-timeline.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

ในงาน Machine Learning ทีมมักเทรนโมเดลในหลายสภาพแวดล้อม ทั้งเครื่องส่วนตัว container `devtools` และเครื่องเซิร์ฟเวอร์ GPU การที่ Git เป็นระบบแบบ distributed ทำให้ผู้พัฒนาบันทึกการทดลองเป็น commit ในเครื่องของตนเองได้ทันทีแม้ไม่มีอินเทอร์เน็ต และเมื่อสั่ง `git push` สำเร็จไปยัง remote repository จึงจะมีสำเนาของประวัติการทดลองเก็บไว้นอกเครื่อง

### 2.3 Git กับ GitHub

**Git** คือโปรแกรม open source ที่ติดตั้งและทำงานในเครื่องของเรา (ในวิชานี้คือใน container `devtools`) ส่วน **GitHub** คือบริการคลาวด์สำหรับเก็บ Git repository บนอินเทอร์เน็ตเพื่อให้ทีมเข้าถึงร่วมกันได้ GitHub ไม่ใช่ open source โดยมีทั้งแผนใช้งานฟรีและแบบชำระเงิน

![การ์ตูน เปรียบเทียบ Git (Local) ใน devtools กับ GitHub (Remote: origin) ที่เก็บ Private repository ชื่อ complaint-urgency เชื่อมต่อกันด้วย git clone และ git push ผ่าน HTTPS และ token](assets/git-07-git-vs-github.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

| คำ | ความหมาย |
|---|---|
| local repository | repository ในเครื่องของเรา ในวิชานี้คือใน container `devtools` |
| remote repository | repository อีกแห่งหนึ่งที่เชื่อมต่อด้วย โดยคำว่า remote คือชื่อที่ตั้งให้ repository ปลายทางนั้น ใน LAB นี้ `git clone` ตั้งชื่อ remote ที่ชี้ไปยัง `complaint-urgency` บน GitHub ว่า `origin` |
| `git clone` | คัดลอก repository พร้อมประวัติจาก GitHub ลงมาในเครื่อง ทำครั้งเดียวตอนเริ่มต้น |
| `git push` | ส่ง commit ใหม่จากเครื่องขึ้นไปยัง `origin` บน GitHub |
| private repository | repository ที่มองเห็นได้เฉพาะเจ้าของและผู้ที่ได้รับเชิญ เช่น `complaint-urgency` |

commit ที่สร้างในเครื่องแต่ยังไม่ได้ `git push` จะอยู่ใน `devtools` เท่านั้น หาก container ถูกลบก่อนส่งขึ้น GitHub งานส่วนนั้นจะสูญหาย

### 2.4 Personal Access Token (PAT)

ก่อนสร้าง token ใน LAB 1 ต้องเข้าใจ 3 เรื่อง: ทำไม GitHub ไม่รับรหัสผ่าน, token ที่วิชานี้ใช้จำกัดอะไรได้บ้าง และอะไรที่ห้ามทำกับ token

**ทำไม GitHub ไม่รับรหัสผ่าน**

![การ์ตูน เส้นทางจาก devtools ไป GitHub สองเส้น เส้นบนกุญแจ Password ถูกประตูแดงกั้นไว้ เส้นล่างบัตร github_pat_ ผ่านประตูเขียวทาง HTTPS ไปถึง complaint-urgency](assets/git-13-pat-why.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

รหัสผ่านบัญชีเปรียบเหมือนกุญแจที่ไขได้ทุกอย่างในบัญชี GitHub จึงไม่รับรหัสผ่านเมื่อใช้ Git ผ่าน HTTPS (`git clone`, `git push`) เราต้องใช้ **personal access token (PAT)** แทน token เป็นข้อความยาวที่ขึ้นต้นด้วย `github_pat_` และถ้า token หลุด เราลบเฉพาะ token นั้นทิ้งได้โดยไม่ต้องเปลี่ยนรหัสผ่านบัญชี

**token แบบ fine-grained จำกัดได้ 3 ด้าน**

![การ์ตูน บัตร Fine-grained PAT ตรงกลาง เชื่อมกับ 3 ป้าย 1 complaint-urgency 2 Contents: Read and write 3 90 days](assets/git-14-pat-fine-grained.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

| จำกัด | ค่าที่ใช้ใน LAB | เหตุผล |
|---|---|---|
| repository ที่เข้าถึงได้ | เฉพาะ `complaint-urgency` | ถ้า token หลุด repository อื่นไม่ถูกกระทบ |
| สิทธิ์ | **Contents: Read and write** | พอสำหรับ `clone` และ `push` ถ้าเป็น Read-only จะ `push` ใน LAB 2 ไม่ผ่าน |
| อายุ | 90 วัน | ครอบคลุมช่วงที่เรียนเรื่อง Git และหมดอายุเอง |

GitHub ยังมี token แบบ classic (ขึ้นต้นด้วย `ghp_`) ซึ่งวิชานี้ไม่ใช้ เพราะ token ใบเดียวเข้าถึงได้ทุก repository ของบัญชี

**token มีค่าเท่ากับรหัสผ่าน: ห้าม 3 อย่าง**

![การ์ตูน 3 ช่องพร้อมป้ายห้าม ช่องแรกคำสั่ง git clone ที่มี TOKEN ใน URL ช่องสองกุญแจอยู่ในไฟล์ .env ช่องสามถ่ายภาพหน้าจอที่เห็นกุญแจแล้วส่งในแชต](assets/git-15-pat-dont.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

- ห้ามใส่ token ใน URL เช่น `https://<token>@github.com/...` เพราะ Git จะบันทึกลงไฟล์ `.git/config` และคำสั่งจะค้างในประวัติของ shell
- ห้ามเขียน token ลงในไฟล์ของโปรเจกต์ เช่น โค้ดหรือไฟล์ `.env`
- ห้ามส่ง token ให้ผู้อื่นหรือถ่ายภาพหน้าจอที่เห็น token

ถ้า token หลุดหรือหาย ให้ลบ token นั้นในหน้า **Settings → Developer settings → Personal access tokens** แล้วสร้างใหม่

**token ใน LAB 1 ใช้ 4 จังหวะ**

| จังหวะ | ทำที่ไหน | ทำอะไร |
|---|---|---|
| 1 สร้าง | github.com | **Settings → Developer settings → Fine-grained tokens** (LAB 1 ขั้นที่ 3–7) |
| 2 คัดลอกทันที | github.com | GitHub แสดง token ให้เห็นครั้งเดียว (ขั้นที่ 7) |
| 3 ให้ Git จำชั่วคราว | Terminal | `credential.helper cache` จำไว้ 4 ชั่วโมง ไม่เขียนลงไฟล์ (ขั้นที่ 9) |
| 4 วางแทนรหัสผ่าน | Terminal | วางที่ช่อง `Password` ตอน `git clone` (ขั้นที่ 10) |

---

## LAB 1 · สร้าง private repository และ token แล้ว clone เข้า devtools

**สถานการณ์** โค้ดเทรนอยู่ใน container เครื่องเดียว ทีมต้องมีที่เก็บกลางที่คนนอกมองไม่เห็น และ `devtools` ต้องส่งงานขึ้นไปได้โดยไม่ใช้รหัสผ่านบัญชี

**ผลที่ต้องได้** โฟลเดอร์ `/workspace/complaint-urgency` ใน `devtools` ที่ `git status` ขึ้น `Your branch is up to date with 'origin/main'`

LAB 1 มี 3 ช่วง (ช่วงที่ 1–2 ทำในเบราว์เซอร์ที่ [github.com](https://github.com) ต้องมีบัญชีและเข้าสู่ระบบแล้ว)

| ช่วง | ขั้นที่ | ทำที่ไหน | ผลที่ได้ |
|---|---|---|---|
| 1 สร้าง private repository | 1–2 | github.com | repository `complaint-urgency` |
| 2 สร้าง token | 3–7 | github.com | token ที่ขึ้นต้นด้วย `github_pat_` เก็บไว้ในที่ปลอดภัย |
| 3 ตั้งค่า Git และ clone | 8–11 | Terminal ของ JupyterLab | โฟลเดอร์ `/workspace/complaint-urgency` |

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

> **ช่วงสร้าง token (ขั้นที่ 3–7)** ทำในเบราว์เซอร์ทั้งหมด ภาพเคลื่อนไหวแต่ละภาพเป็นหน้า GitHub ทั้งหน้าจอ เปลี่ยนภาพทุก 2–2.5 วินาที เลขในกรอบแดงตรงกับเลขข้อใต้ภาพ ระหว่างทาง GitHub อาจขอให้ยืนยันรหัสผ่านหรือ 2FA อีกครั้ง (sudo mode) ให้ยืนยันตามปกติ แล้วทำขั้นต่อไป

### ขั้นที่ 3 ไปที่หน้าสร้าง token

![ภาพเคลื่อนไหว หน้า GitHub ทั้งหน้าจอ คลิกรูปโปรไฟล์ เลือก Settings เลื่อนเมนูซ้ายไปที่ Developer settings เลือก Personal access tokens และ Fine-grained tokens แล้วกด Generate new token](assets/lab1-p1-token-menu.gif)

*ภาพเคลื่อนไหวจากภาพหน้าจอจริงของ GitHub ทั้งหน้าจอ แถบที่อยู่ด้านบน กรอบแดง เลขกำกับ และแถบคำอธิบายเพิ่มเข้าไปภายหลัง*

1. คลิก **รูปโปรไฟล์** มุมขวาบน แล้วเลือก **Settings**
2. เลื่อนเมนูด้านซ้ายลงล่างสุด คลิก **Developer settings**
3. คลิก **Personal access tokens** แล้วเลือก **Fine-grained tokens**
4. กด **Generate new token**

ทางลัด: พิมพ์ `github.com/settings/personal-access-tokens/new` ในแถบที่อยู่ จะไปถึงฟอร์มเดียวกัน

### ขั้นที่ 4 ตั้งชื่อ อายุ และจำกัดให้ token เข้าถึง repository เดียว

![ภาพเคลื่อนไหว ฟอร์ม New fine-grained personal access token พิมพ์ชื่อ devtools-mlops เลือกอายุ 90 days เลือก Only select repositories แล้วเลือก complaint-urgency](assets/lab1-p2-token-form.gif)

*ภาพเคลื่อนไหวจากภาพหน้าจอจริงของ GitHub ครอบคลุมขั้นที่ 4 และ 5*

1. ช่อง **Token name** พิมพ์ `devtools-mlops`
2. ที่ **Expiration** เลือก **90 days** (ช่อง **Resource owner** ปล่อยเป็นชื่อบัญชีของเรา)

### ขั้นที่ 5 เลือก repository ที่ token เข้าถึงได้

3. ที่ **Repository access** เลือก **Only select repositories**
4. คลิก **Select repositories** พิมพ์ `complaint-urgency` แล้วติ๊กเลือก ปิดหน้าต่างเลือก แล้วตรวจว่าขึ้น **Selected 1 repository.**

### ขั้นที่ 6 ให้สิทธิ์ Contents แบบ Read and write

![ภาพเคลื่อนไหว ส่วน Permissions กด Add permissions ค้นหาและติ๊ก Contents เปลี่ยน Access เป็น Read and write แล้วตรวจว่ามี Metadata Read-only](assets/lab1-p3-token-permission.gif)

*ภาพเคลื่อนไหวจากภาพหน้าจอจริงของ GitHub*

1. ที่หัวข้อ **Permissions** กด **Add permissions** พิมพ์ `Contents` แล้วติ๊กเลือก
2. ที่แถว **Contents** คลิกปุ่ม **Access: Read-only** แล้วเลือก **Read and write**
3. ตรวจว่าแถว Contents เป็น **Read and write** ส่วน **Metadata: Read-only** GitHub เพิ่มให้เอง ไม่ต้องแก้

ถ้าปล่อย Contents เป็น Read-only ขั้นที่ 10 จะ `clone` ได้ แต่ `git push` ใน LAB 2 จะไม่ผ่าน

### ขั้นที่ 7 สร้าง token และคัดลอกเก็บไว้

![ภาพเคลื่อนไหว กด Generate token กด Generate token ในหน้าต่างยืนยัน แล้วกดปุ่มคัดลอก token ที่ขึ้นต้นด้วย github_pat_](assets/lab1-p4-token-generate.gif)

*ภาพเคลื่อนไหวจากภาพหน้าจอจริงของ GitHub ค่า token ในภาพถูกแทนด้วยตัวอักษร X และ token นี้ถูกลบทิ้งแล้ว*

1. เลื่อนลงล่างสุด กด **Generate token**
2. GitHub แสดงสรุป: 2 permissions for 1 repository กด **Generate token** อีกครั้ง
3. กดปุ่มคัดลอกท้ายช่อง token แล้ววางเก็บไว้ในที่ปลอดภัยบนเครื่องของเรา เช่น โปรแกรมจัดการรหัสผ่าน ห้ามเก็บไว้ในโฟลเดอร์ของโปรเจกต์ และต้องใช้ token นี้อีกใน Week 03 และ 04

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
2. ที่ `Password` **วาง token** (ไม่ใช่รหัสผ่านบัญชี) ด้วย `Ctrl+Shift+V` หรือคลิกขวาแล้วเลือก **Paste** (บางเบราว์เซอร์ `Ctrl+V` ใน Terminal ของ JupyterLab ไม่ทำงาน) จากนั้นกด Enter ขณะวางจะไม่มีตัวอักษรหรือ `*` ขึ้นบนจอ ให้วางครั้งเดียว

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
| `git push` ใน LAB 2 ขึ้น `403` หรือ `Permission ... denied` | token ได้สิทธิ์ Contents เป็น Read-only ให้แก้สิทธิ์ของ token เป็น **Read and write** ในหน้า Fine-grained tokens แล้ว push ใหม่ |

---

## 3. ผลของโมเดลขึ้นกับอะไร และ Git เก็บงานอย่างไร

หัวข้อนี้ปูพื้นที่ต้องใช้ใน LAB 2: ทำไมต้องตั้ง `random_state` และ Git บันทึกงานจากโฟลเดอร์ขึ้น GitHub ผ่านพื้นที่ใดบ้าง

### 3.1 โค้ดอย่างเดียวไม่พอจะได้ผลเดิม

ในซอฟต์แวร์ทั่วไป โค้ดรุ่นเดียวกันให้ผลเหมือนกันทุกครั้ง ในงาน ML ผลของการเทรนขึ้นกับ 4 อย่าง

| ปัจจัย | ตัวอย่างในบทนี้ | ใครเก็บรุ่น |
|---|---|---|
| โค้ด | `train.py` | Git |
| ค่าที่ตั้ง | `test_size=0.2`, รายชื่อ feature | Git (อยู่ในโค้ด) |
| ข้อมูล | `complaints.csv` | DVC (หลังจบหัวข้อ Git) |
| การสุ่ม | การแบ่ง train/test | ตั้ง `random_state` ให้คงที่ |

### 3.2 reproducibility

**Reproducibility** คือการที่คนอื่นหรือตัวเราในอนาคตรันซ้ำแล้วได้ผลเท่าเดิม ถ้าทำซ้ำไม่ได้ เราจะตอบไม่ได้ว่าโมเดลรุ่นใหม่ดีขึ้นจริง หรือแค่การสุ่มรอบนี้เข้าข้าง

ผลจากการรัน `train.py` ของบทนี้โดยไม่ตั้ง `random_state` สามครั้งติดกัน

| ครั้งที่ | accuracy |
|---|---|
| 1 | 0.865 |
| 2 | 0.905 |
| 3 | 0.885 |

โค้ดและข้อมูลเหมือนเดิมทุกครั้ง ต่างกันแค่การสุ่มแบ่งข้อมูล ผลจึงแกว่งถึง 0.04

### 3.3 commit: ภาพถ่ายและสายโซ่ linked list

![การ์ตูน นักศึกษาถือกล้องถ่ายโฟลเดอร์ที่มี train.py ไฟล์เดียว ด้านขวาเป็นภาพถ่าย 3 ใบเรียงจากเก่าไปใหม่ af1c8f3 Initial commit, ed212b4 Add training script, bfc8b3e Ignore data and model](assets/git-03-commit-snapshot.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

ข้อความ commit ในภาพย่อมาจากข้อความเต็มที่ใช้ใน LAB ได้แก่ `Add training script with fixed random_state` และ `Ignore data and model files, track result`

**commit** คือภาพถ่าย (snapshot) ของ**สิ่งที่อยู่ใน staging area ณ ตอนสั่ง commit** ซึ่งเริ่มต้นเท่ากับ commit ล่าสุด แล้วคำสั่ง `git add` จะนำเนื้อหารุ่นใหม่ของไฟล์ที่เลือกเข้าไปแทน ดังนั้นไฟล์ที่ไม่ได้แก้ไข (อย่าง `README.md`) ยังอยู่ใน commit ใหม่ด้วยรุ่นเดิม ไม่ใช่มีเฉพาะไฟล์ที่เพิ่งสั่ง `git add` ในรอบนั้น โฟลเดอร์งานจึงมี `train.py` เพียงไฟล์เดียวเสมอ ส่วนรุ่นก่อนหน้าทั้งหมดเก็บอยู่ในประวัติ

หนึ่ง commit ประกอบด้วยข้อมูลหลัก 4 ส่วน

| ส่วนของ commit | ตัวอย่างในโปรเจกต์ `complaint-urgency` |
|---|---|
| สภาพของไฟล์ทั้งหมดตาม staging area ณ ตอนสั่ง commit (`tree`) | `README.md`, `make_data.py` และ `train.py` รุ่นที่ตั้ง `random_state=42` |
| ข้อความอธิบาย (`message`) | `Add training script with fixed random_state` |
| ผู้สร้างและวันเวลา (`author`, `committer`) | `Somchai Student`, 9 ธ.ค. 2026 |
| รหัส commit ก่อนหน้า (`parent`) | `af1c8f3` (commit แรกสุดจะไม่มี `parent`) |

ประวัติของสัปดาห์นี้เป็นสายเดียวจึงอ่านได้แบบ **linked list** โดย commit ใหม่แต่ละตัวเก็บค่า `parent` ชี้กลับไปยัง commit ก่อนหน้า ยกเว้น commit แรกสุดที่ไม่มี `parent` วิธีอ่านคือเริ่มที่ `bfc8b3e` แล้วอ่านช่อง `parent` จะพบ `ed212b4` เมื่อตามต่ออีกครั้งจะถึง `af1c8f3` ซึ่งเป็นรุ่นแรก ส่วนป้าย `HEAD -> main` บอกว่าขณะนี้เรากำลังทำงานอยู่ที่ commit ล่าสุดบน branch `main` ทั้งนี้ เมื่อมีการรวมสาขาแบบ merge ใน Week 03 commit หนึ่งตัวสามารถมี `parent` ได้ 2 ตัว ประวัติของ Git โดยทั่วไปจึงเป็นกราฟ

![การ์ตูน แสดงประวัติ commit แบบ linked list เรียง af1c8f3, ed212b4 และ bfc8b3e โดยมีลูกศรชี้จาก commit ใหม่กลับไปยัง parent ป้าย HEAD -> main ชี้ที่ bfc8b3e และแถบล่างระบุว่า อ่านย้อนจากใหม่ไปเก่า ตาม parent](assets/git-08-commit-linked-list.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

รหัส commit ที่ใช้ในบทนี้เป็นรหัสแฮชแบบ SHA-1 ยาว 40 ตัวอักษร ซึ่งนิยมแสดงแบบย่อ 7 ตัวอักษร โดยคำนวณจากเนื้อหาทั้งหมดของ commit และ**รวมรหัสของ `parent` ด้วย** ทั้งนี้ commit ที่สร้างขึ้นแล้วไม่สามารถแก้ไขได้ การ "แก้ commit เก่า" แท้จริงคือการสร้าง commit ใหม่ที่มีรหัสใหม่ และ commit ทุกตัวที่ต่อจากนั้นต้องสร้างใหม่ทั้งหมดจึงได้รหัสใหม่ตามไปด้วย โครงสร้างนี้ทำให้ประวัติของ Git ตรวจสอบความถูกต้องได้

ตัวอย่างต่อไปนี้ได้จากการรันจริงกับ repository ทดลอง (รหัส commit จึงไม่ตรงกับของ LAB) เริ่มจากการดูความสัมพันธ์ `parent` ด้วยคำสั่งต่อไปนี้

```bash
git log --format="%h  parent=%p  %s"
```

ผลลัพธ์ที่ได้จากคำสั่งข้างต้น และการตรวจดูเนื้อหาภายใน commit ล่าสุดด้วย `git cat-file -p HEAD` มีดังนี้

```text
89c79c8  parent=f296bde  Add comment
f296bde  parent=f51c303  Track result
f51c303  parent=  Add training script

$ git cat-file -p HEAD
tree 03a602d57ec6790cc7cfa216ea385c4164ab9124
parent f296bde5bb8c97d5626153c57edde308417dafe7
author Somchai Student <somchai@example.com> 1796795631 +0700
committer Somchai Student <somchai@example.com> 1796795631 +0700

Add comment
```

ในงาน MLOps เมื่อรายงานค่า accuracy ให้ใส่รหัส commit กำกับไว้ด้วย เพื่อให้เพื่อนร่วมทีมสามารถเปิดดู `train.py` และ `result.txt` ของรุ่นเดียวกันแล้วลองรันซ้ำเพื่อเทียบผลได้ ซึ่งสนับสนุนแนวคิด **reproducibility** ในหัวข้อ 3.2

### 3.4 พื้นที่ 3 ส่วนในเครื่องและวงจรสู่ remote

หาก Git บันทึกทุกไฟล์ในโฟลเดอร์ทุกครั้ง ไฟล์ที่ทดลองค้างอยู่และไฟล์โมเดลขนาดใหญ่จะติดเข้าไปในประวัติด้วย Git จึงแบ่งพื้นที่ทำงานในเครื่องออกเป็น 3 ส่วนเพื่อให้เราเลือกไฟล์ก่อนบันทึก

![การ์ตูน พื้นที่ 3 ส่วนของ Git ซ้ายคือ Working directory เป็นโต๊ะทำงานมี train.py กับ model.pkl กลางคือ Staging area เป็นกล่องที่มี train.py ขวาคือ Repository เป็นชั้นเก็บกล่อง af1c8f3 มีลูกศร git add และ git commit](assets/git-04-three-areas.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

กล่อง `af1c8f3` ที่อยู่บนชั้นในภาพคือ commit แรกซึ่งมีอยู่ก่อนแล้ว commit ที่เก็บ `train.py` จะได้รหัสของตัวเอง (`ed212b4`) และวางต่อจากกล่องนี้ (รหัสนี้เป็นของ commit ไม่ใช่ของไฟล์)

| พื้นที่ | เปรียบกับ | คืออะไรใน Git | คำสั่งที่ใช้ดู |
|---|---|---|---|
| 1 · Working directory | โต๊ะทำงาน | โฟลเดอร์งานที่เราเห็นและแก้ไขไฟล์ | `git status` |
| 2 · Staging area | กล่องที่บรรจุสำเนาของไว้พร้อมปิด | พื้นที่เตรียมสภาพไฟล์สำหรับ commit ถัดไป (เริ่มต้นเท่ากับ commit ล่าสุด และอัปเดตด้วย `git add`) | `git status`, `git diff --staged` |
| 3 · Local repository | ชั้นเก็บกล่องที่ปิดแล้ว | ประวัติ commit ทั้งหมด อยู่ในโฟลเดอร์ซ่อน `.git` | `git log` |

การบันทึกงานในพื้นที่ทั้ง 3 อาศัยคำสั่งที่เราสั่งเองสองขั้นตอน โดย staging area เริ่มต้นจะมีสภาพเท่ากับ commit ล่าสุด ขั้นแรกคือ `git add <ชื่อไฟล์>` เพื่อนำ**เนื้อหารุ่นใหม่ของไฟล์ที่เลือก ณ ตอนที่สั่ง**เข้าไปแทนใน staging area ขณะที่ไฟล์จริงยังคงอยู่ในโฟลเดอร์งานให้แก้ไขต่อได้ ขั้นที่สองคือ `git commit -m "<ข้อความ>"` เพื่อบันทึกภาพถ่ายของ**สิ่งที่อยู่ใน staging area ณ ตอนสั่ง commit** เป็น commit ใหม่ใน local repository ดังนั้นไฟล์เดิมที่ไม่ได้แก้ไขจะยังอยู่ใน commit ใหม่ด้วยรุ่นเดิม และหากแก้ไขไฟล์เพิ่มเติมหลัง `git add` โดยไม่ `git add` ซ้ำ commit จะได้รุ่นที่ add ไว้ ไม่ใช่รุ่นล่าสุดในโฟลเดอร์งาน

ตารางต่อไปนี้แสดงสถานะทีละขั้นตามลำดับของ LAB 2

| คำสั่ง / ขั้นตอน | Working directory | Staging area | Repository |
|---|---|---|---|
| หลัง `git clone` | `README.md` | ไม่มีอะไรรอ commit | Local มี `af1c8f3` · `origin` มี `af1c8f3` |
| สร้าง `make_data.py`, `train.py` แล้วรัน ได้ `complaints.csv`, `model.pkl`, `result.txt` | `README.md`, `make_data.py`, `train.py`, `complaints.csv`, `model.pkl`, `result.txt` | ไม่มีอะไรรอ commit | Local มี `af1c8f3` · `origin` มี `af1c8f3` |
| `git add train.py make_data.py` | ไฟล์เดิมครบทั้ง 6 ไฟล์ (ไฟล์จริงยังอยู่ในโฟลเดอร์) | `train.py`, `make_data.py` รอ commit | Local มี `af1c8f3` · `origin` มี `af1c8f3` |
| `git commit -m "Add training script with fixed random_state"` | ไฟล์เดิมครบทั้ง 6 ไฟล์ | ไม่มีอะไรรอ commit | Local มี `ed212b4` ต่อจาก `af1c8f3` · `origin` ยังมีเฉพาะ `af1c8f3` |
| `git push` | ไฟล์เดิมครบทั้ง 6 ไฟล์ | ไม่มีอะไรรอ commit | Local และ `origin` มี `ed212b4` ต่อจาก `af1c8f3` ตรงกัน |

จากตารางจะเห็นว่า `complaints.csv`, `model.pkl` และ `result.txt` อยู่ใน working directory ตั้งแต่ถูกสร้างและไม่ได้เข้า staging area ในรอบนี้ จึงไม่อยู่ใน `ed212b4` (`result.txt` จะเข้า commit ถัดไปใน LAB 3 ส่วนอีกสองไฟล์ถูกกันด้วย `.gitignore`)

ใน LAB ของสัปดาห์นี้ให้ระบุชื่อไฟล์เองใน `git add` (ครั้งละหลายไฟล์ได้ เช่น `git add train.py make_data.py`) โดยไม่ใช้ `git add .` เพื่อป้องกันการนำไฟล์ข้อมูลหรือโมเดลเข้า staging area โดยไม่ตั้งใจ ส่วนการกันไฟล์เหล่านี้อย่างถาวรด้วย `.gitignore` อยู่ในหัวข้อ 4.2

เมื่อบันทึก commit ลงใน local repository แล้ว ข้อมูลยังไม่ถูกส่งขึ้น GitHub โดยอัตโนมัติ เราต้องเชื่อมต่อไปยังพื้นที่ที่ 4 คือ **Remote repository** (ใน LAB นี้คือ `origin` บน GitHub) ด้วย `git push` เพื่อส่ง commit ขึ้นไป และใช้ `git pull` เมื่อต้องการรับความเปลี่ยนแปลงจาก GitHub กลับมาในเครื่อง

![การ์ตูน แสดงเส้นทางไฟล์ครบ 4 พื้นที่ ได้แก่ 1. Working Directory ที่มี .gitignore กัน complaints.csv กับ model.pkl, 2. Staging Area, 3. Local Repo (.git) และ 4. Remote (origin) เชื่อมด้วย git add, git commit, git push และ git pull](assets/git-09-workflow-four-areas.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

### 3.5 main กับ remote-tracking branch origin/main

ใน local repository ของเรามีป้ายบอกตำแหน่งสำคัญ 2 ตัว ป้ายแรกคือ `main` ซึ่งบอกว่าเราทำงานถึง commit ใด และจะขยับไปข้างหน้าเมื่อทำ `git commit` ขณะอยู่บน `main` ป้ายที่สองคือ **`origin/main`** ซึ่งเป็น **remote-tracking branch** (รูปแบบ `<remote>/<branch>`) ที่จดจำว่าเครื่องเราเห็น `main` บน GitHub อยู่ที่ตำแหน่งใดล่าสุด

ผู้ใช้ไม่ได้ขยับ `origin/main` ด้วยตนเอง แต่ Git จะอัปเดตให้เมื่อสื่อสารกับ remote (`git clone`, `git push`, `git fetch`, `git pull`) และดูรายชื่อได้ด้วย `git branch -r` ทั้งนี้ `git status` เทียบกับข้อมูลที่มีอยู่ในเครื่องเท่านั้น หากต้องการทราบว่า GitHub เปลี่ยนหรือยังต้องสั่ง `git fetch` มาก่อน

![การ์ตูน แสดงตำแหน่ง HEAD -> main กับ origin/main บนสาย commit ช่องบนหลัง git clone ทั้งสองชี้ที่ af1c8f3 ตรงกับ GitHub ช่องล่างหลัง git commit ในเครื่อง main ขยับไป ed212b4 นำหน้า 1 commit ก่อนสั่ง git push](assets/git-10-remote-tracking-branch.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

ลำดับการขยับของป้ายใน LAB 1 และ LAB 2 เป็นดังนี้: หลัง `git clone` ทั้ง `main` และ `origin/main` ชี้อยู่ที่ `af1c8f3` (`up to date with 'origin/main'`) เมื่อเราสร้าง commit `ed212b4` ในเครื่อง `main` จะขยับนำหน้าไป 1 ขั้น แต่ `origin/main` ยังอยู่ที่ `af1c8f3` (`ahead of 'origin/main' by 1 commit`) จนกระทั่งเราสั่ง `git push` ป้าย `origin/main` จึงขยับตามมาอยู่ที่ `ed212b4`

สัปดาห์นี้ทุก commit จะอยู่บน `main` เท่านั้น ยังไม่สร้าง branch ใหม่ (จะเรียนเรื่อง branch และ merge ใน Week 03) สำหรับงาน ML ใน container `devtools` ที่อาจถูกลบหรือสร้างใหม่ได้ `origin` บน GitHub คือแหล่งความจริงกลางของทีม อย่างไรก็ตาม เราไม่ได้ส่งทุกไฟล์ของงาน ML ขึ้น GitHub เพราะข้อมูลและโมเดลมีลักษณะต่างจากโค้ด ซึ่งจะอธิบายต่อในหัวข้อ 4.1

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

## 4. คุมสิ่งที่เข้า Git และไล่หาความต่าง

หัวข้อนี้ปูพื้นที่ต้องใช้ใน LAB 3: ไฟล์ใดควรอยู่ใน Git วิธีกันไฟล์ที่ไม่ควรขึ้น และคำสั่งที่ใช้หาว่าอะไรเปลี่ยน

### 4.1 อะไรควรอยู่ใน Git

![การ์ตูน กล่อง Git รับ train.py result.txt และ .gitignore ส่วน complaints.csv model.pkl และ token ถูกกันไว้ข้างนอก](assets/story-02.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

| ไฟล์ | อยู่ใน Git | เหตุผล |
|---|---|---|
| โค้ด เช่น `train.py`, `make_data.py` | ควร | ไฟล์ข้อความขนาดเล็ก ดูความต่างรายบรรทัดได้ |
| ผลวัดขนาดเล็ก เช่น `result.txt` | ควร | ทำให้เห็นว่า commit ใดได้ผลเท่าไร |
| ข้อมูล เช่น `complaints.csv` | ไม่ควร | ข้อมูลจริงมีขนาดใหญ่ และ GitHub ปฏิเสธไฟล์เกิน 100 MB |
| โมเดล เช่น `model.pkl` | ไม่ควร | เป็นไฟล์ที่สร้างใหม่ได้จากโค้ดกับข้อมูล และ Git แสดงความต่างของไฟล์ชนิดนี้ไม่ได้ |
| ความลับ เช่น token, ไฟล์ `.env` | ห้าม | ใครเข้าถึง repository ได้ก็เห็น และลบออกจากประวัติยาก |

### 4.2 `.gitignore`: กันไฟล์ไม่ให้เข้า Git

เราใช้ไฟล์ **`.gitignore`** เพื่อระบุชื่อหรือรูปแบบของไฟล์ที่ Git ไม่ต้องติดตาม โดยเขียนหนึ่งกฎต่อหนึ่งบรรทัด ดังตัวอย่าง

```text
complaints.csv
model.pkl
__pycache__/
*.log
```

เครื่องหมาย `/` ท้ายชื่ออย่าง `__pycache__/` หมายถึงโฟลเดอร์ ส่วน `*.log` เป็นตัวอย่างรูปแบบไฟล์ที่ลงท้ายด้วย `.log` (ใน LAB 3 จะสร้าง `.gitignore` ด้วย 3 บรรทัดแรกตามไฟล์จริงของโปรเจกต์) ข้อสำคัญคือ `.gitignore` มีผลเฉพาะกับไฟล์ที่ Git ยังไม่ได้ติดตามเท่านั้น หากไฟล์ใดเคยถูกติดตามอยู่แล้ว `.gitignore` จะไม่มีผลกับไฟล์นั้น

### 4.3 Git ช่วยงาน ML ตรงไหน

| คำถามในงาน ML | Git ตอบด้วย | LAB |
|---|---|---|
| โค้ดเทรนอยู่ที่ไหน นอกจากในเครื่องเรา | private repository บน GitHub และ `git push` | 1, 2 |
| ผลที่รายงานมาจากโค้ดรุ่นใด | commit ที่มีทั้ง `train.py` และ `result.txt` | 2, 3 |
| ผลตกจากเมื่อวาน เราแก้อะไรไป | `git status` และ `git diff` | 3 |
| รุ่นก่อนหน้าได้ผลเท่าไร | `git log` และ `git diff HEAD~1 HEAD` | 3 |
| กันโมเดลกับข้อมูลไม่ให้ขึ้น repository | `.gitignore` | 3 |

สิ่งที่ Git **ไม่ได้** ช่วย: Git ไม่เก็บรุ่นของข้อมูลและโมเดล ถ้า `complaints.csv` เปลี่ยน ประวัติใน Git จะไม่บอกอะไร เรื่องนี้แก้ด้วย DVC หลังจบหัวข้อ Git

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

---

## ภาคผนวก: อ้างอิงคำสั่ง Git ของสัปดาห์นี้

เปิดดูเมื่อพบสถานการณ์จริง ไม่ต้องใช้ใน LAB 1–3 ยกเว้น `git config` ที่ใช้ใน LAB 1 ขั้นที่ 8–9

### ก. git fetch และ git pull

เมื่อมี commit ใหม่บน `origin` (เช่น จากเพื่อนร่วมทีมหรือจากอีกเครื่อง) มี 2 คำสั่งสำหรับรับข้อมูลลงมา

![การ์ตูน เปรียบเทียบ git fetch ที่ดึงข้อมูลจาก Remote (origin) มาอัปเดต remote-tracking branch origin/main ใน Local Repo (.git) โดยไม่แก้ไฟล์ใน Working Directory กับ git pull ที่ดึงข้อมูลแล้วรวมเข้ากับ main และอัปเดตไฟล์ใน Working Directory](assets/git-11-fetch-vs-pull.jpg)

*ภาพประกอบสร้างด้วย AI (cyolo1)*

| คำสั่ง | การทำงาน | ผลต่อ working directory | ข้อควรระวัง |
|---|---|---|---|
| `git fetch` | ดึงประวัติใหม่จาก remote มาเก็บใน `.git` และอัปเดต remote-tracking branch (ในบทนี้มีตัวเดียวคือ `origin/main`) | ไม่แตะไฟล์ใน working directory และไม่เปลี่ยน branch ปัจจุบัน (`main`) | ปลอดภัยในการรันเพื่อตรวจสอบความเปลี่ยนแปลงจาก remote ได้ทุกเมื่อ |
| `git pull` | ทำงานเหมือน `git fetch` แล้วรวมความเปลี่ยนแปลงเข้ากับ branch ปัจจุบัน (ในบทนี้คือ `main`) | อัปเดตไฟล์ใน working directory ให้ตรงกับรุ่นใหม่เมื่อรวมสำเร็จ แต่ถ้ามีงานแก้ไขค้างที่ชนกัน Git จะหยุดและไม่เขียนทับ | ควร commit งานที่แก้ไขค้างอยู่ในเครื่องให้เรียบร้อยก่อนรัน |

ตัวอย่างผลลัพธ์ต่อไปนี้ได้จากการรันจริงกับ repository ทดลอง (รหัส commit จึงไม่ตรงกับของ LAB)

```text
$ git fetch
From /tmp/gitdemo/remote
   89c79c8..5fe5700  main       -> origin/main

$ git status
On branch main
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
  (use "git pull" to update your local branch)

nothing to commit, working tree clean

$ git pull
Updating 89c79c8..5fe5700
Fast-forward
 NOTE.md | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 NOTE.md
```

จากผลทดลองข้างต้นจะเห็นว่า หลังสั่ง `git fetch` เรารู้ว่าเครื่องเราตามหลัง `origin/main` อยู่ 1 commit โดยไฟล์ในโฟลเดอร์ยังไม่เปลี่ยน ส่วนไฟล์ `NOTE.md` จะปรากฏในโฟลเดอร์งานหลังจากสั่ง `git pull` สำเร็จแล้ว

### ข. เริ่มโปรเจกต์จากเครื่องก่อน (git init)

การเริ่มใช้งาน Git กับ GitHub มี 2 เส้นทาง ใน LAB 1 ของสัปดาห์นี้ใช้เส้นทางที่ 1 ส่วนเส้นทางที่ 2 ใช้เมื่อมีโฟลเดอร์โค้ดในเครื่องอยู่แล้วและต้องการนำขึ้น repository ว่างบน GitHub

| หัวข้อเปรียบเทียบ | เส้นทางที่ 1: เริ่มที่ GitHub (ใช้ใน LAB 1) | เส้นทางที่ 2: เริ่มจากเครื่องก่อน (อ้างอิง) |
|---|---|---|
| จุดเริ่มต้น | สร้าง repository พร้อม `README.md` บน GitHub | มีโฟลเดอร์งานอยู่ในเครื่อง เช่น โฟลเดอร์ที่มี `train.py` |
| ลำดับคำสั่ง | `git clone <url>` เพียงคำสั่งเดียว | `git init` → commit แรก → `git remote add origin <url>` → `git branch -M main` (ข้ามได้ถ้าชื่อ `main` อยู่แล้ว) → `git push -u origin main` |
| การตั้ง `origin` และ `main` | Git ผูก `origin` และ `main` ให้อัตโนมัติ | ต้องผูก remote เอง และเปลี่ยนชื่อ branch หากยังไม่ได้ใช้ชื่อ `main` |

| คำสั่ง | หน้าที่ |
|---|---|
| `git init` | สร้าง local repository ใหม่พร้อมโฟลเดอร์ซ่อน `.git` หนึ่งครั้งต่อโปรเจกต์ (ครอบคลุมโฟลเดอร์ย่อยทั้งหมดภายใน) โดยหลังสั่ง `git init` จะยังไม่มี commit ใด ๆ |
| `git branch -M main` | เปลี่ยนชื่อ branch ปัจจุบันเป็น `main` (ตัวเลือก `-M` ใช้เปลี่ยนชื่อ branch ปัจจุบันได้แม้มีชื่อปลายทางอยู่แล้ว) ให้ตรงกับ GitHub ซึ่งตั้งแต่ 1 ตุลาคม 2020 ใช้ `main` เป็นชื่อเริ่มต้นของ repository ที่สร้างใหม่ หากชื่อ `main` อยู่แล้วข้ามคำสั่งนี้ได้ |
| `git remote -v` | แสดงชื่อและ URL ของ remote ที่ตั้งไว้ในเครื่องทั้งฝั่ง fetch และ push (ไม่ได้ทดสอบการเชื่อมต่อ) |
| `git remote add origin <url>` | ผูก local repository เข้ากับ remote repository โดยตั้งชื่ออ้างอิงว่า `origin` |
| `git remote rename <เก่า> <ใหม่>` / `git remote remove <ชื่อ>` | เปลี่ยนชื่อ remote หรือลบการตั้งค่า remote นั้นและ remote-tracking branch ของมันออกจากเครื่อง (ไม่ได้ลบ repository บน GitHub) |
| `git push -u origin main` | ส่ง commit ของ branch `main` ขึ้น `origin` ครั้งแรก โดยตัวเลือก `-u` ทำให้ Git จำว่า `main` ในเครื่องติดตาม `origin/main` เพื่อให้ครั้งถัดไปพิมพ์เพียง `git push` ได้ |

ตัวอย่างผลลัพธ์ต่อไปนี้ได้จากการรันจริงกับ repository ทดลอง (มีขั้นตอน `git add` และ `git commit` แรกคั่นหลัง `git init`) พาธและรหัส commit จึงไม่ตรงกับของ LAB

```text
$ git init
Initialized empty Git repository in /tmp/gitdemo/demo/.git/

$ git remote add origin /tmp/gitdemo/remote.git
$ git remote -v
origin	/tmp/gitdemo/remote.git (fetch)
origin	/tmp/gitdemo/remote.git (push)

$ git branch -M main
$ git push -u origin main
To /tmp/gitdemo/remote.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

### ค. การตั้งค่า Git (git config)

ค่าตั้งของ Git ที่ใช้บ่อยมี 2 ระดับ ได้แก่ ระดับ `--global` (เก็บใน `~/.gitconfig` มีผลกับทุก repository ของผู้ใช้) และระดับ local (เก็บใน `.git/config` มีผลเฉพาะ repository นั้น) โดยค่าเดียวกันที่ตั้งทั้งสองระดับ ระดับ local มีผลสำหรับ repository นั้น ทั้งนี้ `user.name` และ `user.email` คือชื่อและอีเมลที่ Git เขียนลงใน commit เท่านั้น ไม่ใช่บัญชีที่ใช้ยืนยันตัวตนกับ GitHub

| คำสั่ง | หน้าที่ | ใช้ใน |
|---|---|---|
| `git config --global user.name "<ชื่อ>"` | กำหนดชื่อที่ Git เขียนลงใน commit (ไม่ใช่ชื่อบัญชีที่ใช้ยืนยันตัวตนกับ GitHub) | LAB 1 |
| `git config --global user.email "<อีเมล>"` | กำหนดอีเมลที่ Git เขียนลงใน commit (ควรตรงกับบัญชี GitHub เพื่อผูกประวัติให้ถูกต้อง) | LAB 1 |
| `git config --global init.defaultBranch main` | ให้ repository ที่สร้างใหม่ในเครื่องใช้ชื่อ branch หลักว่า `main` | LAB 1 |
| `git config --global credential.helper "cache --timeout=14400"` | จำ token ไว้ในหน่วยความจำ 4 ชั่วโมงโดยไม่เขียนลงไฟล์ | LAB 1 |
| `git config --global --list` | แสดงรายการค่าตั้งของ Git ในระดับ `--global` | LAB 1 |
| `git config -l` | แสดงรายการค่าตั้งของ Git ทุกระดับรวมกัน | อ้างอิง |
| `git config --list --show-origin` | แสดงค่าตั้งพร้อมพาธของไฟล์ที่เก็บค่านั้น | อ้างอิง |
| `git config --global --unset <key>` | ลบค่าตั้งเดิมในระดับ `--global` เช่น `user.name`, `user.email` (ไม่เปลี่ยนบัญชีที่ใช้ยืนยันตัวตนกับ GitHub) | อ้างอิง |
| `git credential-cache exit` | ล้าง token ที่จำไว้ในหน่วยความจำทันที | LAB 1, 2 (แก้ปัญหา) |

### ง. สรุปคำสั่ง Git ของสัปดาห์นี้

| กลุ่ม | คำสั่ง / ไฟล์ | หน้าที่ | ใช้ใน |
|---|---|---|---|
| ตั้งค่า | `git config` | ตั้งค่า ตรวจดู หรือลบค่าตั้งของ Git เช่น ชื่อและอีเมลที่ Git เขียนลงใน commit และตัวจำ token | LAB 1 / อ้างอิง |
| ตั้งค่า | `git credential-cache exit` | ล้าง token ที่เก็บไว้ในหน่วยความจำ | LAB 1, 2 (แก้ปัญหา) |
| เริ่ม repo | `git clone <url>` | คัดลอก repository จาก GitHub ลงเครื่องพร้อมผูก `origin` | LAB 1 |
| เริ่ม repo | `git init`, `git branch -M main` | สร้าง local repository ใหม่ในเครื่อง (ยังไม่มี commit) และเปลี่ยนชื่อ branch ปัจจุบันเป็น `main` | อ้างอิง |
| บันทึกงาน | `git status` | ดูสถานะไฟล์ใน working directory, staging area และเทียบกับข้อมูล `origin/main` ที่มีในเครื่อง | LAB 1, 2, 3 |
| บันทึกงาน | `git add <ชื่อไฟล์>` | เตรียมเนื้อหาของไฟล์ ณ ตอนที่สั่งเข้า staging area (ใน LAB ระบุชื่อไฟล์เอง ครั้งละหลายไฟล์ได้ เช่น `git add train.py make_data.py` ไม่ใช้ `git add .`) | LAB 2, 3 |
| บันทึกงาน | `git commit -m "<ข้อความ>"` | บันทึกภาพถ่ายของสิ่งที่อยู่ใน staging area ณ ตอนสั่ง commit เป็น commit ใหม่ใน local repository | LAB 2, 3 |
| บันทึกงาน | ไฟล์ `.gitignore` | กำหนดรายชื่อหรือรูปแบบไฟล์ที่ยังไม่ได้ติดตามเพื่อไม่ให้ Git ติดตาม (ไม่มีผลกับไฟล์ที่ติดตามอยู่แล้ว) | LAB 3 |
| ดูประวัติ | `git log --oneline` | ดูประวัติ commit แบบย่อหนึ่งบรรทัดต่อหนึ่ง commit | LAB 1–3 |
| ดูประวัติ | `git log -1` | ดูรายละเอียดเต็มของ commit ล่าสุด 1 รายการ | LAB 3 |
| ดูประวัติ | `git log` | แสดงประวัติ commit แบบเต็มที่ตามได้จาก commit ปัจจุบัน | อ้างอิง |
| ดูประวัติ | `git diff` | ดูความต่างรายบรรทัดระหว่าง working directory กับ staging area (เมื่อไม่ใส่ตัวเลือก) | LAB 3 |
| ดูประวัติ | `git diff HEAD~1 HEAD -- result.txt` | ดูความต่างรายบรรทัดของไฟล์ `result.txt` ระหว่าง commit ก่อนหน้ากับ commit ล่าสุด | LAB 3 |
| ดูประวัติ | `git diff --staged` | ดูความต่างรายบรรทัดของเนื้อหาที่เตรียมไว้ใน staging area เทียบกับ commit ล่าสุด | LAB 3 (ส่วนแก้ปัญหา) |
| เชื่อม remote | `git remote -v`, `git remote add`, `git remote rename`, `git remote remove` | แสดง URL ของ remote ที่ตั้งไว้ (ไม่ได้ทดสอบการเชื่อมต่อ) เพิ่ม เปลี่ยนชื่อ หรือลบการตั้งค่า remote และ remote-tracking branch ของมันออกจากเครื่อง (ไม่ได้ลบ repository บน GitHub) | อ้างอิง |
| เชื่อม remote | `git branch -r` | แสดงรายชื่อ remote-tracking branch เช่น `origin/main` | อ้างอิง |
| ส่งและรับ | `git push`, `git push -u origin main` | ส่ง commit จากเครื่องขึ้น `origin` (`-u` ใช้ครั้งแรกเพื่อให้ Git จำว่า `main` ติดตาม `origin/main` แล้วครั้งถัดไปพิมพ์เพียง `git push`) | LAB 2, 3 / อ้างอิง |
| ส่งและรับ | `git fetch`, `git pull` | `fetch` ดึงประวัติมาอัปเดต remote-tracking branch (`origin/main`) ส่วน `pull` คือ `fetch` แล้วรวมเข้ากับ branch ปัจจุบัน (หากมีงานแก้ค้างที่ชนกัน Git จะหยุดและไม่เขียนทับ) | อ้างอิง |

สัปดาห์นี้เน้นคำสั่งหลักที่ใช้ใน LAB 1–3 ทั้งหมดบน branch `main` ส่วนคำสั่งที่ระบุว่าอ้างอิงใช้เปิดตรวจสอบเมื่อพบสถานการณ์จริง และยังไม่ใช้การแตก branch, `merge`, `restore`, `reset` หรือ `revert`

---

## อ้างอิง

- GitHub Docs, [Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
- GitHub Docs, [About large files on GitHub](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)
- Git, [git-credential-cache](https://git-scm.com/docs/git-credential-cache) และ [gitignore](https://git-scm.com/docs/gitignore)
- scikit-learn, [train_test_split](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html)


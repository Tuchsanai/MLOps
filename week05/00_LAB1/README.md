# LAB 1 · เก็บรายงานวันศุกร์ด้วย DVC

[LAB 2 →](../01_LAB2/README.md)

## วัตถุประสงค์

วันศุกร์มินทดสอบโมเดลอ่านรหัสไปรษณีย์สองตัวกับจดหมาย 20 ซอง แล้วรายงานหัวหน้าว่า**โมเดล A ได้คะแนนสูงกว่า B** แล็บนี้มินเก็บรายงานฉบับนี้ไว้ให้ครบ ทั้งโค้ดและข้อมูล เพื่อให้กลับมาทำซ้ำได้ในวันหลัง โดยให้ Git เก็บโค้ดกับคำทำนายที่ใช้ตลอดบท ส่วนเครื่องมือใหม่ชื่อ **DVC** (Data Version Control) ดูแลรุ่นของไฟล์เฉลย

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. ให้ DVC ดูแลไฟล์ข้อมูลด้วย `dvc init` และ `dvc add`
2. บอกได้ว่าไฟล์ `.dvc` คืออะไร และทำไม Git เก็บไฟล์นี้แทนตัวข้อมูล
3. ตรวจได้ว่า Git เก็บอะไร และ DVC เก็บอะไร

## ทฤษฎีที่ใช้ในแล็บนี้

นึกถึงการฝากกระเป๋า เราได้**บัตรรับฝาก**ใบเล็กที่มีหมายเลข ส่วนกระเป๋าใบจริงอยู่ในห้องเก็บของ

| ในเรื่องกระเป๋า | ในแล็บนี้ | ใครเก็บ |
|---|---|---|
| กระเป๋า | `answers.csv` ตัวข้อมูลจริง | DVC |
| บัตรรับฝาก | `answers.csv.dvc` ไฟล์เล็กที่จดรหัสของข้อมูล | Git |
| หมายเลขบนบัตร | `md5` รหัสที่คำนวณจากเนื้อหาในไฟล์ | อยู่ในบัตร |
| ห้องเก็บของ | `.dvc/cache` โฟลเดอร์ซ่อนในโปรเจกต์ | DVC |

รหัส `md5` มาจากเนื้อหาทั้งไฟล์ ถ้าแก้ข้อมูลแม้ตัวอักษรเดียว รหัสจะเปลี่ยนทั้งชุด

## ภาพรวมของแล็บ

| ส่วน | ทำอะไร | ทำในขั้น |
|---|---|---|
| เตรียมเครื่อง | ติดตั้ง DVC และรับไฟล์ของมิน | 1 |
| ดูรายงาน | รันโปรแกรมตรวจคะแนนของวันศุกร์ | 2 |
| ฝากข้อมูล | ให้ DVC ดูแล `answers.csv` แล้วอ่านบัตรรับฝาก | 3–4 |
| บันทึก | commit แล้วติดป้าย `report-1` | 5 |
| ตรวจผล | ดูว่าของแต่ละอย่างอยู่ที่ไหน | 6 |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์คำสั่งนี้

```powershell
ssh -p 2222 root@localhost
```

![หน้าต่าง PowerShell จริง พิมพ์ ssh -p 2222 root@localhost ใส่รหัสผ่าน แล้วเข้าโฟลเดอร์ /workspace](../../week04/assets/login.gif)

ใส่รหัสผ่าน `passwd` (พิมพ์แล้วไม่ขึ้นบนจอ) เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว ถ้าขึ้น `Connection refused` ให้พิมพ์ `docker start devtools` ใน PowerShell ก่อน คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด

ในบทนี้**คุณคือมิน**

## 1. เตรียมเครื่อง

**ก. ติดตั้ง DVC**

ทำครั้งเดียว ใช้เวลาราว 15 วินาที ระหว่างนั้นหน้าจอจะนิ่ง

```bash
pip install -q --break-system-packages "dvc[ssh]"
dvc --version
```

![LAB 1 ขั้น 1ก ติดตั้ง DVC](images/lab1-01a.gif)

```text
$ pip install -q --break-system-packages "dvc[ssh]"
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv
$ dvc --version
3.68.0
```

เห็นเลขรุ่นแปลว่าพร้อมใช้ เลขของคุณอาจใหม่กว่านี้ ข้อความ `WARNING` สีเหลืองเป็นคำแนะนำ ไม่ใช่ error

| ส่วนของคำสั่ง | ความหมาย |
|---|---|
| `-q` | ไม่ต้องแสดงรายการยาว ๆ ระหว่างติดตั้ง |
| `--break-system-packages` | อนุญาตให้ลงใน Python ของเครื่องนี้โดยตรง ถ้าไม่ใส่จะขึ้น `externally-managed-environment` ใช้ได้เพราะ `devtools` เป็นเครื่องสำหรับเรียน |
| `dvc[ssh]` | DVC พร้อมส่วนเสริมที่จะใช้ส่งข้อมูลไปอีกเครื่องใน Week 06 |

**ข. รับไฟล์ของมิน**

ไฟล์ของทั้งสองสัปดาห์อยู่ใน `mail-lab` โดยแต่ละคนมีโฟลเดอร์ของตัวเอง ตอนนี้มีแค่ของมิน

> ⚠️ ถ้าเคยทำแล็บนี้แล้วและมี `mail-lab` อยู่ ให้เปลี่ยนชื่อเก็บไว้ก่อนด้วย `mv /workspace/mail-lab /workspace/mail-lab-old`

```bash
cd /workspace
curl -sL https://github.com/Tuchsanai/MLOps/raw/main/week05/starter/mail-lab.tar.gz | tar xz
cd mail-lab/min
ls
```

![LAB 1 ขั้น 1ข รับไฟล์ของมิน](images/lab1-01b.gif)

```text
$ curl -sL https://github.com/Tuchsanai/MLOps/raw/main/week05/starter/mail-lab.tar.gz | tar xz
$ ls
answers.csv  predictions.csv  score.py
```

| ไฟล์ | หน้าที่ |
|---|---|
| `answers.csv` | เฉลย รหัสไปรษณีย์ที่ถูกต้องของแต่ละซอง |
| `predictions.csv` | รหัสที่โมเดล A และ B อ่านได้จากลายมือบนซอง |
| `score.py` | เทียบสองไฟล์นี้ แล้วนับคะแนน |

## 2. ดูรายงานวันศุกร์

**ก. นับคะแนน**

```bash
python score.py
```

![LAB 1 ขั้น 2ก นับคะแนน](images/lab1-02a.gif)

```text
$ python score.py
A  19/20  wrong: M17
B  18/20  wrong: M07, M17
```

โมเดล A อ่านถูก 19 จาก 20 ซอง ส่วน B ถูก 18 ซอง ท้ายบรรทัดคือรหัสซองที่อ่านผิด **จดคะแนนนี้ไว้** เพราะจะใช้ตรวจตลอดทั้งบท

**ข. ดูว่าข้อมูลหน้าตาเป็นอย่างไร**

```bash
head -4 answers.csv
head -4 predictions.csv
```

![LAB 1 ขั้น 2ข ดูว่าข้อมูลหน้าตาเป็นอย่างไร](images/lab1-02b.gif)

```text
$ head -4 answers.csv
id,postcode
M01,10110
M02,10330
M03,10400
$ head -4 predictions.csv
id,A,B
M01,10110,10110
M02,10330,10330
M03,10400,10400
```

หนึ่งบรรทัดคือหนึ่งซอง `score.py` ดูว่ารหัสที่โมเดลอ่านได้ตรงกับเฉลยไหม นี่คือลายมือจริงบนสามซองแรก

![ลายมือบนซอง M01 อ่านได้ 10110, M02 อ่านได้ 10330 และ M03 อ่านได้ 10400](../assets/letters-first3.png)

## 3. เริ่มใช้ Git และ DVC

**ก. เริ่ม Git**

```bash
git init -b main
```

![LAB 1 ขั้น 3ก เริ่ม Git](images/lab1-03a.gif)

```text
$ git init -b main
Initialized empty Git repository in /workspace/mail-lab/min/.git/
```

**ข. เริ่ม DVC**

แล็บนี้ใช้ DVC คู่กับ Git จึงเริ่ม Git ก่อน

```bash
dvc init
```

![LAB 1 ขั้น 3ข เริ่ม DVC](images/lab1-03b.gif)

```text
$ dvc init
Initialized DVC repository.

You can now commit the changes to git.

+---------------------------------------------------------------------+
|                                                                     |
|        DVC has enabled anonymous aggregate usage analytics.         |
|     Read the analytics documentation (and how to opt-out) here:     |
|             <https://dvc.org/doc/user-guide/analytics>              |
|                                                                     |
+---------------------------------------------------------------------+

What's next?
------------
- Check out the documentation: <https://dvc.org/doc>
- Get help and share ideas: <https://dvc.org/chat>
- Star us on GitHub: <https://github.com/treeverse/dvc>
```

บรรทัดที่ต้องเห็นคือ `Initialized DVC repository.` ส่วนกรอบสี่เหลี่ยมแจ้งว่า DVC ส่งสถิติการใช้งานแบบไม่ระบุตัวตนกลับไปให้ผู้พัฒนา ถ้าไม่ต้องการ ปิดได้ด้วย `dvc config core.analytics false`

## 4. ให้ DVC ดูแล answers.csv

**ก. ฝากข้อมูลไว้กับ DVC**

```bash
dvc add answers.csv
ls
```

![LAB 1 ขั้น 4ก ฝากข้อมูลไว้กับ DVC](images/lab1-04a.gif)

```text
$ dvc add answers.csv

To track the changes with git, run:

        git add .gitignore answers.csv.dvc

To enable auto staging, run:

        dvc config core.autostage true
$ ls
answers.csv  answers.csv.dvc  predictions.csv  score.py
```

มีไฟล์ใหม่ชื่อ `answers.csv.dvc` นี่คือบัตรรับฝาก ส่วน `answers.csv` ยังอยู่ให้โปรแกรมอ่านตามปกติ

> ระหว่างทำงาน DVC แสดงแถบความคืบหน้าบนจอ เช่น `100% Adding...` ไม่ต้องสนใจ กล่องผลรันในคู่มือนี้ตัดบรรทัดเหล่านั้นออกให้อ่านง่าย ส่วนในภาพเคลื่อนไหวเห็นครบ

**ข. อ่านบัตรรับฝาก**

`md5sum` คำนวณรหัสจากเนื้อหาของไฟล์จริง ให้เทียบกับรหัสที่จดไว้ในบัตร

```bash
cat answers.csv.dvc
md5sum answers.csv
```

![LAB 1 ขั้น 4ข อ่านบัตรรับฝาก](images/lab1-04b.gif)

```text
$ cat answers.csv.dvc
outs:
- md5: b9c17ec8b9a68fa529a4a832abf6d794
  size: 212
  hash: md5
  path: answers.csv
$ md5sum answers.csv
b9c17ec8b9a68fa529a4a832abf6d794  answers.csv
```

รหัสตรงกันทุกตัวอักษร บัตรใบนี้จึงบอกได้ว่าข้อมูลที่ใช้คือชุดไหน โดยไม่ต้องเก็บตัวข้อมูลไว้ในบัตร

**ค. ดูว่า DVC บอกอะไรกับ Git**

```bash
cat .gitignore
```

![LAB 1 ขั้น 4ค ดูว่า DVC บอกอะไรกับ Git](images/lab1-04c.gif)

```text
$ cat .gitignore
/answers.csv
```

DVC สร้าง `.gitignore` ที่มี `/answers.csv` ให้เอง Git จึงไม่เก็บตัวข้อมูล เหลือเก็บแค่บัตร

## 5. บันทึกรายงานวันศุกร์

**ก. commit แล้วติดป้าย**

```bash
git add score.py predictions.csv answers.csv.dvc .gitignore
git commit -m "Friday report"
git tag report-1
git log --oneline
```

![LAB 1 ขั้น 5ก commit แล้วติดป้าย](images/lab1-05a.gif)

```text
$ git add score.py predictions.csv answers.csv.dvc .gitignore
$ git commit -m "Friday report"
[main (root-commit) da733f9] Friday report
 7 files changed, 49 insertions(+)
 create mode 100644 .dvc/.gitignore
 create mode 100644 .dvc/config
 create mode 100644 .dvcignore
 create mode 100644 .gitignore
 create mode 100644 answers.csv.dvc
 create mode 100644 predictions.csv
 create mode 100644 score.py
$ git tag report-1
$ git log --oneline
da733f9 (HEAD -> main, tag: report-1) Friday report
```

`tag: report-1` คือชื่อของรายงานวันศุกร์ แบบเดียวกับที่ใช้ตั้งชื่อรุ่นใน Week 04 ส่วนไฟล์ที่ขึ้นต้นด้วย `.dvc` ในรายการ `dvc init` เลือกไว้ให้แล้ว รหัส commit ของคุณจะต่างจากในคู่มือ

## 6. ของแต่ละอย่างอยู่ที่ไหน

**ก. Git เก็บไฟล์อะไรไว้บ้าง**

```bash
git ls-files
```

![LAB 1 ขั้น 6ก Git เก็บไฟล์อะไรไว้บ้าง](images/lab1-06a.gif)

```text
$ git ls-files
.dvc/.gitignore
.dvc/config
.dvcignore
.gitignore
answers.csv.dvc
predictions.csv
score.py
```

ไม่มี `answers.csv` มีแต่ `answers.csv.dvc`

**ข. แล้วตัวข้อมูลอยู่ที่ไหน**

ลองทายก่อนกด Enter ว่าในห้องเก็บของ DVC จะตั้งชื่อไฟล์ว่า `answers.csv` หรือใช้หมายเลขบนบัตร

```bash
find .dvc/cache -type f
```

![LAB 1 ขั้น 6ข แล้วตัวข้อมูลอยู่ที่ไหน](images/lab1-06b.gif)

```text
$ find .dvc/cache -type f
.dvc/cache/files/md5/b9/c17ec8b9a68fa529a4a832abf6d794
```

ใช้หมายเลขบนบัตร ชื่อไฟล์ในห้องเก็บของคือรหัส `md5` นั่นเอง สองตัวแรกเป็นชื่อโฟลเดอร์ ที่เหลือเป็นชื่อไฟล์

| อยู่ที่ไหน | มีอะไร |
|---|---|
| โฟลเดอร์ `mail-lab/min` | `answers.csv` ที่โปรแกรมกำลังอ่าน |
| Git | โค้ด คำทำนาย และบัตร `answers.csv.dvc` |
| `.dvc/cache` | ตัวข้อมูลที่ DVC เก็บไว้ในเครื่องนี้ |

**ค. ตรวจว่าทุกอย่างยังทำงาน**

```bash
git status
python score.py
```

![LAB 1 ขั้น 6ค ตรวจว่าทุกอย่างยังทำงาน](images/lab1-06c.gif)

```text
$ git status
On branch main
nothing to commit, working tree clean
$ python score.py
A  19/20  wrong: M17
B  18/20  wrong: M07, M17
```

**ตรวจผล** `working tree clean` แปลว่า Git ไม่มีการเปลี่ยนแปลงค้างอยู่ และโปรแกรมยังให้คะแนนเดิม คือ A 19/20, B 18/20 ส่วนสิ่งที่ยืนยันว่าเฉลยตรงกับบัตรคือการเทียบรหัสในขั้น 4ข

> ต่างกันเพียงซองเดียวจาก 20 ซอง บอกได้แค่ว่า A ได้คะแนนสูงกว่า**ในจดหมายชุดนี้** ยังสรุปไม่ได้ว่า A ดีกว่าเมื่อใช้งานจริง

## ไฟล์เล็กแค่นี้ ทำไมไม่ใช้ Git

ถ้างานจริงมีแค่ไฟล์ 212 bytes **ใช้ Git ก็พอ** แล็บนี้ใช้ไฟล์เล็กเพื่อให้ตรวจทุกอย่างได้ด้วยตา DVC เริ่มคุ้มเมื่อข้อมูลใหญ่และเปลี่ยนหลายรุ่น ผลทดลองกับไฟล์ 20 MB ที่เปลี่ยน 3 รุ่น

| ต้องโหลดเท่าไร | Git อย่างเดียว | Git + DVC |
|---|---|---|
| หลัง clone | 57 MB | เกือบ 0 (ยังไม่มีข้อมูล) |
| พร้อมรันรุ่นล่าสุด | 57 MB | 19 MB |
| พร้อมรันครบ 3 รุ่น | 57 MB | 57 MB |

DVC ไม่ได้ทำให้ข้อมูลเล็กลง แต่ให้เลือกโหลดเฉพาะรุ่นที่ใช้

## สรุป

- `dvc init` เริ่มใช้ DVC ในโปรเจกต์ที่มี Git แล้ว
- `dvc add ไฟล์` ฝากข้อมูลไว้กับ DVC และได้บัตร `ไฟล์.dvc` มาให้ Git เก็บ
- Git จำว่าต้องใช้ข้อมูลชุดไหน ส่วน DVC เก็บตัวข้อมูลของชุดนั้น
- อย่าลบโฟลเดอร์ `mail-lab` LAB 2 จะทำต่อ

เช้าวันจันทร์ ก้องรันโปรแกรมเดิมกับจดหมาย 20 ซองเดิม แต่คราวนี้ B ได้คะแนนสูงกว่า เกิดอะไรขึ้น?

[LAB 2 · ใบแก้ไขมาถึง →](../01_LAB2/README.md)

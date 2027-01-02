# LAB 1 · ฝากข้อมูลไว้กับ DVC แล้วกู้คืน

[Week 05](../README.md) · [LAB 2 →](../01_LAB2/README.md)

## วัตถุประสงค์

ไปรษณีย์ใช้โมเดลอ่านตัวเลขลายมือบนซองจดหมาย ข้อมูลฝึกทยอยมาถึง**ทีละรอบ** มินจึงต้องเก็บให้ครบทุกรุ่นและกู้คืนได้เมื่อไฟล์เสีย แล็บนี้ใช้ **DVC** (Data Version Control) ดูแลไฟล์ข้อมูล ส่วน Git ดูแลโค้ดเหมือนเดิม

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. ให้ DVC ดูแลไฟล์ข้อมูลด้วย `dvc init` และ `dvc add`
2. บอกได้ว่า Git เก็บอะไร DVC เก็บอะไร และสองอย่างนี้ผูกกันด้วยอะไร
3. ตรวจและกู้ไฟล์ข้อมูลด้วย `dvc status` และ `dvc checkout`

![มินถือบัตรรับฝากใบเล็ก ส่วนกระเป๋าใบใหญ่อยู่ในห้องเก็บของ หมายเลขบนบัตรกับบนกระเป๋าตรงกัน](../assets/ticket.jpg)

| ในเรื่องฝากกระเป๋า | ในแล็บนี้ | ใครเก็บ |
|---|---|---|
| กระเป๋า | `raw.csv` ตัวข้อมูลจริง | DVC |
| บัตรรับฝาก | `raw.csv.dvc` ไฟล์เล็กที่จดรหัสของข้อมูล | Git |
| หมายเลขบนบัตร | `md5` รหัสที่คำนวณจากเนื้อหาในไฟล์ | อยู่ในบัตร |
| ห้องเก็บของ | `.dvc/cache` โฟลเดอร์ซ่อนในโปรเจกต์ | DVC |

## เริ่มแล็บ · ล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` (พิมพ์แล้วไม่ขึ้นบนจอ) เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว ถ้าขึ้น `Connection refused` ให้พิมพ์ `docker start devtools` ใน PowerShell ก่อน คำสั่งต่อจากนี้พิมพ์ใน `devtools` ทั้งหมด

ในแล็บนี้**คุณคือมิน**

## 1. เตรียมเครื่อง

**ก. ติดตั้ง DVC**

ทำครั้งเดียว ระหว่างติดตั้งหน้าจอจะนิ่งสักครู่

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

เห็นเลขรุ่นแปลว่าพร้อมใช้ ข้อความ `WARNING` เป็นคำแนะนำ ไม่ใช่ error ส่วน `[ssh]` คือส่วนเสริมที่ใช้ส่งข้อมูลไปอีกเครื่องใน LAB 2

**ข. รับไฟล์ตั้งต้น**

> ⚠️ ถ้าเคยทำบทนี้แล้วและมี `digit8-lab` อยู่ ให้เปลี่ยนชื่อเก็บไว้ก่อนด้วย `mv /workspace/digit8-lab /workspace/digit8-lab-old`

```bash
cd /workspace
curl -sL https://github.com/Tuchsanai/MLOps/raw/main/week05/starter/digit8-lab.tar.gz | tar xz
cd digit8-lab
ls
```

![LAB 1 ขั้น 1ข รับไฟล์ตั้งต้น](images/lab1-01b.gif)

```text
$ curl -sL https://github.com/Tuchsanai/MLOps/raw/main/week05/starter/digit8-lab.tar.gz | tar xz
$ ls
files  inbox.py  min
```

| ชื่อ | หน้าที่ |
|---|---|
| `inbox.py` | จำลองไปรษณีย์ที่ส่งข้อมูลมาทีละรอบ |
| `files` | โค้ดที่จะหยิบมาใช้ทีละ LAB |
| `min` | โฟลเดอร์งานของมิน ตอนนี้ยังว่าง |

## 2. รับข้อมูลรอบที่ 1

**ก. เริ่ม Git และ DVC**

```bash
cd min
git init -b main
dvc init -q
```

![LAB 1 ขั้น 2ก เริ่ม Git และ DVC](images/lab1-02a.gif)

```text
$ git init -b main
Initialized empty Git repository in /workspace/digit8-lab/min/.git/
$ dvc init -q
```

`dvc init` ต้องทำในโฟลเดอร์ที่มี Git อยู่แล้ว ใส่ `-q` เพราะข้อความต้อนรับยาวมาก **ใช้ `-q` กับคำสั่งนี้คำสั่งเดียว** เพราะ `-q` ของ DVC ซ่อนข้อความ error ด้วย

**ข. ไปรษณีย์ส่งข้อมูลมา**

```bash
python ../inbox.py 1
wc -l raw.csv
head -3 raw.csv | cut -c1-60
```

![LAB 1 ขั้น 2ข ไปรษณีย์ส่งข้อมูลมา](images/lab1-02b.gif)

```text
$ python ../inbox.py 1
round 1: 500 train images (8 of digit 8), 360 test images
$ wc -l raw.csv
861 raw.csv
$ head -3 raw.csv | cut -c1-60
split,id,label,p0,p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,p11,p12,p13
train,0,0,0,0,5,13,9,1,0,0,0,0,13,15,10,15,5,0,0,3,15,2,0,11
train,1,1,0,0,0,12,13,5,0,0,0,0,0,11,16,9,0,0,0,0,3,15,16,6,
```

ได้ภาพฝึก 500 ภาพกับภาพทดสอบ 360 ภาพ หนึ่งบรรทัดคือหนึ่งภาพ รวมหัวตารางเป็น 861 บรรทัด `label` คือเลขที่ถูกต้อง ส่วน `p0` ถึง `p63` คือความเข้มของจุดในภาพขนาด 8×8

![ตัวอย่างภาพตัวเลขลายมือจริงจากข้อมูลชุดนี้](../assets/real-digits.png)

## 3. ฝากข้อมูลไว้กับ DVC

**ก. ฝาก แล้วอ่านบัตร**

```bash
dvc add raw.csv
cat raw.csv.dvc
cat .gitignore
```

![LAB 1 ขั้น 3ก ฝาก แล้วอ่านบัตร](images/lab1-03a.gif)

```text
$ dvc add raw.csv

To track the changes with git, run:

        git add raw.csv.dvc .gitignore

To enable auto staging, run:

        dvc config core.autostage true
$ cat raw.csv.dvc
outs:
- md5: f720b6420816a3e284e2e3bd48a71464
  size: 135212
  hash: md5
  path: raw.csv
$ cat .gitignore
/raw.csv
```

ข้อความที่ขึ้นมาบอกว่าให้ส่งไฟล์ไหนเข้า Git ต่อ เราจะทำในขั้น ค

`dvc add` ทำสามอย่าง คือเก็บข้อมูลเข้าห้องเก็บของ ออกบัตร `raw.csv.dvc` และเขียน `.gitignore` ไม่ให้ Git เก็บตัวข้อมูล ส่วน `raw.csv` ยังอยู่ให้โปรแกรมอ่านตามปกติ

**ข. หมายเลขบนบัตรมาจากไหน**

ลองคำนวณรหัสของ `raw.csv` เองด้วย `md5sum` แล้วดูว่าในห้องเก็บของ DVC ตั้งชื่อไฟล์ว่าอะไร ทายก่อนว่าจะเป็น `raw.csv` หรือชื่ออื่น

```bash
md5sum raw.csv
find .dvc/cache -type f
```

![LAB 1 ขั้น 3ข หมายเลขบนบัตรมาจากไหน](images/lab1-03b.gif)

```text
$ md5sum raw.csv
f720b6420816a3e284e2e3bd48a71464  raw.csv
$ find .dvc/cache -type f
.dvc/cache/files/md5/f7/20b6420816a3e284e2e3bd48a71464
```

รหัสเดียวกันอยู่ครบสามที่ คือที่คำนวณเอง บนบัตร และเป็นชื่อไฟล์ในห้องเก็บของ (สองตัวแรกเป็นชื่อโฟลเดอร์) **ที่อยู่ของข้อมูลคือเนื้อหาของข้อมูล** รหัสนี้ของทุกคนในห้องจึงต้องตรงกัน

**ค. ให้ Git เก็บบัตร**

```bash
git add .
git status --short
git commit -q -m "Data round 1"
```

![LAB 1 ขั้น 3ค ให้ Git เก็บบัตร](images/lab1-03c.gif)

```text
$ git add .
$ git status --short
A  .dvc/.gitignore
A  .dvc/config
A  .dvcignore
A  .gitignore
A  raw.csv.dvc
$ git commit -q -m "Data round 1"
```

ในรายการมี `raw.csv.dvc` แต่ไม่มี `raw.csv`

## 4. ข้อมูลหายไปหนึ่งแถว

**ก. เกิดอุบัติเหตุ**

คำสั่งนี้ลบบรรทัดสุดท้ายของไฟล์ เหมือนเผลอกดลบแล้วบันทึก

```bash
sed -i '$ d' raw.csv
wc -l raw.csv
```

![LAB 1 ขั้น 4ก เกิดอุบัติเหตุ](images/lab1-04a.gif)

```text
$ sed -i '$ d' raw.csv
$ wc -l raw.csv
860 raw.csv
```

**ข. ใครเห็นว่าข้อมูลหาย**

ลองทายก่อนกด Enter ว่า Git กับ DVC ใครจะบอกว่าไฟล์เปลี่ยน

```bash
git status
dvc status
```

![LAB 1 ขั้น 4ข ใครเห็นว่าข้อมูลหาย](images/lab1-04b.gif)

```text
$ git status
On branch main
nothing to commit, working tree clean
$ dvc status
raw.csv.dvc:
	changed outs:
		modified:           raw.csv
```

Git ตอบว่า `working tree clean` เพราะเก็บแค่บัตร และบัตรไม่เปลี่ยน ส่วน DVC เทียบตัวข้อมูลกับบัตร จึงตอบว่า `modified: raw.csv`

![ซองหนึ่งใบหลุดจากกอง หุ่นยนต์ Git ดูแต่บัตรในมือ ส่วนหุ่นยนต์ DVC ชี้ไปที่ซองที่หาย](../assets/lost-row.jpg)

## 5. กู้ข้อมูลคืน

**ก. ลองกู้ทันที**

```bash
dvc checkout
```

![LAB 1 ขั้น 5ก ลองกู้ทันที](images/lab1-05a.gif)

```text
$ dvc checkout
ERROR: Can't remove the following unsaved files without confirmation. Use `--force` to force.
/workspace/digit8-lab/min/raw.csv
```

DVC ไม่ยอมทับ เพราะไฟล์ที่เสียยังไม่เคยฝากไว้ ถ้าทับแล้วจะหายถาวร ข้อความแนะนำ `--force` ซึ่งแปลว่า “ทับเลย ไม่ต้องเก็บ” ใช้เมื่อแน่ใจแล้วเท่านั้น

**ข. ย้ายไฟล์เสียออกก่อน แล้วกู้**

```bash
mv raw.csv ../broken.csv
dvc checkout
wc -l raw.csv
dvc status
```

![LAB 1 ขั้น 5ข ย้ายไฟล์เสียออกก่อน แล้วกู้](images/lab1-05b.gif)

```text
$ mv raw.csv ../broken.csv
$ dvc checkout
A       raw.csv
$ wc -l raw.csv
861 raw.csv
$ dvc status
Data and pipelines are up to date.
```

**ตรวจผล** กลับมาครบ 861 บรรทัด และ DVC ตอบว่า `Data and pipelines are up to date.` ไฟล์ที่เสียยังเก็บไว้ที่ `../broken.csv` เผื่อต้องตรวจสอบ

## โจทย์ฝึก

**ข้อ 1** เผลอลบ `raw.csv` ทั้งไฟล์ จะเอากลับมาอย่างไร

<details><summary>ดูเฉลย</summary>

```bash
rm raw.csv
dvc status
dvc checkout
```

```text
$ rm raw.csv
$ dvc status
raw.csv.dvc:
	changed outs:
		deleted:            raw.csv
$ dvc checkout
A       raw.csv
```

ไฟล์ที่หายไปเลยไม่มีอะไรให้ทับ DVC จึงกู้ให้ทันที

</details>

## สรุป

- `dvc add` เก็บข้อมูลเข้าห้องเก็บของแล้วออกบัตร · Git เก็บบัตร
- `git status` ตอบเรื่องโค้ดกับบัตร · `dvc status` ตอบเรื่องตัวข้อมูล
- `dvc checkout` หยิบข้อมูลที่ตรงกับบัตรมาวาง แต่ไม่ทับงานที่ยังไม่ได้ฝาก

ตอนนี้ข้อมูลอยู่ในเครื่องของมินเครื่องเดียว ถ้าเครื่องเสียจะเป็นอย่างไร

[LAB 2 · ส่งข้อมูลขึ้น dev2 →](../01_LAB2/README.md)

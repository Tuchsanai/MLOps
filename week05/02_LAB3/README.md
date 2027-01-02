# LAB 3 · ก้องรับงานจากมิน

[← LAB 2](../01_LAB2/README.md) · [Week 05](../README.md) · [LAB 4 →](../03_LAB4/README.md)

## วัตถุประสงค์

ก้องเข้ามาร่วมทีมและไม่เคยมีข้อมูลนี้มาก่อน เป้าหมายคือได้ `raw.csv` ที่เหมือนของมินทุกตัวอักษร โดยไม่คัดลอกไฟล์จากโฟลเดอร์ของมิน

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. บอกได้ว่า `git clone` ได้อะไรมา และขาดอะไร
2. เลือกได้ว่าเมื่อไรใช้ `dvc checkout` และเมื่อไรใช้ `dvc pull`

![ก้องถือบัตรรับฝาก แต่ชั้นเก็บของของก้องยังว่าง](../assets/empty-shelf.jpg)

| คำสั่ง | หยิบข้อมูลจากไหน | ใช้เมื่อ |
|---|---|---|
| `dvc checkout` | ห้องเก็บของ**ในเครื่องตัวเอง** | เคยมีข้อมูลรุ่นนั้นแล้ว |
| `dvc pull` | ที่เก็บส่วนกลางบน `dev2` แล้ววางให้ด้วย | เครื่องนี้ยังไม่เคยมี |

## เริ่มแล็บ · ล็อกอินเข้า devtools

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` ในแล็บนี้**คุณคือก้อง** ทำงานในโฟลเดอร์ `digit8-lab/kong`

> โฟลเดอร์ `min` กับ `kong` แทนคอมพิวเตอร์ของคนสองคน ห้ามคัดลอกไฟล์ข้ามโฟลเดอร์

## 1. รับโค้ดและบัตร

**ก. clone โปรเจกต์**

```bash
cd /workspace/digit8-lab
git clone dev2:/srv/git/digit8.git kong
cd kong
ls
```

![LAB 3 ขั้น 1ก clone โปรเจกต์](images/lab3-01a.gif)

```text
$ git clone dev2:/srv/git/digit8.git kong
Cloning into 'kong'...
remote: Enumerating objects: 12, done.
remote: Counting objects: 100% (12/12), done.
remote: Compressing objects: 100% (9/9), done.
remote: Total 12 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
Receiving objects: 100% (12/12), done.
Resolving deltas: 100% (1/1), done.
$ ls
raw.csv.dvc
```

**ข. มีอะไรมาบ้าง**

```bash
cat raw.csv.dvc
find .dvc/cache -type f
```

![LAB 3 ขั้น 1ข มีอะไรมาบ้าง](images/lab3-01b.gif)

```text
$ cat raw.csv.dvc
outs:
- md5: f720b6420816a3e284e2e3bd48a71464
  size: 135212
  hash: md5
  path: raw.csv
$ find .dvc/cache -type f
find: ‘.dvc/cache’: No such file or directory
```

มีบัตรแล้ว แต่ไม่มี `raw.csv` และห้องเก็บของของก้องยังไม่มีอะไรเลย (`No such file or directory`)

## 2. รับตัวข้อมูล

**ก. ลองหยิบจากห้องเก็บของของตัวเอง**

ลองทายก่อนว่า `dvc checkout` ที่ใช้ได้ใน LAB 1 จะใช้ได้ตรงนี้ไหม

```bash
dvc checkout
```

![LAB 3 ขั้น 2ก ลองหยิบจากห้องเก็บของของตัวเอง](images/lab3-02a.gif)

```text
$ dvc checkout
ERROR: Checkout failed for following targets:
raw.csv
Is your cache up to date?
<https://error.dvc.org/missing-files>
```

ไม่ได้ `Is your cache up to date?` แปลว่าห้องเก็บของในเครื่องนี้ไม่มีข้อมูลที่บัตรระบุ

**ข. ไปรับจาก dev2**

ก้องไม่ต้องตั้ง remote เอง เพราะที่อยู่มากับ `.dvc/config` แล้ว

```bash
dvc pull
ls
find .dvc/cache -type f
```

![LAB 3 ขั้น 2ข ไปรับจาก dev2](images/lab3-02b.gif)

```text
$ dvc pull
A       raw.csv
1 file fetched and 1 file added
$ ls
raw.csv  raw.csv.dvc
$ find .dvc/cache -type f
.dvc/cache/files/md5/f7/20b6420816a3e284e2e3bd48a71464
```

`1 file fetched and 1 file added` คือรับเข้าห้องเก็บของหนึ่งไฟล์ แล้ววางในโฟลเดอร์หนึ่งไฟล์

## 3. ตรวจว่าเหมือนของมินจริง

```bash
wc -l raw.csv
md5sum raw.csv ../min/raw.csv
dvc status
```

![LAB 3 ขั้น 3 ตรวจว่าเหมือนของมินจริง](images/lab3-03a.gif)

```text
$ wc -l raw.csv
861 raw.csv
$ md5sum raw.csv ../min/raw.csv
f720b6420816a3e284e2e3bd48a71464  raw.csv
f720b6420816a3e284e2e3bd48a71464  ../min/raw.csv
$ dvc status
Data and pipelines are up to date.
```

**ตรวจผล** รหัสตรงกันทุกตัวอักษร ก้องได้ข้อมูลชุดเดียวกับมินโดยรับผ่าน `dev2`

## โจทย์ฝึก

**ข้อ 1** ก้องลบ `raw.csv` ทิ้ง คราวนี้ `dvc checkout` จะใช้ได้ไหม เพราะอะไร

<details><summary>ดูเฉลย</summary>

```bash
rm raw.csv
dvc checkout
```

```text
$ rm raw.csv
$ dvc checkout
A       raw.csv
```

ใช้ได้ เพราะ `dvc pull` เก็บข้อมูลเข้าห้องเก็บของของก้องไว้แล้ว จึงไม่ต้องต่อ `dev2` อีก

</details>

## สรุป

- `git clone` ได้โค้ดกับบัตร · `dvc pull` ได้ตัวข้อมูล
- ห้องเก็บของเป็นของใครของมัน ถ้าในเครื่องมีแล้วใช้ `dvc checkout` ถ้ายังไม่มีใช้ `dvc pull`

[LAB 4 · ข้อมูลรอบที่สองมาถึง →](../03_LAB4/README.md)

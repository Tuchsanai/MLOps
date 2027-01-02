# LAB 2 · ส่งข้อมูลขึ้น dev2

[← LAB 1](../00_LAB1/README.md) · [Week 05](../README.md) · [LAB 3 →](../02_LAB3/README.md)

## วัตถุประสงค์

ทีมต้องมีที่เก็บส่วนกลาง งานจริงมักเป็นคลาวด์ที่ต้องเช่า บทนี้สร้างเซิร์ฟเวอร์ชื่อ **`dev2`** ขึ้นมาแทน โดยต้องเข้าผ่าน SSH เหมือนเครื่องที่อยู่ไกล

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. บอก DVC ว่าที่เก็บส่วนกลางอยู่ที่ไหนด้วย `dvc remote add`
2. ส่งโค้ดด้วย `git push` และส่งข้อมูลด้วย `dvc push`
3. เข้าไปตรวจบน `dev2` ว่าข้อมูลถึงจริง

![รถคันเล็กของ Git ขนบัตร รถคันใหญ่ของ DVC ขนกระเป๋า ทั้งสองคันไปที่โกดัง dev2](../assets/two-lanes.jpg)

| | ส่งอะไร | คำสั่ง | เก็บที่ไหนบน `dev2` |
|---|---|---|---|
| ช่องทางของ Git | โค้ด บัตร และ tag | `git push` | `/srv/git/digit8.git` |
| ช่องทางของ DVC | ตัวข้อมูล | `dvc push` | `/srv/dvc/digit8` |

ที่เก็บส่วนกลางเรียกว่า **remote** ทั้งใน Git และ DVC แต่เป็นคนละที่กัน

## เริ่มแล็บ · สร้าง dev2 แล้วล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์ทีละคำสั่ง ทำครั้งเดียว

```powershell
docker network create mlops
```

```powershell
docker network connect mlops devtools
```

```powershell
docker run -dit --name dev2 --hostname dev2 --network mlops tuchsanai/devtools:2569_2
```

สามคำสั่งนี้สร้างเครือข่าย ต่อ `devtools` เดิมเข้าไป (งานข้างในไม่หาย) แล้วสร้างเครื่อง `dev2` จาก image เดิมของวิชา

> ⚠️ ห้ามใช้ `docker rm` กับ `dev2` ข้อมูลที่ส่งขึ้นไปจะหายทั้งหมด ถ้าปิดคอมพิวเตอร์ไปแล้วให้พิมพ์ `docker start devtools dev2`

จากนั้นล็อกอินเข้า `devtools` ด้วยรหัสผ่าน `passwd`

```powershell
ssh -p 2222 root@localhost
```

ในแล็บนี้**คุณคือมิน**

## 1. ตั้งกุญแจเข้า dev2

**ก. สร้างกุญแจแล้วส่งไปไว้ที่ dev2**

ทำครั้งเดียว จากนั้นจะเข้า `dev2` ได้โดยไม่ต้องใส่รหัสผ่านทุกครั้ง เมื่อถามว่าเชื่อถือเครื่องนี้ไหม ให้พิมพ์ `yes` แล้วใส่รหัสผ่าน `passwd`

```bash
ssh-keygen -q -t ed25519 -N "" -f ~/.ssh/id_ed25519
ssh-copy-id dev2
```

![LAB 2 ขั้น 1ก สร้างกุญแจแล้วส่งไปไว้ที่ dev2](images/lab2-01a.gif)

```text
$ ssh-keygen -q -t ed25519 -N "" -f ~/.ssh/id_ed25519
$ ssh-copy-id dev2
/usr/bin/ssh-copy-id: INFO: Source of key(s) to be installed: "/root/.ssh/id_ed25519.pub"
The authenticity of host 'dev2 (172.27.0.3)' can't be established.
ED25519 key fingerprint is SHA256:BOu1NGN2+wnbYE4/+nsAobHO/F7PK75I8amr8HsOQu4.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
/usr/bin/ssh-copy-id: INFO: attempting to log in with the new key(s), to filter out any that are already installed
/usr/bin/ssh-copy-id: INFO: 1 key(s) remain to be installed -- if you are prompted now it is to install the new keys
root@dev2's password:

Number of key(s) added: 1

Now try logging into the machine, with:   "ssh 'dev2'"
and check to make sure that only the key(s) you wanted were added.

```

> ถ้าขึ้น `Overwrite (y/n)?` แปลว่ามีกุญแจอยู่แล้ว ให้ตอบ `n` แล้วทำคำสั่งที่สองต่อ ถ้าขึ้น `Could not resolve hostname` ให้กลับไปทำหัวข้อเริ่มแล็บ

**ข. ลองเข้าไป**

ใส่คำสั่งต่อท้าย `ssh dev2` ได้เลย คำสั่งจะทำงานบน `dev2` แล้วกลับมาเอง

```bash
ssh dev2 hostname
ssh dev2 ls /srv
```

![LAB 2 ขั้น 1ข ลองเข้าไป](images/lab2-01b.gif)

```text
$ ssh dev2 hostname
dev2
$ ssh dev2 ls /srv
```

คำสั่งแรกตอบว่า `dev2` ส่วนคำสั่งที่สองไม่แสดงอะไร เพราะ `/srv` ยังว่าง

## 2. ช่องทางของ Git

สร้างที่เก็บโค้ดบน `dev2` ใช้แทน GitHub เพื่อให้ทุกอย่างอยู่ในเครื่องของคุณ `--bare` คือที่เก็บฝั่งเซิร์ฟเวอร์ที่มีแต่ประวัติ ไม่มีไฟล์งานให้แก้ ใช้รับ `git push` อย่างเดียวเหมือน repository บน GitHub

```bash
cd /workspace/digit8-lab/min
ssh dev2 git init -q --bare -b main /srv/git/digit8.git
git remote add origin dev2:/srv/git/digit8.git
git remote -v
```

![LAB 2 ขั้น 2 ช่องทางของ Git](images/lab2-02a.gif)

```text
$ ssh dev2 git init -q --bare -b main /srv/git/digit8.git
$ git remote add origin dev2:/srv/git/digit8.git
$ git remote -v
origin	dev2:/srv/git/digit8.git (fetch)
origin	dev2:/srv/git/digit8.git (push)
```

## 3. ช่องทางของ DVC

**ก. บอก DVC ว่าที่เก็บอยู่ไหน**

```bash
dvc remote add -d storage ssh://dev2/srv/dvc/digit8
cat .dvc/config
```

![LAB 2 ขั้น 3ก บอก DVC ว่าที่เก็บอยู่ไหน](images/lab2-03a.gif)

```text
$ dvc remote add -d storage ssh://dev2/srv/dvc/digit8
Setting 'storage' as a default remote.
$ cat .dvc/config
[core]
    remote = storage
['remote "storage"']
    url = ssh://dev2/srv/dvc/digit8
```

| ส่วนของคำสั่ง | ความหมาย |
|---|---|
| `storage` | ชื่อเล่นของที่เก็บนี้ ตั้งเองได้ |
| `-d` | ให้เป็นที่เก็บหลัก สั่ง `dvc push` แล้วไปที่นี่เลย |
| `ssh://dev2/srv/dvc/digit8` | โฟลเดอร์บน `dev2` ที่จะเก็บข้อมูล DVC สร้างให้เอง |

**ข. บันทึกที่อยู่ลง Git แล้วตั้งชื่อรุ่น**

```bash
git commit -q -a -m "Add remote storage"
git tag data-v1
git log --oneline
```

![LAB 2 ขั้น 3ข บันทึกที่อยู่ลง Git แล้วตั้งชื่อรุ่น](images/lab2-03b.gif)

```text
$ git commit -q -a -m "Add remote storage"
$ git tag data-v1
$ git log --oneline
b3b4595 (HEAD -> main, tag: data-v1) Add remote storage
b906ef9 Data round 1
```

ที่อยู่อยู่ใน `.dvc/config` ซึ่ง Git เก็บให้ เพื่อนที่รับโค้ดไปจึงรู้ทันทีว่าต้องไปรับข้อมูลที่ไหน **ให้ตั้ง remote ก่อนตั้ง tag แรกเสมอ** ไม่อย่างนั้นเมื่อย้อนไปรุ่นนั้น DVC จะไม่รู้จักที่เก็บ

## 4. ส่งทั้งสองช่องทาง

**ก. ส่งโค้ดกับบัตร**

```bash
git push -u origin main --tags
```

![LAB 2 ขั้น 4ก ส่งโค้ดกับบัตร](images/lab2-04a.gif)

```text
$ git push -u origin main --tags
Enumerating objects: 12, done.
Counting objects: 100% (12/12), done.
Delta compression using up to 32 threads
Compressing objects: 100% (9/9), done.
Writing objects: 100% (12/12), 1018 bytes | 1018.00 KiB/s, done.
Total 12 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
To dev2:/srv/git/digit8.git
 * [new branch]      main -> main
 * [new tag]         data-v1 -> data-v1
branch 'main' set up to track 'origin/main'.
```

**ข. ข้อมูลไปด้วยหรือยัง**

`-c` ย่อมาจาก cloud คือเทียบกับที่เก็บส่วนกลางว่าข้อมูลของ**รุ่นที่เปิดอยู่ตอนนี้**ส่งไปครบหรือยัง

```bash
dvc status -c
```

![LAB 2 ขั้น 4ข ข้อมูลไปด้วยหรือยัง](images/lab2-04b.gif)

```text
$ dvc status -c
	new:                raw.csv
```

`new: raw.csv` แปลว่ามีในเครื่อง แต่ยังไม่มีบน `dev2` เพราะ `git push` ไม่ได้ส่งตัวข้อมูล

**ค. ส่งข้อมูล**

```bash
dvc push
dvc status -c
```

![LAB 2 ขั้น 4ค ส่งข้อมูล](images/lab2-04c.gif)

```text
$ dvc push
1 file pushed
$ dvc status -c
Cache and remote 'storage' are in sync.
```

**ง. เข้าไปดูบน dev2**

```bash
ssh dev2 find /srv/dvc -type f
grep md5 raw.csv.dvc
```

![LAB 2 ขั้น 4ง เข้าไปดูบน dev2](images/lab2-04d.gif)

```text
$ ssh dev2 find /srv/dvc -type f
/srv/dvc/digit8/files/md5/f7/20b6420816a3e284e2e3bd48a71464
$ grep md5 raw.csv.dvc
- md5: f720b6420816a3e284e2e3bd48a71464
  hash: md5
```

**ตรวจผล** ชื่อไฟล์บน `dev2` คือรหัสบนบัตร แบบเดียวกับในห้องเก็บของของมิน ข้อมูลอยู่บนอีกเครื่องแล้วจริง

## สรุป

- `git push` ส่งโค้ดกับบัตร · `dvc push` ส่งตัวข้อมูล ต้องสั่งทั้งสองอย่าง
- `dvc status -c` บอกว่าข้อมูลของรุ่นที่เปิดอยู่ยังขาดอะไรบนที่เก็บส่วนกลาง
- ถ้าเปลี่ยนไปใช้คลาวด์จริง `dvc push` ยังเหมือนเดิม เปลี่ยนแค่ที่อยู่กับวิธียืนยันตัวตน

[LAB 3 · ก้องรับงาน →](../02_LAB3/README.md)

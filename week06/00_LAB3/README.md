# LAB 3 · มินส่งข้อมูลขึ้น dev2

[← LAB 2](../../week05/01_LAB2/README.md) · [LAB 4 →](../01_LAB4/README.md)

## วัตถุประสงค์

สัปดาห์ที่แล้วมินทำรายงานเก่าซ้ำได้แล้ว แต่ข้อมูลทุกรุ่นอยู่ในเครื่องของมินเครื่องเดียว ถ้าเครื่องเสียก็หายหมด และก้องก็เอาไปใช้ไม่ได้ ทีมจึงต้องมีที่เก็บข้อมูลส่วนกลางบนเซิร์ฟเวอร์อีกเครื่อง

ในงานจริงที่เก็บนี้มักเป็นคลาวด์ที่ต้องเช่า ในบทนี้เราสร้างเซิร์ฟเวอร์ชื่อ **`dev2`** ขึ้นมาทำหน้าที่แทน เข้าไปดูข้างในได้ด้วย SSH

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. ล็อกอินจากเซิร์ฟเวอร์หนึ่งไปอีกเซิร์ฟเวอร์ด้วย SSH
2. บอก DVC ว่าที่เก็บส่วนกลางอยู่ที่ไหนด้วย `dvc remote add`
3. ส่งข้อมูลด้วย `dvc push` แล้วเข้าไปตรวจว่าข้อมูลไปถึงจริง

## ทฤษฎีที่ใช้ในแล็บนี้

`git push` ส่งโค้ดและบัตรรับฝาก ส่วน `dvc push` ส่ง**ตัวข้อมูล** ที่เก็บส่วนกลางเรียกว่า **remote** เหมือนใน Git แต่เป็นคนละที่กัน

| | ห้องเก็บของในเครื่อง | ห้องเก็บของส่วนกลาง |
|---|---|---|
| อยู่ที่ไหน | `.dvc/cache` ใน `devtools` | โฟลเดอร์บน `dev2` |
| ใครหยิบได้ | มินคนเดียว | ทุกคนที่ล็อกอินเข้า `dev2` ได้ |
| คำสั่ง | `dvc add` | `dvc push` |

## ภาพรวมของแล็บ

| ส่วน | ทำอะไร | ทำในขั้น |
|---|---|---|
| สร้างเซิร์ฟเวอร์ | เปิดเครื่อง `dev2` แล้วต่อเครือข่ายให้สองเครื่องเห็นกัน | เริ่มแล็บ |
| รู้จัก dev2 | ล็อกอินเข้าไปดูว่าเป็นอีกเครื่องจริง | 1 |
| บอกที่อยู่ | ตั้ง remote ให้ DVC | 2 |
| ส่งและตรวจ | `dvc push` แล้วเข้าไปดูไฟล์บน `dev2` | 3 |

## เริ่มแล็บ · สร้าง dev2 แล้วล็อกอินเข้า devtools

เปิด **Windows PowerShell** แล้วพิมพ์ทีละบรรทัด ทำครั้งเดียว

```powershell
docker network create mlops
```

```powershell
docker network connect mlops devtools
```

```powershell
docker run -dit --name dev2 --hostname dev2 --network mlops -p 2223:22 tuchsanai/devtools:2569_2
```

| คำสั่ง | ทำอะไร | ขึ้นอะไร |
|---|---|---|
| บรรทัดแรก | สร้างเครือข่ายชื่อ `mlops` | รหัสยาวหนึ่งบรรทัด |
| บรรทัดที่สอง | ต่อเครื่อง `devtools` เดิมเข้าเครือข่ายนี้ งานข้างในไม่หาย | ไม่ขึ้นอะไร |
| บรรทัดที่สาม | สร้างเครื่อง `dev2` จาก image เดิมของวิชา | รหัสยาวหนึ่งบรรทัด |

> ⚠️ ข้อมูลที่ส่งขึ้นไปอยู่ในเครื่อง `dev2` ห้ามใช้ `docker rm` กับเครื่องนี้ ถ้าปิดเครื่องคอมพิวเตอร์ไปแล้ว ให้เปิดใหม่ด้วย `docker start devtools dev2`

จากนั้นล็อกอินเข้า `devtools` ตามเดิม

```powershell
ssh -p 2222 root@localhost
```

ใส่รหัสผ่าน `passwd` เมื่อเห็น `root@devtools` แปลว่าเข้ามาแล้ว คำสั่งต่อจากนี้พิมพ์ใน devtools ทั้งหมด ในแล็บนี้**คุณคือมิน**

## 1. รู้จัก dev2

**ก. ล็อกอินจาก devtools ไป dev2**

ครั้งแรก SSH จะถามว่าเชื่อถือเครื่องนี้ไหม ให้พิมพ์ `yes` แล้วใส่รหัสผ่าน `passwd` (พิมพ์แล้วไม่ขึ้นบนจอ)

```bash
ssh dev2
```

![LAB 3 ขั้น 1ก ล็อกอินจาก devtools ไป dev2](images/lab3-01a.gif)

```text
$ ssh dev2
The authenticity of host 'dev2 (172.27.0.3)' can't be established.
ED25519 key fingerprint is SHA256:BOu1NGN2+wnbYE4/+nsAobHO/F7PK75I8amr8HsOQu4.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added 'dev2' (ED25519) to the list of known hosts.
root@dev2's password:
Welcome to Ubuntu 24.04.5 LTS (GNU/Linux 6.6.87.2-microsoft-standard-WSL2 x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

This system has been minimized by removing packages and content that are
not required on a system that users do not log into.

To restore this content, you can run the 'unminimize' command.

The programs included with the Ubuntu system are free software;
the exact distribution terms for each program are described in the
individual files in /usr/share/doc/*/copyright.

Ubuntu comes with ABSOLUTELY NO WARRANTY, to the extent permitted by
applicable law.

```

ข้อความต้อนรับยาว ๆ ไม่ต้องอ่าน ให้ดูที่บรรทัดล่างสุด ชื่อหลัง `root@` เปลี่ยนจาก `devtools` เป็น **`dev2`** ตอนนี้คุณอยู่อีกเครื่องแล้ว

**ข. ดูว่าบนเครื่องนี้มีอะไร แล้วออกมา**

```bash
hostname
ls /workspace
exit
```

![LAB 3 ขั้น 1ข ดูว่าบนเครื่องนี้มีอะไร แล้วออกมา](images/lab3-01b.gif)

```text
$ hostname
dev2
$ ls /workspace
$ exit
logout
Connection to dev2 closed.
```

`/workspace` ของ `dev2` ว่างเปล่า ไม่มี `mail-lab` เพราะเป็นคนละเครื่องกัน หลัง `exit` ชื่อกลับเป็น `devtools`

> ถ้าขึ้น `Could not resolve hostname dev2` แปลว่า `dev2` ยังไม่เปิดหรือยังไม่ได้ต่อเครือข่าย ให้กลับไปทำหัวข้อเริ่มแล็บ

## 2. บอก DVC ว่าที่เก็บส่วนกลางอยู่ไหน

**ก. ตั้ง remote**

```bash
cd /workspace/mail-lab/min
dvc remote add --local -d cloud ssh://root@dev2/srv/dvc/run01
```

![LAB 3 ขั้น 2ก ตั้ง remote](images/lab3-02a.gif)

```text
$ dvc remote add --local -d cloud ssh://root@dev2/srv/dvc/run01
Setting 'cloud' as a default remote.
```

| ส่วนของคำสั่ง | ความหมาย |
|---|---|
| `cloud` | ชื่อเล่นของที่เก็บนี้ ตั้งเองได้ |
| `-d` | ให้เป็นที่เก็บหลัก สั่ง `dvc push` แล้วไปที่นี่เลย |
| `--local` | จำที่อยู่นี้ไว้เฉพาะโฟลเดอร์นี้ ไม่ส่งเข้า Git |
| `ssh://root@dev2` | ต่อเข้าเครื่อง `dev2` ด้วยผู้ใช้ `root` |
| `/srv/dvc/run01` | โฟลเดอร์บน `dev2` ที่จะเก็บข้อมูล DVC สร้างให้เอง |

> ถ้าเคยทำบทนี้แล้วและกำลังเริ่มใหม่ทั้งบท ให้เปลี่ยน `run01` เป็น `run02` ทุกที่ เพื่อไม่ให้ปนกับข้อมูลรอบก่อน

**ข. ดูว่าจำไว้ที่ไหน**

```bash
cat .dvc/config.local
cat .dvc/.gitignore
```

![LAB 3 ขั้น 2ข ดูว่าจำไว้ที่ไหน](images/lab3-02b.gif)

```text
$ cat .dvc/config.local
[core]
    remote = cloud
['remote "cloud"']
    url = ssh://root@dev2/srv/dvc/run01
$ cat .dvc/.gitignore
/config.local
/tmp
/cache
```

ที่อยู่เก็บไว้ใน `.dvc/config.local` และใน `.dvc/.gitignore` มี `/config.local` Git จึงถูกสั่งให้ข้ามไฟล์นี้

## 3. ส่งข้อมูล แล้วเข้าไปดูว่าถึงจริง

**ก. ส่ง**

DVC ต่อเข้า `dev2` ด้วย SSH จึงถามรหัสผ่านของ `dev2` คำถามอาจขึ้นซ้อนกับแถบความคืบหน้าจนอ่านยาก เห็นคำว่า `password:` เมื่อไรก็ใส่ `passwd` แล้วกด Enter ได้เลย

```bash
dvc push
```

![LAB 3 ขั้น 3ก ส่ง](images/lab3-03a.gif)

```text
$ dvc push
root@dev2's password:
1 file pushed
```

`1 file pushed` แปลว่าส่งไปหนึ่งไฟล์

**ข. เข้าไปดูบน dev2**

ใส่คำสั่งต่อท้าย `ssh dev2` ได้เลย คำสั่งจะไปทำงานบน `dev2` แล้วกลับมาเอง

```bash
ssh dev2 find /srv/dvc/run01 -type f
```

![LAB 3 ขั้น 3ข เข้าไปดูบน dev2](images/lab3-03b.gif)

```text
$ ssh dev2 find /srv/dvc/run01 -type f
root@dev2's password:
/srv/dvc/run01/files/md5/33/c3fbf0db9e84a41ff152d0f47a1eb8
```

**ค. เทียบกับบัตร**

```bash
grep md5 answers.csv.dvc
```

![LAB 3 ขั้น 3ค เทียบกับบัตร](images/lab3-03c.gif)

```text
$ grep md5 answers.csv.dvc
- md5: 33c3fbf0db9e84a41ff152d0f47a1eb8
  hash: md5
```

ชื่อไฟล์บน `dev2` คือรหัสบนบัตร แบบเดียวกับใน `.dvc/cache` ข้อมูลของมินอยู่บนเซิร์ฟเวอร์อีกเครื่องแล้วจริง ๆ

**ง. ถาม DVC ว่าส่งครบไหม**

`-c` ย่อมาจาก cloud คือให้เทียบกับที่เก็บส่วนกลาง

```bash
dvc status -c
```

![LAB 3 ขั้น 3ง ถาม DVC ว่าส่งครบไหม](images/lab3-03d.gif)

```text
$ dvc status -c
root@dev2's password:
Cache and remote 'cloud' are in sync.
```

**ตรวจผล** ขึ้น `Cache and remote 'cloud' are in sync.` มินจึงมั่นใจว่าก้องมารับข้อมูลได้แล้ว

## สรุป

- ที่เก็บส่วนกลางคือเซิร์ฟเวอร์อีกเครื่องที่เข้าไปได้ด้วย SSH ถ้าใช้คลาวด์จริง คำสั่ง `dvc push` ยังเหมือนเดิม เปลี่ยนแค่ที่อยู่ของ remote กับวิธียืนยันตัวตน
- `git push` ส่งโค้ดกับบัตร · `dvc push` ส่งตัวข้อมูล
- `dvc status -c` เทียบข้อมูลในเครื่องกับที่เก็บส่วนกลาง

[LAB 4 · ก้องรับรายงานล่าสุด →](../01_LAB4/README.md)

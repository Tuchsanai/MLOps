# LAB 2 · โคลน Private repository ลงใน devtools

[← LAB 1](../00_LAB1/README.md) · [Week 02](../README.md)

## วัตถุประสงค์

งานพัฒนาโมเดลจริงมักเริ่มจากโค้ดที่เก็บไว้บน GitHub แบบ Private เพื่อจำกัดผู้เข้าถึงเฉพาะทีม การนำโค้ดนั้นลงมาทำงานในเครื่องจึงต้องผ่านการยืนยันตัวตนทุกครั้ง แล็บนี้ฝึกนำ Private repository จาก GitHub ลงมาไว้ในคอนเทนเนอร์ `devtools` ด้วย `git clone` ผ่าน HTTPS โดยใช้ Personal Access Token (PAT) แทนรหัสผ่านของบัญชี

เมื่อจบแล็บ ผู้เรียนจะสามารถ

1. สร้าง Private repository บน GitHub และหา HTTPS URL สำหรับโคลน
2. สร้าง PAT โดยกำหนดขอบเขตสิทธิ์และอายุให้เหมาะกับงาน
3. โคลน Private repository ด้วยการยืนยันตัวตนสองวิธี และอธิบายความเสี่ยงของแต่ละวิธีได้
4. ตรวจความถูกต้องของสำเนาในเครื่องด้วย `git status` และรหัส commit และตรวจว่าไม่มีโทเคนค้างอยู่ใน `.git/config`

| วิธี | ส่ง PAT อย่างไร | ขั้น |
|---|---|---|
| วิธีที่ 1 | กรอก Username และวาง PAT เมื่อ Git ถาม | 6–8 |
| วิธีที่ 2 | ใส่ PAT ไว้ใน URL ของ `git clone` แล้วลบออกทันทีหลังโคลน | 9–11 |

## ภาพรวมของแล็บ

![ภาพรวม LAB 2 แบ่งเป็น 5 ส่วน: 1 เตรียม GitHub · 2 เข้า devtools · 3 วิธีที่ 1 กรอก PAT · 4 วิธีที่ 2 PAT ใน URL · 5 ตรวจว่าสองโฟลเดอร์มี commit ตรงกัน](images/lab2-overview-v2.png)

ภาพแบ่งงานเป็น 5 ส่วน ให้เดินตามถนนตามเลข 1–5 คู่มือนี้แบ่งงานในภาพเป็น 11 ขั้นให้ลงมือทำตาม เมื่อจบแล็บ ทั้งสองโฟลเดอร์ต้องมีรหัส commit ล่าสุดตรงกันและตรงกับบน GitHub

| ส่วนในภาพ | ทำอะไร | ทำในขั้น | สไลด์หน้า |
| --- | --- | --- | --- |
| 1 · เตรียม GitHub | สร้าง Private repository คัดลอก HTTPS URL แล้วสร้าง PAT | 1–3 | [37–39](../Week02_Git_Slides.html#37) · [42–43](../Week02_Git_Slides.html#42) |
| 2 · เข้า devtools | ล็อกอินผ่าน SSH แล้วเข้าโฟลเดอร์ `/workspace` | 4–5 | [44](../Week02_Git_Slides.html#44) |
| 3 · วิธีที่ 1 · กรอก PAT | โคลนแล้วกรอก PAT เมื่อ Git ถาม จากนั้นตรวจสถานะและ commit | 6–8 | [40](../Week02_Git_Slides.html#40) · [44](../Week02_Git_Slides.html#44) |
| 4 · วิธีที่ 2 · PAT ใน URL | โคลนลงโฟลเดอร์ `pat-lab` แล้วลบโทเคนออกจาก URL | 9–10 | [41](../Week02_Git_Slides.html#41) · [45](../Week02_Git_Slides.html#45) |
| 5 · ตรวจผล | เทียบว่าทั้งสองโฟลเดอร์มี commit ล่าสุดตรงกัน | 11 | [45](../Week02_Git_Slides.html#45) |

<a id="repo"></a>

## 1. สร้าง Private repository บน GitHub

![สร้าง repository แบบ Private และเปิด Add README](images/lab2-01.gif)

ขั้นนี้สร้างที่เก็บโค้ดบน GitHub ชื่อ `complaint-urgency` แบบ Private ซึ่งจะใช้เป็นต้นทางของการโคลนตลอดแล็บนี้ การเปิด **Add README** ทำให้ repository มี commit แรกตั้งแต่สร้าง จึงมีเนื้อหาให้โคลนและมีรหัส commit ไว้เทียบในขั้นสุดท้าย

คัดลอกชื่อนี้ไปใส่ในช่อง **Repository name**

```text
complaint-urgency
```

ที่ [New repository](https://github.com/new) เลือกบัญชีของคุณเป็น **Owner** แล้วตั้งค่าดังนี้

| ช่อง | ค่าที่เลือก | เหตุผล |
|---|---|---|
| Repository name | `complaint-urgency` | ชื่อที่ใช้ในคำสั่งทุกขั้น |
| Visibility | **Private** | เปิดได้เฉพาะผู้มีสิทธิ์ จึงต้องยืนยันตัวตนตอนโคลน |
| Add README | **On** | สร้าง commit แรกให้มีเนื้อหาสำหรับโคลน |
| Add .gitignore และ Add license | **No .gitignore** และ **No license** | ให้ repository มีเพียง `README.md` ไฟล์เดียว |

กด **Create repository** หากมี repository นี้แล้ว ให้เปิดของเดิมโดยไม่ต้องสร้างซ้ำ

**ตรวจผล** หน้า repository แสดงป้าย **Private** และมีไฟล์ `README.md` บนสาขา `main`

## 2. คัดลอก HTTPS URL สำหรับโคลน

![ตรวจป้าย Private และเปิด Code เพื่อดู HTTPS URL](images/lab2-02.gif)

Git ต้องรู้ที่อยู่ของ repository ก่อนจึงจะโคลนได้ ที่อยู่แบบ HTTPS ของ GitHub มีรูปแบบดังนี้ โดย `OWNER` คือชื่อบัญชีเจ้าของ repository

```text
https://github.com/OWNER/complaint-urgency.git
```

เปิด **Code → Local → HTTPS** แล้วคัดลอก URL ที่ลงท้ายด้วย `.git` เก็บหน้านี้ไว้ เพราะจะใช้เทียบรหัส commit ในขั้นที่ 8 และ 11

<a id="pat"></a>
<a id="classic-menu"></a>

## 3. สร้าง Personal Access Token (PAT)

ตั้งแต่ปี 2021 GitHub ไม่รับรหัสผ่านของบัญชีสำหรับคำสั่ง Git ผ่าน HTTPS เมื่อ Git ถาม **Password** ต้องใช้ PAT แทน PAT คือรหัสที่ผู้ใช้สร้างเองได้หลายชุด กำหนดได้ว่าใช้กับ repository ใด ทำอะไรได้บ้าง และหมดอายุเมื่อใด จึงจำกัดความเสียหายได้หากรั่วไหล บัญชีที่สร้าง PAT ต้องมีสิทธิ์อ่าน repository นี้อยู่แล้ว

| ประเภท | ตั้งค่าอย่างไรสำหรับแล็บนี้ | ขอบเขต |
|---|---|---|
| **Fine-grained** (แนะนำ) | เลือกเฉพาะ `complaint-urgency` และตั้ง **Contents → Read-only** | ใช้ได้กับ repository ที่เลือกเท่านั้น ให้สิทธิ์น้อยที่สุดที่การโคลนต้องการ |
| **Tokens (classic)** | **Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token (classic)** ตั้ง Note เป็น `devtools-mlops` อายุ 30 วัน และเลือก `repo` | ครอบคลุมทุก repository ที่บัญชีเข้าถึงได้ ภาพตัวอย่างใช้บัญชีฝึก |

> [!CAUTION]
> หยุดแชร์จอและปิดการบันทึกก่อนสร้างหรือวาง PAT เก็บไว้ในตัวจัดการรหัสผ่าน ห้ามพิมพ์ค่า PAT จริงลงในคำสั่งหรือไฟล์งาน PAT มีสิทธิ์เทียบเท่ารหัสผ่านตามขอบเขตที่เลือกไว้

<details>
<summary>ดูขั้นตอน Classic บน GitHub ตั้งแต่เมนูบัญชีจนถึงปุ่ม Generate token</summary>

![ขั้นตอนสร้าง Classic PAT จากหน้าจอ GitHub](images/lab2-03.gif)

คัดลอกชื่อนี้ไปใส่ในช่อง **Note**

```text
devtools-mlops
```

กด **Generate token** แล้วเก็บค่าทันที เพราะ GitHub จะแสดงเพียงครั้งเดียว จากนั้นกลับไปคัดลอก URL ในขั้นที่ 2 อีกครั้ง

</details>

<a id="clone"></a>

## 4. ล็อกอินเข้า devtools ผ่าน SSH

![เข้า devtools ด้วย SSH จาก Windows PowerShell](images/lab2-04.gif)

ขั้นต่อจากนี้ทำในคอนเทนเนอร์ `devtools` เมื่อ `devtools` ทำงานอยู่ เปิด **Windows PowerShell** แล้วล็อกอินด้วยคำสั่งเดิมจาก Week 01

```powershell
ssh -p 2222 root@localhost
```

หากยืนยันเครื่องครั้งแรก ให้ตรวจลายนิ้วมือก่อนตอบ `yes` เมื่อถาม `password:` ให้พิมพ์รหัส **SSH ของ devtools** (ไม่ใช่ PAT) แล้วกด Enter ระหว่างพิมพ์จะไม่เห็นตัวอักษร

**ตัวอย่างหน้าจอเมื่อล็อกอิน**

```text
root@localhost's password:
root@devtools:~#
```

เมื่อเห็น `root@devtools` แปลว่าอยู่ใน devtools แล้ว ให้พิมพ์ต่อในหน้าต่างเดิม

## 5. เข้าโฟลเดอร์ /workspace

![เข้า /workspace และตรวจตำแหน่งด้วย pwd](images/lab2-05.gif)

`git clone` สร้างโฟลเดอร์ใหม่ในตำแหน่งปัจจุบัน จึงต้องเข้าไปยังโฟลเดอร์งาน `/workspace` ก่อน

```bash
cd /workspace
pwd
```

**ผลรันจริง**

```text
/workspace
```

ถ้ามีโฟลเดอร์ `complaint-urgency` ที่โคลนไว้แล้ว ให้ข้ามไปตรวจในขั้นที่ 7 โดยไม่ลบงานเดิม

<a id="https-clone"></a>

## 6. วิธีที่ 1 · โคลนแล้วกรอก Username และ PAT

![โคลน Private repository ผ่าน HTTPS ใน devtools โดยไม่แสดงรหัสผ่าน](images/lab2-06.gif)

วิธีนี้ใช้ URL ปกติที่ไม่มีข้อมูลยืนยันตัวตน เมื่อ GitHub แจ้งว่าต้องยืนยันตัวตน Git จะถาม Username และ Password ในหน้าต่างเอง PAT จึงไม่ปรากฏในคำสั่งหรือในไฟล์ของ repository

พิมพ์ `git clone` เว้นวรรค แล้ววาง URL จากขั้นที่ 2 หรือแทน `OWNER` ด้วยชื่อเจ้าของ repository ในคำสั่งนี้

```bash
git clone https://github.com/OWNER/complaint-urgency.git
```

| Git ถาม | พิมพ์อะไร |
|---|---|
| `Username for 'https://github.com':` | ชื่อบัญชี GitHub ของคุณ |
| `Password for 'https://OWNER@github.com':` | วาง **PAT** จากขั้นที่ 3 (ไม่ใช่รหัสผ่านบัญชี) ระหว่างวางจะไม่เห็นตัวอักษร |

**ผลรันจริง** (ในคลิป `OWNER` คือบัญชีตัวอย่าง)

```text
Cloning into 'complaint-urgency'...
Username for 'https://github.com': OWNER
Password for 'https://OWNER@github.com':
remote: Enumerating objects: 3, done.
remote: Counting objects: 100% (3/3), done.
remote: Total 3 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
Receiving objects: 100% (3/3), done.
```

ถ้า Git เคยจำข้อมูลยืนยันตัวตนไว้แล้วอาจไม่ถามซ้ำ

<a id="help"></a>

| ข้อความที่เห็น | สาเหตุที่พบบ่อย | วิธีแก้ |
|---|---|---|
| `Repository not found` | URL ผิด หรือบัญชีที่กรอกไม่มีสิทธิ์เข้าถึง repository | ตรวจ `OWNER` และชื่อ repository เทียบกับขั้นที่ 2 |
| `Authentication failed` | วางรหัสผ่านบัญชีแทน PAT หรือ PAT หมดอายุหรือสิทธิ์ไม่พอ | ตรวจวันหมดอายุและสิทธิ์ของ PAT ในขั้นที่ 3 |

## 7. ตรวจสถานะด้วย git status

![เข้า complaint-urgency แล้วตรวจสาขาและสถานะ](images/lab2-07.gif)

เข้าไปในโฟลเดอร์ที่โคลนได้ แล้วตรวจว่าสำเนาในเครื่องอยู่บนสาขาใดและตรงกับต้นทางหรือไม่

```bash
cd /workspace/complaint-urgency
git status
```

**ผลรันจริง**

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

| บรรทัด | ความหมาย |
|---|---|
| `On branch main` | สำเนาในเครื่องอยู่บนสาขา `main` |
| `up to date with 'origin/main'` | ตรงกับสาขา `main` บน GitHub ซึ่ง Git เรียกว่า `origin` |
| `working tree clean` | ยังไม่มีไฟล์ใดถูกแก้ไขหลังโคลน |

## 8. เทียบ commit กับ GitHub

![ตรวจรหัส commit ด้วย git log --oneline](images/lab2-08.gif)

รหัส commit เป็นตัวระบุรุ่นที่ไม่ซ้ำกัน ถ้ารหัสในเครื่องตรงกับบน GitHub แปลว่าได้ประวัติชุดเดียวกัน

```bash
git log --oneline
```

**ผลรันจริง**

```text
90fd812 (HEAD -> main, origin/main, origin/HEAD) Initial commit
```

รหัสของคุณจะต่างจาก `90fd812` ในคลิป เพราะ commit แรกของแต่ละ repository สร้างคนละเวลา ให้เทียบรหัสนี้กับรหัสที่หน้า repository บน GitHub แล้วจดไว้เทียบกับวิธีที่ 2

<a id="clone-pat"></a>

## 9. วิธีที่ 2 · เตรียมโฟลเดอร์ pat-lab

![สร้างโฟลเดอร์ pat-lab และเข้าไปในโฟลเดอร์](images/lab2-09.gif)

วิธีที่ 2 โคลน repository เดิมอีกครั้ง จึงต้องแยกโฟลเดอร์ ไม่ให้ชนกับ `complaint-urgency` ของวิธีที่ 1 เริ่มจาก `/workspace` (ถ้าออกจาก devtools ไปแล้ว ให้ทำขั้นที่ 4–5 ใหม่ ถ้ายังอยู่ใน `complaint-urgency` ให้ `cd /workspace` ก่อน)

```bash
mkdir -p pat-lab
cd pat-lab
```

**ผลรันจริง** ทั้งสองคำสั่งกลับมาที่พรอมต์โดยไม่มีข้อความ และพรอมต์เปลี่ยนเป็น `root@devtools:/workspace/pat-lab#`

## 10. วิธีที่ 2 · โคลนด้วย PAT ใน URL แล้วลบโทเคนออกจาก .git/config

![ใช้ XXXXXXXX แทนโทเคนแล้วเปลี่ยน URL ของ origin](images/lab2-10.gif)

วิธีนี้ใส่ชื่อบัญชีและ PAT ไว้ใน URL Git จึงไม่ต้องถามระหว่างทาง รูปแบบทั่วไปคือ

```bash
git clone https://username:YOUR_TOKEN@github.com/username/repo.git
```

ชื่อก่อน `:` คือบัญชีที่ใช้ยืนยันตัวตน ส่วนชื่อหลัง `github.com/` คือเจ้าของ repository

> [!IMPORTANT]
> คลิปในขั้นนี้ใช้สภาพแวดล้อมฝึกที่ตั้งค่า Git ให้ส่งคำขอไปยังเซิร์ฟเวอร์ HTTPS จำลองใน devtools แม้ URL บนจอจะแสดง github.com ก็ตาม `XXXXXXXX` เป็นโทเคนฝึก ใช้เข้า GitHub จริงไม่ได้ หากทำกับบัญชีจริงให้ใช้วิธีที่ 1 เพราะโทเคนใน URL อาจติดในประวัติคำสั่ง รายการโปรเซส และไฟล์ `.git/config`

ตัวอย่างคำสั่งในคลิปสำหรับเซิร์ฟเวอร์ฝึก

```bash
git clone https://Tuchsanai:XXXXXXXX@github.com/Tuchsanai/complaint-urgency.git
```

**ผลรันจริง**

```text
Cloning into 'complaint-urgency'...
```

Git บันทึก URL ที่ใช้โคลนไว้เป็นที่อยู่ของ `origin` ในไฟล์ `.git/config` โทเคนจึงถูกเก็บไว้ในไฟล์นั้นด้วย ให้เข้าโฟลเดอร์แล้วเปลี่ยน URL ของ `origin` กลับเป็น HTTPS ปกติทันที

```bash
cd complaint-urgency
git remote set-url origin https://github.com/Tuchsanai/complaint-urgency.git
```

**ผลรันจริง** คำสั่งสำเร็จและกลับมาที่พรอมต์โดยไม่มีข้อความ

ตรวจว่าโทเคนไม่ค้างอยู่ใน `.git/config` แล้ว

```bash
git config --get remote.origin.url
```

**ผลรันจริง**

```text
https://github.com/Tuchsanai/complaint-urgency.git
```

| ช่วงเวลา | `remote.origin.url` ใน `.git/config` |
|---|---|
| หลัง `git clone` ด้วย URL ที่มีโทเคน | `https://Tuchsanai:XXXXXXXX@github.com/...` มีโทเคนอยู่ |
| หลัง `git remote set-url` | `https://github.com/...` ไม่มีโทเคนแล้ว |

ถ้ายังเห็น `:XXXXXXXX@` หรือโทเคนของคุณใน URL ให้รัน `git remote set-url` อีกครั้ง

## 11. ตรวจผลเทียบกับวิธีที่ 1

![ตรวจสถานะและ commit ล่าสุด](images/lab2-11.gif)

ตรวจว่าสำเนาของวิธีที่ 2 สะอาดและมี commit ล่าสุดเดียวกับวิธีที่ 1

```bash
git status
git log --oneline -1
```

**ผลรันจริง**

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
90fd812 (HEAD -> main, origin/main, origin/HEAD) Initial commit
```

**จบ LAB 2** เมื่อทั้งสองโฟลเดอร์แสดง `working tree clean` และรหัส commit ล่าสุดตรงกัน ทั้งยังตรงกับรหัสบนหน้า GitHub ในคลิปคือ `90fd812` รหัสของคุณจะเป็นรหัสของ repository ของคุณเอง

| โฟลเดอร์ | วิธียืนยันตัวตน | ผลที่ต้องได้ |
|---|---|---|
| `/workspace/complaint-urgency` | วิธีที่ 1 กรอก Username และ PAT | `working tree clean` และรหัส commit เดียวกับบน GitHub |
| `/workspace/pat-lab/complaint-urgency` | วิธีที่ 2 PAT ใน URL แล้วลบออก | `working tree clean` รหัสเดียวกัน และ URL ของ `origin` ไม่มีโทเคน |

---

[← LAB 1](../00_LAB1/README.md) · [Week 02](../README.md) · [LAB 3 →](../02_LAB3/README.md)

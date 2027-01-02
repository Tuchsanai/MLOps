# Week 06 · Data Pipeline และรุ่นของโมเดล (2/2)

ไปรษณีย์ร้องเรียนว่าจดหมายที่มี**เลข 8** ไปผิดที่บ่อย ทั้งที่โมเดลได้ accuracy 91.9% สัปดาห์นี้มินสร้างโมเดลด้วยสูตรที่ทำซ้ำได้ วัดให้ตรงกับข้อร้องเรียน แก้ด้วยข้อมูล แล้วให้คนที่ไม่เคยเห็นโปรเจกต์พิสูจน์ว่าเป็นจริง

![กระดานคะแนนขึ้น 91.9% แต่ถังจดหมายที่ส่งผิดเต็มไปด้วยเลข 8](assets/digit8.jpg)

## วัตถุประสงค์

เมื่อจบสัปดาห์นี้ ผู้เรียนจะสามารถ

1. เขียน pipeline `prepare → train → evaluate` ด้วย DVC และอธิบายได้ว่าทำไมบางขั้นถูกข้าม (LAB 5–6)
2. วัดผลในขั้นหนึ่งของ pipeline แล้วตัดสินโมเดลจากเกณฑ์ที่ตกลงไว้ก่อน (LAB 7)
3. ออกรุ่นของโมเดลที่ผูกกับข้อมูลและคะแนน แล้วกู้รุ่นใดก็ได้จาก clone ใหม่ (LAB 8–9)

## เรียนตามลำดับนี้

เปิดสไลด์ [Week06_DVC_Slides.html](Week06_DVC_Slides.html) ในเบราว์เซอร์ วิธีใช้เหมือน Week 05 ทำต่อในโฟลเดอร์ `/workspace/digit8-lab` เดิม

| คู่มือ | เรื่อง | คุณคือ | คำสั่งใหม่ |
|---|---|---|---|
| [LAB 5](00_LAB5/README.md) | ให้ DVC จำขั้นตอนแทนเรา | มิน | `dvc stage add` `dvc repro` |
| [LAB 6](01_LAB6/README.md) | DVC รู้เท่าที่เราบอก | มิน | `params` ใน `dvc.yaml` |
| [LAB 7](02_LAB7/README.md) | วัดผลแล้วตัดสินใจ | มิน | `-M` `dvc dag` `dvc metrics show` |
| [LAB 8](03_LAB8/README.md) | เลข 8 ที่ตกหล่นมาถึง | มิน | `dvc metrics diff` `dvc diff` |
| [LAB 9](04_LAB9/README.md) | ผู้ตรวจสอบคนใหม่ | ผู้ตรวจสอบ | ไม่มี |
| [งานส่ง](04_LAB9/README.md#homework) | ด่านตรวจข้อมูล | มิน | ไม่มี |

ถ้าเพิ่งเปิดคอมพิวเตอร์ใหม่ ให้สตาร์ตทั้งสองเครื่องก่อน

```powershell
docker start devtools dev2
```

```powershell
ssh -p 2222 root@localhost
```

ถ้าขาดเรียน Week 05 หรือโฟลเดอร์พัง ให้สร้างจุดเริ่มต้นของ LAB ที่ต้องการด้วย `bash /workspace/digit8-lab/files/catchup.sh 5` รายละเอียดอยู่ใน [Week 05](../week05/README.md)

## ผลที่ต้องได้

| tag | ภาพฝึก (เลข 8) | ถูกทั้งหมด | เลข 8 ถูก | ผ่านเกณฑ์ |
|---|---|---|---|---|
| `model-a` | 1,306 (8) | 331/360 · 91.9% | 7/35 · 20.0% | ไม่ผ่าน |
| `model-b` | 1,437 (139) | 355/360 · 98.6% | 32/35 · 91.4% | ผ่าน |

โค้ด ค่า `k` และชุดทดสอบเหมือนกันทั้งสองรุ่น ต่างกันที่ข้อมูลฝึกอย่างเดียว

## เลือกคำสั่งจากสิ่งที่อยากได้

| อยากได้ | ใช้ |
|---|---|
| รู้ว่าอะไรเปลี่ยน ก่อนลงมือทำ | `dvc status` |
| ผลใหม่จากโค้ดหรือข้อมูลที่เปลี่ยน | `dvc repro` |
| ของเดิมตาม tag และเครื่องนี้เคยมี | `git switch --detach` แล้ว `dvc checkout` |
| ของเดิมตาม tag แต่เครื่องนี้ไม่เคยมี | `git switch --detach` แล้ว `dvc pull` |
| เทียบสองรุ่น | `dvc metrics diff` และ `dvc diff` |

| ข้อความที่เห็น | สาเหตุ | วิธีแก้ |
|---|---|---|
| `already tracked by SCM` | commit ไฟล์ข้อมูลหรือโมเดลเข้า Git ไปแล้ว | ทำตามคำสั่ง `git rm` ที่ DVC แนะนำ |
| `Stage '…' already exists` | ประกาศขั้นชื่อนี้ไปแล้ว | แก้ใน `dvc.yaml` โดยตรง |
| `overlaps with an output of stage` | สั่ง `dvc add` กับไฟล์ที่สูตรสร้าง | ไม่ต้องทำอะไร DVC ดูแลไฟล์นี้อยู่แล้ว |
| `up to date` ทั้งที่แก้ค่าไปแล้ว | สิ่งที่แก้ไม่ได้ประกาศไว้ในสูตร | เพิ่มใน `deps` หรือ `params` |

## สัปดาห์ถัดไป

`dvc metrics diff` เทียบได้ทีละสองรุ่น ถ้าลองปรับค่าหลายสิบแบบจะจำและเทียบทั้งหมดอย่างไร นั่นคือหน้าที่ของ **MLflow**

## อ่านต่อ

- [DVC · Data Pipelines](https://dvc.org/doc/start/data-pipelines/data-pipelines) · [Metrics, Parameters, Plots](https://dvc.org/doc/start/data-pipelines/metrics-parameters-plots)
- [dvc stage add](https://dvc.org/doc/command-reference/stage/add) · [dvc repro](https://dvc.org/doc/command-reference/repro) · [dvc.yaml](https://dvc.org/doc/user-guide/project-structure/dvcyaml-files)

[← Week 05 · เริ่มต้นใช้ DVC](../week05/README.md)

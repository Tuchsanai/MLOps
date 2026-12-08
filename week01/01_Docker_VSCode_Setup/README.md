# คู่มือเตรียมสภาพแวดล้อมทดลองด้วย Docker และ VS Code (`devtools`)

**Machine Learning Operations (MLOps)** · สัปดาห์ที่ 1 · ภาคปฏิบัติ

บทนี้พาผู้เรียนเตรียม **container ชื่อ `devtools`** ด้วยคำสั่ง Docker ทีละขั้นด้วยตัวเอง เมื่อทำจบจะได้ Linux หนึ่งเครื่องที่ใช้ทำ LAB ของวิชานี้ได้ตลอดทั้งเทอม

| เมื่อจบบทนี้ ผู้เรียนจะมี | ตรวจได้จาก |
|---|---|
| Docker Desktop และ VS Code ที่มองเห็น container | หัวข้อ 1–2 |
| container `devtools` ที่รันอยู่ พร้อม port และพื้นที่เก็บงาน และตรวจได้จาก Docker Desktop | หัวข้อ 3 |
| ทางเข้าไปทำงานใน container 3 ทาง: VS Code, JupyterLab, SSH | หัวข้อ 4 |
| เครื่องมือของวิชาครบ: Python, Node.js, Git, Docker และ **MLflow** ที่เปิดหน้าเว็บและบันทึกการทดลองได้ | หัวข้อ 5 |

## ก่อนเริ่ม: ทำไมวิชา MLOps จึงใช้ container `devtools`

บททฤษฎีของสัปดาห์นี้สรุปว่า โมเดลที่แม่นใน notebook ยังไม่ใช่ระบบ งานส่วนใหญ่ของ MLOps อยู่รอบโมเดล เช่น การเก็บรุ่นของโค้ดและข้อมูล การบันทึกการทดลอง การห่อโมเดลเป็นบริการ และการเฝ้าระวังหลังปล่อยใช้ งานเหล่านี้ต้องใช้เครื่องมือหลายตัวทำงานร่วมกันบน Linux วิชานี้จึงเตรียม Linux ไว้ให้ในรูปของ container หนึ่งตัว มีเหตุผล 4 ข้อ

### 1) ทุกคนใช้สภาพแวดล้อมเดียวกัน ตรวจงานและช่วยแก้ปัญหาได้ง่าย

เครื่องของผู้เรียนแต่ละคนต่างกัน บางคนใช้ Windows บางคนใช้ macOS รุ่นของ Python และแพ็กเกจที่ติดตั้งไว้ก็ไม่เหมือนกัน ถ้าทุกคนติดตั้งเครื่องมือลงเครื่องตัวเองโดยตรง คำสั่งเดียวกันจะได้ผลต่างกัน และงานที่รันผ่านบนเครื่องผู้เรียนอาจรันไม่ผ่านบนเครื่องผู้สอน

วิชานี้ให้ทุกคนสร้าง container จาก **image เดียวกัน** คือ `tuchsanai/devtools:2569_2` ข้างในจึงเป็น Ubuntu รุ่นเดียวกัน และมีเครื่องมือรุ่นเดียวกันทุกเครื่อง ผลที่ได้คือ

- คำสั่งใน LAB พิมพ์ตามได้ตรงตัว ไม่ต้องแปลงตามระบบปฏิบัติการ
- เมื่อผู้เรียนติดปัญหา ผู้สอนทำซ้ำอาการเดียวกันได้บนเครื่องตัวเอง
- งานที่ส่งถูกตรวจในสภาพแวดล้อมเดียวกับตอนที่ผู้เรียนทำ

![Image เดียวกัน สร้างเป็น container devtools บน Windows, macOS และ Linux ได้เครื่องมือชุดเดียวกัน ผู้สอนจึงช่วยแก้ปัญหาและตรวจงานได้ง่าย](assets/00-same-image-same-environment.png)

*ภาพแนวคิด: สร้างด้วย AI เพื่ออธิบายการเรียน ไม่ใช่ภาพหน้าจอจริง*

**CPU ต่างชนิดกันก็ใช้ image เดียวกันได้** เครื่องของผู้เรียนมี CPU สองตระกูล และโปรแกรมที่ build ให้ตระกูลหนึ่งรันบนอีกตระกูลโดยตรงไม่ได้ image ของวิชาจึงถูก build ไว้ทั้งสองแบบภายใต้ชื่อเดียว เมื่อสั่ง `docker pull` Docker จะเลือกแบบที่ตรงกับเครื่องให้เอง ผู้เรียนทุกคนจึงพิมพ์คำสั่งเดียวกัน

| เครื่องของผู้เรียน | CPU | แบบของ image ที่ Docker เลือกให้ |
|---|---|---|
| Windows หรือ Linux ทั่วไป และ Mac รุ่น Intel | Intel, AMD | `linux/amd64` |
| Mac ชิป Apple Silicon (M1, M2, M3 และรุ่นถัดไป) | ARM | `linux/arm64` |
| Windows on Arm และ Linux บนเครื่อง ARM | ARM | `linux/arm64` |

ทั้งสองแบบสร้างจาก Dockerfile ไฟล์เดียวกัน จึงมีเครื่องมือชุดเดียวกันและรุ่นเดียวกัน

ความเหมือนกันนี้มีขอบเขต แพ็กเกจที่ผู้เรียนติดตั้งเพิ่มเองภายหลังจะทำให้ container ของแต่ละคนเริ่มต่างกัน เมื่อ LAB ใดต้องติดตั้งเพิ่ม เอกสารของ LAB นั้นจะระบุคำสั่งและเวอร์ชันไว้ให้ทำตามเหมือนกันทุกคน

### 2) ได้ Linux หนึ่งเครื่องสำหรับทดลอง

`devtools` ทำงานเหมือน Linux server หนึ่งเครื่องที่อยู่ในเครื่องของเรา ข้างในติดตั้งเครื่องมือพื้นฐานไว้แล้ว

| เครื่องมือใน `devtools` | ใช้ทำอะไรในวิชานี้ |
|---|---|
| Ubuntu 24.04 และ Bash | ฝึกคำสั่ง Linux แบบเดียวกับ server ที่ใช้ deploy จริง |
| Python 3 และ JupyterLab | เตรียมข้อมูล เทรนโมเดล และทดลองโค้ด |
| Git | ควบคุมเวอร์ชันของโค้ด (ใช้คู่กับ DVC สำหรับข้อมูลใน LAB ถัดไป) |
| Docker (รันซ้อนใน container ได้) | ห่อโมเดลเป็น image และรันบริการ เช่น REST API หรือ database |
| Node.js 22 | รันเว็บ frontend เช่น Next.js |
| SSH | ฝึกเข้าเครื่องจากระยะไกล แบบเดียวกับที่ใช้กับเครื่อง GPU ที่เช่า |
| **MLflow** | บันทึกการทดลอง (Tracking) และขึ้นทะเบียนโมเดล (Model Registry) |

เพราะข้างในมีทั้ง Node.js และ Docker เราจึงรันเว็บแอปและบริการต่าง ๆ ใน container นี้ได้ และเปิดดูจากเบราว์เซอร์บนเครื่องของเราผ่าน port ที่เปิดออกมา

การทดลองต้องมีการลองผิดลองถูก ถ้าติดตั้งแพ็กเกจหรือแก้การตั้งค่าจน container ใช้งานไม่ได้ เราลบ container แล้วสร้างใหม่จาก image เดิมได้ในไม่กี่นาที โดยเครื่องหลักไม่ได้รับผลกระทบ ส่วนงานที่เก็บไว้ใน `/workspace` ยังอยู่ เพราะเราผูกโฟลเดอร์นี้กับ volume ในหัวข้อ 3.2

### 3) `devtools` เป็นศูนย์กลางของ LAB และ Mini Project

ระบบ ML ที่ใช้งานจริงประกอบด้วยหลายบริการที่ทำงานร่วมกัน ใน LAB และ Mini Project เราจำลองระบบแบบนั้นได้โดยใช้ `devtools` เป็นเครื่องกลาง

![devtools เป็นศูนย์กลาง: เครื่องของเราที่ไม่มี GPU เชื่อมเข้า devtools ทาง VS Code, SSH และ Browser ข้างในรัน Frontend, Model API, Database, MLflow, JupyterLab และ Docker ส่วนงานเทรนส่งไป GPU ที่เช่าจากภายนอก แล้ว Metrics และ Model กลับมาเก็บที่ MLflow](assets/00-devtools-lab-hub.png)

*ภาพแนวคิด: สร้างด้วย AI เพื่ออธิบายการเรียน Frontend, Model API และ Database ในกล่อง devtools เป็นสิ่งที่ผู้เรียนจะสร้างเองใน LAB ถัดไป image ติดตั้งมาให้เฉพาะเครื่องมือในตารางของข้อ 2*

| ส่วนของระบบ | รันที่ไหน | เหตุผล |
|---|---|---|
| Frontend (เช่น Next.js) | `devtools` | ใช้ทรัพยากรน้อย และต้องเปิดดูจากเบราว์เซอร์ของเรา |
| Model API (REST API) | `devtools` | เป็นจุดที่ frontend เรียกใช้โมเดล ทดสอบได้ในเครื่องเดียวกัน |
| Database | `devtools` (รันเป็น container ซ้อนข้างใน) | เก็บข้อมูลของแอปและข้อมูลที่ใช้เฝ้าระวัง |
| MLflow (Tracking + Model Registry) | `devtools` | เป็นที่เก็บผลการทดลองและรุ่นของโมเดลที่เดียว ไม่หายเมื่อคืนเครื่อง GPU |
| Training และ Inference ที่ต้องใช้ GPU | GPU ที่เช่าจากภายนอก เช่น [Vast.ai](https://vast.ai/) | เครื่องของผู้เรียนส่วนใหญ่ไม่มี GPU และการเช่าคิดเงินตามเวลาที่ใช้ |

**เหตุผลที่แยกแบบนี้** เครื่อง GPU ที่เช่าคิดค่าใช้จ่ายตามเวลาที่เปิดเครื่อง เราจึงเปิดเฉพาะตอนเทรนหรือตอนรันโมเดลขนาดใหญ่ แล้วปิดเมื่อเสร็จ ถ้าเก็บผลการทดลองและโมเดลไว้บนเครื่องที่เช่า ข้อมูลจะหายไปพร้อมกับเครื่อง ระบบที่ออกแบบถูกจึงให้เครื่อง GPU ทำหน้าที่คำนวณอย่างเดียว แล้วส่ง Metrics และ Model กลับมาเก็บที่ MLflow ใน `devtools` ซึ่งเปิดอยู่ตลอดและไม่มีค่าเช่า

การแยกแบบนี้ตรงกับระบบที่ใช้งานจริง ซึ่งบริการแต่ละส่วนอยู่คนละเครื่องและคุยกันผ่านเครือข่าย ผู้เรียนจึงได้ฝึกเชื่อมต่อเครื่องด้วย SSH และ API ตั้งแต่ใน LAB

ข้อควรรู้ 2 ข้อ

- `devtools` ไม่ได้เชื่อมกับเครื่อง GPU ให้เอง ผู้เรียนต้องมีบัญชีของผู้ให้บริการ เติมเงิน และสร้างเครื่องเอง ขั้นตอนอยู่ใน LAB ที่ใช้ GPU
- Vast.ai เป็นตัวอย่างหนึ่ง ผู้ให้บริการรายอื่นหรือเครื่อง GPU ของห้องปฏิบัติการใช้แทนได้ด้วยแนวคิดเดียวกัน

### 4) เครื่องมือใน `devtools` ครอบคลุมทั้ง 3 pipeline ของวิชา

| Pipeline | สิ่งที่ทำใน `devtools` |
|---|---|
| **Build Pipeline** | เขียนโค้ดเตรียมข้อมูลและเทรนด้วย Python เก็บเวอร์ชันด้วย Git บันทึกการทดลองและขึ้นทะเบียนโมเดลด้วย MLflow |
| **Deploy Pipeline** | ห่อโมเดลเป็น Docker image เปิดเป็น REST API และต่อกับ frontend |
| **Monitoring Pipeline** | เก็บ log และผลทำนาย แล้ววิเคราะห์ drift ด้วย Python และ JupyterLab |

### container `devtools` สร้างมาจากไหน

ทั้งหมดเริ่มจากโฟลเดอร์ [`00_Devtool_Container`](00_Devtool_Container/readme.md) ในรีโปนี้ ไฟล์สำคัญคือ [Dockerfile](00_Devtool_Container/Dockerfile) ซึ่งเป็นสูตรที่บอกทีละขั้นว่าให้เริ่มจาก Ubuntu 24.04 แล้วติดตั้งอะไรบ้าง ส่วน [start.sh](00_Devtool_Container/start.sh) เป็นสคริปต์ที่เปิด SSH, Docker และ JupyterLab ทุกครั้งที่ container เริ่มทำงาน

![แผนภาพ โฟลเดอร์ 00_Devtool_Container มี Dockerfile ผ่าน docker build เป็น image tuchsanai/devtools:2569_2 แล้ว docker run เป็น container devtools](assets/00-dockerfile-to-devtools.png)

*ภาพแนวคิด: สร้างด้วย AI โค้ดในกรอบด้านล่างเป็นตัวอย่างย่อของ Dockerfile จริง*

ผู้สอนนำสูตรนี้ไป **build** เป็น image แล้วเก็บไว้บน Docker Hub ผู้เรียนจึงไม่ต้อง build เอง เพียง **run** image นี้ก็ได้ container `devtools` ตามขั้นตอนในหัวข้อ 3 ผู้ที่ต้องการลอง build เองทำตาม [readme ของโฟลเดอร์](00_Devtool_Container/readme.md) ได้

**image กับ container ต่างกันอย่างไร** image คือต้นแบบที่ไม่เปลี่ยน ส่วน container คือพื้นที่ทำงานที่สร้างจากต้นแบบนั้น ไฟล์ที่เราสร้างใน container จะหายเมื่อลบ container ยกเว้นไฟล์ที่อยู่ใน volume ซึ่งมีวงจรชีวิตแยกต่างหาก ตาม [เอกสารการจัดเก็บข้อมูลของ Docker](https://docs.docker.com/engine/storage/)

**ข้อควรระวังเรื่องความปลอดภัย** container นี้รันด้วย `--privileged` เพื่อให้ใช้ Docker ข้างในได้ และใช้รหัสผ่าน SSH ที่เหมือนกันทุกเครื่อง จึงเหมาะกับการเรียนบนเครื่องของตัวเองเท่านั้น ห้ามเปิด port ของ container นี้ออกสู่ internet

---

## 1. ติดตั้ง Docker Desktop บน Windows

เริ่มจากดาวน์โหลดและติดตั้ง Docker Desktop บนเครื่องของผู้เรียนก่อนสร้าง container หากติดตั้งไว้แล้ว ให้ตรวจสถานะพร้อมใช้งานตามหัวข้อ 1.4 ผู้ใช้ macOS ดาวน์โหลดจากเว็บไซต์เดียวกันและทำตาม[คู่มือติดตั้งสำหรับ Mac](https://docs.docker.com/desktop/setup/install/mac-install/) แล้วข้ามไปหัวข้อ 1.4

### 1.1 เปิดเว็บไซต์และเลือกไฟล์ดาวน์โหลด

1. เปิด [เว็บไซต์ Docker Desktop](https://www.docker.com/products/docker-desktop/)

![หน้าเว็บไซต์ Docker Desktop แบบเต็มหน้าจอก่อนเปิดเมนูดาวน์โหลด](assets/00-docker-website-overview.png)

*ภาพหน้าเว็บไซต์จริงก่อนคลิกดาวน์โหลด ภาพโปรแกรมที่ปรากฏบนเว็บเป็นตัวอย่างของ Docker*

2. คลิก **Download Docker Desktop** เพื่อเปิดรายการระบบปฏิบัติการ
3. สำหรับ Windows ที่ใช้ CPU Intel หรือ AMD ทั่วไป เลือก **Download for Windows – AMD64** (รองรับทั้ง Intel และ AMD) ส่วนเครื่อง Windows on Arm ให้เลือก **ARM64**
4. หากไม่ทราบชนิดเครื่อง ให้ดู **Settings → System → About → System type** ก่อนเลือก

![หน้าเว็บไซต์ Docker จริงและเมนูเลือกดาวน์โหลด](assets/00-docker-download-menu.png)

*ภาพจับจากเว็บไซต์ Docker จริง แสดงตำแหน่งปุ่มและรายการดาวน์โหลด*

### 1.2 ไฟล์ที่ดาวน์โหลดอยู่ที่ไหน?

หลังเลือก Windows เบราว์เซอร์จะดาวน์โหลดไฟล์ **Docker Desktop Installer.exe** รอจนดาวน์โหลดเสร็จ หากมีหน้าต่างถามตำแหน่งจัดเก็บ ให้เลือกโฟลเดอร์ที่หาได้ง่าย เช่น **Downloads**

- เปิด File Explorer แล้วเลือก **Downloads** จากแถบด้านซ้าย โดยทั่วไปไฟล์จะอยู่ที่ `C:\Users\<ชื่อผู้ใช้>\Downloads` เว้นแต่ตั้งค่าเบราว์เซอร์ให้บันทึกไว้ที่อื่น
- อีกวิธีคือเปิดรายการดาวน์โหลดของ Chrome หรือ Edge ด้วย **Ctrl + J** แล้วเลือก **Show in folder / แสดงในโฟลเดอร์** ที่รายการ Docker Desktop Installer
- ถ้าเคยดาวน์โหลดซ้ำ ชื่อไฟล์อาจมีเลขต่อท้าย เช่น `Docker Desktop Installer (1).exe`

### 1.3 ติดตั้ง Docker Desktop

1. ดับเบิลคลิก **Docker Desktop Installer.exe** ที่ดาวน์โหลดไว้ แล้วทำตามขั้นตอนติดตั้ง โดยใช้ค่าเริ่มต้น และเลือก **Use WSL 2 instead of Hyper-V** หากมีตัวเลือกนี้
2. เมื่อติดตั้งเสร็จ กด **Close** และรีสตาร์ตเครื่องหากระบบร้องขอ
3. เปิด **Docker Desktop** อ่านและยอมรับข้อตกลงหากตกลง แล้วรอให้สถานะเป็น **Engine running** โดยใช้โหมด **Linux containers**

บน Windows นั้น Docker Desktop รัน Linux container ผ่าน WSL 2 ซึ่งมี Linux kernel รองรับอยู่เบื้องหลัง ตาม [เอกสาร Docker Desktop บน WSL 2](https://docs.docker.com/desktop/features/wsl/) หากระบบแจ้งปัญหา WSL หรือข้อกำหนดเครื่อง ให้ดูวิธีแก้ใน [คู่มือติดตั้ง Docker Desktop สำหรับ Windows](https://docs.docker.com/desktop/setup/install/windows-install/)

### 1.4 เปิด Docker Desktop และตรวจด้วย PowerShell

ภาพเคลื่อนไหวด้านล่างแสดงขั้นตอนทั้งหมดหลังติดตั้งเสร็จ: ดับเบิลคลิกไอคอน **Docker Desktop** บนหน้าจอ → รอให้โปรแกรมเปิดขึ้นมาจนขึ้น **Engine running** → เปิด **PowerShell** แล้วพิมพ์ `docker --version` และ `docker info`

![ภาพเคลื่อนไหวจริง ดับเบิลคลิกไอคอน Docker Desktop รอ Engine running แล้วเปิด PowerShell พิมพ์ docker --version และ docker info](assets/01-docker-desktop-open-check.gif)

*อัดจากหน้าจอจริง (ประมาณ 32 วินาที วนซ้ำ) ช่วงรอโปรแกรมเปิดเร่งความเร็ว 2 เท่า พื้นหลังและไอคอนอื่นบนเดสก์ท็อปถูกแทนด้วยวอลเปเปอร์ที่สร้างด้วย AI เพื่อซ่อนข้อมูลส่วนตัว และเบลออวาตาร์บัญชีกับบรรทัด ID ของ engine ไว้ ส่วนหน้าต่าง Docker Desktop และผลใน PowerShell เป็นของจริง*

**1) ดับเบิลคลิกไอคอน Docker Desktop** บนหน้าจอ หรือค้นหา **Docker Desktop** จาก Start menu แล้วรอให้หน้าต่างโปรแกรมเปิดขึ้นมา ครั้งแรกอาจใช้เวลาสักครู่

**2) ตรวจมุมล่างซ้ายของหน้าต่าง** ต้องขึ้น **Engine running** ถ้าเพิ่งติดตั้งใหม่ หน้า **Containers** จะว่าง และขึ้นข้อความ *Your running containers show up here* เพราะยังไม่ได้สร้าง container ใด ๆ ซึ่งถือว่าปกติ

![Docker Desktop หลังติดตั้ง หน้า Containers ว่าง และมุมล่างซ้ายขึ้น Engine running](assets/01-docker-desktop-empty.png)

*ภาพที่ 1: Docker Desktop จริงหลังเปิดโปรแกรม ยังไม่มี container ใด ๆ กรอบสีแดงคือสถานะ Engine running (เบลออวาตาร์บัญชีไว้) เมนูบางรายการอาจต่างกันตามเวอร์ชันและการตั้งค่า เช่น Kubernetes จะแสดงเฉพาะเมื่อเปิดใช้งาน*

**3) เปิด PowerShell บน Windows** (ค้นหา *PowerShell* จาก Start menu) แล้วพิมพ์ทีละคำสั่ง:

```powershell
docker --version
docker info
```

- `docker --version` ตรวจว่ามีโปรแกรม Docker CLI แล้ว จะได้ผลประมาณ `Docker version 29.x.x, build ...`
- `docker info` ต้องแสดงข้อมูลส่วน **Server** ได้ด้วย เช่น `Operating System: Docker Desktop`, `CPUs`, `Total Memory` แปลว่า CLI ติดต่อ Docker Engine ได้สำเร็จ

![ผลจริงของ docker info ใน PowerShell แสดงข้อมูลฝั่ง Server](assets/01-powershell-docker-info.png)

*ภาพที่ 2: ช่วงท้ายของผล `docker info` จริง ข้อมูลยาวจึงเลื่อนขึ้นไป ส่วนบนสุดคือ Client ส่วนที่เห็นคือข้อมูลฝั่ง Server (เบลอบรรทัด ID ไว้) ตัวเลขอย่าง CPUs, Memory และเวอร์ชันจะต่างกันตามเครื่อง*

หาก `docker info` ขึ้นข้อผิดพลาดว่าติดต่อ daemon ไม่ได้ (เช่น *error during connect* หรือ *Cannot connect to the Docker daemon*) แปลว่า engine ยังไม่พร้อม ให้รอจน Docker Desktop ขึ้น **Engine running** แล้วรันคำสั่งอีกครั้ง

## 2. เตรียม VS Code

**เปิดโปรแกรม VS Code**

เปิด **Visual Studio Code** จาก Start menu หรือไอคอนบนเครื่อง หากยังไม่มี ให้ติดตั้งจาก [เว็บไซต์ Visual Studio Code](https://code.visualstudio.com/) ก่อน

![หน้า VS Code ก่อนเปิดส่วนขยาย](assets/02-vscode-open.jpg)

**คลิก Extensions แล้วค้นหา Dev Containers**

คลิกไอคอน **Extensions** รูปสี่เหลี่ยมที่แถบด้านซ้าย หรือกด `Ctrl+Shift+X` แล้วพิมพ์ **Dev Containers** ในช่องค้นหา

![ค้นหา Dev Containers ใน Extensions](assets/02-vscode-search.jpg)

**เลือกของ Microsoft แล้วกด Install**

คลิก **Dev Containers** ของ **Microsoft** เพื่อเปิดรายละเอียด แล้วกด **Install** รอให้ติดตั้งเสร็จ

![หน้ารายละเอียด Dev Containers ของ Microsoft](assets/02-dev-containers.jpg)

*เครื่องตัวอย่างติดตั้งแล้วจึงแสดง Disable / Uninstall เครื่องที่ยังไม่มีส่วนขยายจะเห็น Install ในบริเวณเดียวกัน*

**ติดตั้ง Container Tools แล้วเปิดแถบ Containers**

เมื่อ Dev Containers ติดตั้งเสร็จ ปุ่มจะเปลี่ยนเป็น **Disable / Uninstall** จากนั้นค้นหา **Container Tools** ของ **Microsoft** ในช่องค้นหาเดิม แล้วกด **Install**

ติดตั้งเสร็จแล้ว ที่แถบด้านซ้ายจะมี **ไอคอนรูปกล่อง (Containers)** เพิ่มขึ้นมา คลิกไอคอนนี้ แถบด้านข้างจะแสดงหัวข้อ **Containers**, **Images**, **Registries** และ **Networks** แปลว่า VS Code มองเห็น Docker บนเครื่องแล้ว แถบนี้ใช้ **Attach Visual Studio Code** เข้า container ในหัวข้อ 4.1 ถ้ายังไม่เคยสร้าง container หัวข้อ Containers จะยังว่าง ซึ่งถือว่าปกติ

ภาพเคลื่อนไหวด้านล่างแสดงทั้งขั้นตอน ตั้งแต่เปิด Extensions จนแถบ Containers ขึ้นมา:

![ภาพเคลื่อนไหวจริง ติดตั้ง Dev Containers และ Container Tools แล้วคลิกไอคอนรูปกล่องจนแถบ Containers ขึ้นมา](assets/02-vscode-dev-containers-install.gif)

*อัดจากหน้าจอจริงด้วย VS Code โปรไฟล์ใหม่ที่ยังไม่มีส่วนขยาย (ประมาณ 46 วินาที วนซ้ำ) ช่วงรอหลังติดตั้งเร่งความเร็ว และครอปเฉพาะหน้าต่าง VS Code*

![แถบ Containers ของ Container Tools หลังติดตั้งเสร็จ](assets/02-container-tools-panel.png)

*ผลที่ต้องได้: ไอคอนรูปกล่องที่แถบซ้าย (กรอบแดงเล็ก) และแถบ Containers ที่เปิดขึ้นมา (กรอบแดงใหญ่) ในภาพและภาพเคลื่อนไหวลบรายการใต้ Images ของเครื่องตัวอย่างออก เพื่อให้เหมือนเครื่องที่เพิ่งติดตั้ง ถ้าเครื่องผู้เรียนเคย pull image ไว้แล้ว จะเห็นรายการ image ในหัวข้อนี้*

## 3. สร้าง container `devtools` ด้วยคำสั่ง Docker

หัวข้อนี้พิมพ์คำสั่งใน **PowerShell** (Windows) หรือ **Terminal** (macOS, Linux) บนเครื่องของเรา ก่อนเริ่ม Docker Desktop ต้องขึ้น **Engine running** ตามหัวข้อ 1.4 ให้พิมพ์ทีละคำสั่งและอ่านผลก่อนไปคำสั่งถัดไป

### 3.1 ดึง image ของวิชา

```powershell
docker pull tuchsanai/devtools:2569_2
```

คำสั่งนี้ดาวน์โหลด image จาก Docker Hub มาเก็บไว้ในเครื่อง ครั้งแรกใช้เวลาหลายนาทีตามความเร็ว internet เมื่อเสร็จจะขึ้นบรรทัด `Status: Downloaded newer image for tuchsanai/devtools:2569_2` ตรวจว่ามี image แล้วด้วย

```powershell
docker images tuchsanai/devtools
```

### 3.2 สร้างและรัน container

คำสั่งด้านล่างเป็นบรรทัดเดียว คัดลอกไปวางได้ทั้งใน PowerShell และ Terminal

```powershell
docker run -dit --name devtools --hostname devtools --privileged -p 2222:22 -p 8885:8888 -p 5001:5000 -v devtools-workspace:/workspace tuchsanai/devtools:2569_2
```

| ส่วนของคำสั่ง | ความหมาย |
|---|---|
| `-dit` | รันอยู่เบื้องหลัง และมี terminal ให้เข้าไปใช้ได้ |
| `--name devtools` | ตั้งชื่อ container ชื่อนี้ใช้ในทุกคำสั่งถัดไป |
| `--hostname devtools` | ตั้งชื่อเครื่องข้างใน prompt จึงขึ้นเป็น `root@devtools` |
| `--privileged` | จำเป็นสำหรับรัน Docker ซ้อนใน container |
| `-p <เครื่องเรา>:<container>` | เปิด port จาก container ออกมาที่เครื่องของเรา (ดูตารางถัดไป) |
| `-v devtools-workspace:/workspace` | ผูก volume ชื่อ `devtools-workspace` เข้ากับโฟลเดอร์ `/workspace` งานในโฟลเดอร์นี้ไม่หายเมื่อลบ container |
| `tuchsanai/devtools:2569_2` | image ที่ใช้สร้าง |

บทนี้เปิด port เท่าที่จำเป็น 3 ตัว คือบริการที่ใช้จริงในสัปดาห์นี้ port ที่ไม่ได้ใช้ไม่ควรเปิดทิ้งไว้ เพราะเพิ่มโอกาสชนกับโปรแกรมอื่นและเปิดช่องให้เข้าถึง container โดยไม่จำเป็น

| บริการ | port บนเครื่องเรา | port ใน container | ใช้เมื่อ |
|---|---|---|---|
| SSH | 2222 | 22 | หัวข้อ 4.3 |
| JupyterLab | 8885 | 8888 | หัวข้อ 4.2 |
| MLflow UI | **5001** | 5000 | หัวข้อ 5.3 |

port ต้องกำหนดตั้งแต่ตอนสร้าง container การเพิ่ม port ภายหลังต้องลบ container แล้วสร้างใหม่ เมื่อ LAB ใดต้องใช้ port เพิ่ม เช่น เว็บ frontend หรือ REST API ของโมเดล เอกสารของ LAB นั้นจะให้คำสั่ง `docker run` ชุดใหม่ที่มี port เพิ่ม การสร้าง container ใหม่ไม่ทำให้งานใน `/workspace` หาย เพราะงานอยู่ใน volume

**ทำไม MLflow ใช้ port 5001 บนเครื่องเรา** port 5000 บน macOS ถูก AirPlay Receiver ใช้อยู่ และบน Windows บางเครื่องก็มีโปรแกรมอื่นใช้ วิชานี้จึงเปิด MLflow ออกมาที่ port `5001` เหมือนกันทุกเครื่อง เลขฝั่งขวา (`5000`) คือ port ภายใน container ซึ่งไม่ชนกับเครื่องเรา

**ถ้า port อื่นชน** Docker จะแจ้งข้อผิดพลาด `port is already allocated` หรือ `address already in use` ให้ลบ container ที่สร้างไม่สำเร็จด้วย `docker rm -f devtools` แล้วรันคำสั่งเดิมโดยเปลี่ยนเลข **ฝั่งซ้าย** ของ port ที่ชน เช่น `-p 2223:22` เลขฝั่งขวาห้ามเปลี่ยน

### 3.3 ตรวจใน Docker Desktop ว่า container ทำงานแล้ว

![ภาพเคลื่อนไหว เปิด Docker Desktop คลิก Containers ดูแถว devtools ที่มีจุดสีเขียวและ Image tuchsanai/devtools:2569_2 แล้วดู Engine running ที่มุมล่างซ้าย](assets/03-docker-desktop-check.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของเครื่องตัวอย่าง แถบคำอธิบายด้านล่าง วงสีแดง และตัวชี้เมาส์เพิ่มเข้าไปภายหลัง เฟรมแรกที่เป็นไอคอนบนเดสก์ท็อป เป็นภาพที่จัดวางขึ้นใหม่เพื่อไม่ให้เห็นไฟล์ส่วนตัวบนเครื่อง* *(ประมาณ 14 วินาที วนซ้ำ)*

1. เปิดโปรแกรม **Docker Desktop** แล้วคลิก **Containers** ที่เมนูด้านซ้าย
2. หาแถวที่คอลัมน์ **Name** เขียนว่า `devtools` แล้วตรวจ 3 จุดในแถวนี้
   - **จุดสีเขียว** หน้าชื่อ แปลว่า container กำลังรัน
   - คอลัมน์ **Image** ต้องเป็น `tuchsanai/devtools:2569_2`
   - คอลัมน์ **Port(s)** แสดง `2222:22` และลิงก์ **Show all ports (3)** แปลว่าเปิด port ครบ 3 คู่
3. มุมล่างซ้ายของหน้าต่างต้องขึ้น **Engine running**

![หน้า Containers ของ Docker Desktop แสดงแถว devtools มีจุดสีเขียว Image tuchsanai/devtools:2569_2 และ Port 2222:22 พร้อมลิงก์ Show all ports (3)](assets/03-docker-desktop-devtools-running.png)

*ภาพนิ่งของขั้นเดียวกัน หมายเลขในภาพตรงกับรายการด้านบน ภาพจริงจาก Docker Desktop พิมพ์ `devtools` ในช่อง Search เพื่อแสดงเฉพาะ container นี้ และเบลออวาตาร์บัญชีไว้*

## 4. เข้าไปทำงานใน container

มี 3 ทางเข้าถึง `devtools` ทุกทางเข้าไปที่เครื่องเดียวกันและเห็นไฟล์ชุดเดียวกัน เลือกใช้ตามงาน

| ทางเข้า | เหมาะกับ |
|---|---|
| VS Code (Attach) | เขียนโค้ดหลายไฟล์ ทางหลักของวิชานี้ |
| JupyterLab | ทดลองโค้ดทีละ cell และดูกราฟ |
| SSH | ฝึกเข้าเครื่องจากระยะไกล และคัดลอกไฟล์เข้าออก |

### 4.1 VS Code: Attach เข้า container

![ภาพเคลื่อนไหว เปิด VS Code คลิกไอคอน Containers คลิกขวาที่ devtools เลือก Attach Visual Studio Code แล้วหน้าต่างใหม่เชื่อมเข้า container](assets/04-vscode-attach.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของเครื่องตัวอย่าง แถบคำอธิบายด้านล่าง วงสีแดง และตัวชี้เมาส์เพิ่มเข้าไปภายหลัง เฟรมแรกที่เป็นไอคอนบนเดสก์ท็อป และเมนูคลิกขวาในขั้นที่ 3 (นำมาจากภาพหน้าจอจริงอีกภาพหนึ่ง) เป็นภาพที่จัดวางขึ้นใหม่เพื่อไม่ให้เห็นไฟล์ส่วนตัวบนเครื่อง* *(ประมาณ 18 วินาที วนซ้ำ)*

1. เปิดโปรแกรม **VS Code** แล้วคลิก **ไอคอนรูปกล่อง (Containers)** ที่แถบด้านซ้าย
2. ใต้ **Individual Containers** จะเห็น `tuchsanai/devtools:2569_2 devtools` มีสามเหลี่ยมสีเขียว แปลว่ากำลังรัน
3. **คลิกขวา** ที่แถวนี้ แล้วเลือก **Attach Visual Studio Code**
4. VS Code เปิดหน้าต่างใหม่ ครั้งแรกต้องรอให้ติดตั้ง VS Code Server ใน container ซึ่งใช้เวลาหลายนาทีตามความเร็ว internet
5. เมื่อเชื่อมต่อแล้ว มุมล่างซ้ายของหน้าต่างใหม่จะขึ้น **Container tuchsanai/devtools:2569_2 (devtools)**

![หน้าต่าง VS Code ที่เชื่อมเข้า container devtools แล้ว มุมล่างซ้ายขึ้น Container tuchsanai/devtools:2569_2 และ Terminal ขึ้น prompt root@devtools](assets/04-vscode-attached.png)

*ภาพจริงของหน้าต่าง VS Code หลัง Attach กรอบแดงคือจุดที่ใช้ตรวจว่าอยู่ใน container แล้ว*

อีกวิธีคือกด `Ctrl+Shift+P` แล้วค้นหา `Dev Containers: Attach to Running Container...` แล้วเลือก `devtools` ตาม [คู่มือ Attach ของ VS Code](https://code.visualstudio.com/docs/devcontainers/attach-container)

ในหน้าต่างที่เชื่อมต่อแล้ว เลือก **File → Open Folder** แล้วพิมพ์ `/workspace` เพื่อเปิดโฟลเดอร์งาน จากนั้นเปิด **Terminal → New Terminal** จะได้ shell ของ Linux ใน container พิมพ์ `whoami` ต้องได้ `root`

### 4.2 JupyterLab ผ่านเบราว์เซอร์

![ภาพเคลื่อนไหว เปิด Google Chrome พิมพ์ localhost:8885/lab หน้า Launcher ของ JupyterLab ขึ้นมา คลิก Terminal แล้วพิมพ์คำสั่งใน container](assets/04-jupyterlab-open.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของเครื่องตัวอย่าง แถบคำอธิบายด้านล่าง วงสีแดง และตัวชี้เมาส์เพิ่มเข้าไปภายหลัง เฟรมแรกที่เป็นไอคอนบนเดสก์ท็อป และตัวอักษรที่กำลังพิมพ์ในแถบที่อยู่ เป็นภาพที่จัดวางขึ้นใหม่เพื่อไม่ให้เห็นไฟล์ส่วนตัวบนเครื่อง* *(ประมาณ 18 วินาที วนซ้ำ)*

1. เปิดเบราว์เซอร์ เช่น **Google Chrome**
2. พิมพ์ `localhost:8885/lab` ในแถบที่อยู่แล้วกด Enter เข้าได้ทันทีโดยไม่ต้องใส่รหัสผ่าน
3. ที่หน้า **Launcher** คลิก **Terminal** ในกลุ่ม **Other** เพื่อเปิด shell หรือคลิก **Python 3** ในกลุ่ม **Notebook** เพื่อสร้าง notebook หากไม่เห็น Launcher ให้กดปุ่ม **+**
4. ใน Terminal สังเกต prompt ขึ้นต้นด้วย `root@devtools` แปลว่าคำสั่งที่พิมพ์ทำงานใน container

`8885` คือ port บนเครื่องของเราที่ต่อไปยัง port `8888` ของ JupyterLab ใน container ตามที่กำหนดไว้ในหัวข้อ 3.2

### 4.3 SSH จากเครื่องของเรา

![ภาพเคลื่อนไหว เปิด PowerShell พิมพ์ ssh root@localhost -p 2222 ตอบ yes ใส่รหัสผ่าน แล้ว prompt เปลี่ยนเป็น root@devtools และพิมพ์คำสั่งตรวจเวอร์ชันของเครื่องมือ](assets/04-ssh-login-check.gif)

*ภาพเคลื่อนไหวจำลองการพิมพ์ในหน้าต่าง PowerShell ข้อความที่แสดงคัดจากผลจริงของการ SSH เข้า container `devtools` ชื่อผู้ใช้ Windows เปลี่ยนเป็น `student` และปิดค่า fingerprint ไว้ (ประมาณ 34 วินาที วนซ้ำ)*

1. เปิด **PowerShell** จาก Start menu (macOS และ Linux ใช้ **Terminal**)
2. พิมพ์คำสั่งด้านล่างแล้วกด Enter

```powershell
ssh root@localhost -p 2222
```

3. ครั้งแรก ssh จะถามยืนยันตัวตนของเครื่องปลายทาง ให้พิมพ์ `yes`
4. ใส่รหัสผ่าน `passwd` แล้วกด Enter ขณะพิมพ์รหัสผ่านจะไม่มีตัวอักษรขึ้นบนจอ
5. เมื่อ prompt เปลี่ยนเป็น `root@devtools` แปลว่าเข้า container แล้ว พิมพ์ `exit` เมื่อต้องการออก

วิธีนี้เป็นวิธีเดียวกับที่ใช้เข้า Linux server จริงและเครื่อง GPU ที่เช่า ต่างกันเพียงชื่อเครื่องและ port การเข้าด้วย key แทนรหัสผ่าน และการคัดลอกไฟล์ด้วย `scp` อยู่ใน [readme ของ 00_Devtool_Container](00_Devtool_Container/readme.md) ขั้นที่ 3–4

**ถ้าเคยสร้าง `devtools` มาก่อนแล้วสร้างใหม่** ssh จะแจ้ง `REMOTE HOST IDENTIFICATION HAS CHANGED` เพราะ container ใหม่มีตัวตนใหม่ ให้ลบข้อมูลเก่าด้วย `ssh-keygen -R "[localhost]:2222"` แล้วเชื่อมต่ออีกครั้ง

## 5. ตรวจเครื่องมือ และเปิดใช้ MLflow

คำสั่งในหัวข้อนี้พิมพ์ **ใน container** ผ่านทางเข้าใดก็ได้ในหัวข้อ 4 สังเกต prompt ต้องขึ้นต้นด้วย `root@devtools` ภาพเคลื่อนไหวในหัวข้อ 4.3 แสดงการพิมพ์คำสั่งของหัวข้อ 5.1 และ 5.2 ครบทุกคำสั่ง

### 5.1 ตรวจเวอร์ชันของเครื่องมือพื้นฐาน

```bash
python --version
node -v
git --version
docker --version
```

ผลจาก image `tuchsanai/devtools:2569_2` ที่ทดสอบเมื่อ 8 ธันวาคม 2026

```text
Python 3.12.3
v22.23.5
git version 2.56.1
Docker version 29.10.1, build c48360f
```

ผู้เรียนทุกคนควรได้ผลตรงกันทุกบรรทัด เพราะใช้ image เดียวกัน ถ้าไม่ตรง ให้ตรวจว่า pull image ถูก tag หรือไม่

### 5.2 ตรวจ MLflow

MLflow เป็นเครื่องมือหลักของวิชานี้ ใช้บันทึกการทดลองแต่ละครั้ง (parameter, metric, ไฟล์โมเดล) และขึ้นทะเบียนรุ่นของโมเดลใน Model Registry image ของวิชาติดตั้ง MLflow มาให้แล้ว ตรวจด้วย

```bash
mlflow --version
```

ผลจาก image `2569_2` คือ `mlflow, version 3.18.0` ถ้าขึ้น `mlflow: command not found` แปลว่า container ถูกสร้างจาก image รุ่นก่อน (`2569_1`) ให้กลับไปดึง image `2569_2` แล้วสร้าง container ใหม่ตามหัวข้อ 3

### 5.3 เปิด MLflow server และหน้าเว็บ

**ขั้นที่ 1 เปิด server ใน container** สร้างโฟลเดอร์เก็บข้อมูลของ MLflow ไว้ใน `/workspace` แล้วเปิด server จากโฟลเดอร์นั้น

```bash
mkdir -p /workspace/mlflow-server
cd /workspace/mlflow-server
mlflow server --host 0.0.0.0 --port 5000
```

![ภาพเคลื่อนไหว พิมพ์ mkdir และ cd เข้า /workspace/mlflow-server แล้วพิมพ์ mlflow server --host 0.0.0.0 --port 5000 จนขึ้นบรรทัด Uvicorn running on http://0.0.0.0:5000](assets/05-mlflow-server-start.gif)

*ภาพเคลื่อนไหวจำลองการพิมพ์ใน Terminal ของ container ข้อความ log คัดจากผลจริงของ MLflow 3.18.0 โดยตัดบรรทัดที่ซ้ำออก (ประมาณ 20 วินาที วนซ้ำ)*

รอจนขึ้นบรรทัดที่มี `Uvicorn running on http://0.0.0.0:5000` แปลว่า server พร้อมแล้ว

**ขั้นที่ 2 เปิดหน้าเว็บจากเครื่องของเรา** เปิด Google Chrome แล้วพิมพ์ `localhost:5001` ในแถบที่อยู่

![ภาพเคลื่อนไหว เปิด Google Chrome พิมพ์ localhost:5001 หน้า Welcome to MLflow ขึ้นมา แล้วคลิก Model training](assets/05-mlflow-open.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของเครื่องตัวอย่าง แถบคำอธิบายด้านล่าง วงสีแดง และตัวชี้เมาส์เพิ่มเข้าไปภายหลัง เฟรมแรกที่เป็นไอคอนบนเดสก์ท็อป และตัวอักษรที่กำลังพิมพ์ในแถบที่อยู่ เป็นภาพที่จัดวางขึ้นใหม่เพื่อไม่ให้เห็นไฟล์ส่วนตัวบนเครื่อง* *(ประมาณ 16 วินาที วนซ้ำ)*

1. เปิด **Google Chrome** แล้วพิมพ์ `localhost:5001` ในแถบที่อยู่ กด Enter
2. หน้า **Welcome to MLflow** ขึ้นมา แปลว่าเบราว์เซอร์บนเครื่องเราต่อถึง server ใน container แล้ว
3. คลิก **Model training** ที่มุมซ้ายบน (MLflow เปิดมาที่โหมด GenAI ก่อน) เมนูด้านซ้ายจะเปลี่ยนเป็น **Experiments** และ **Model registry**

จุดที่ต้องเข้าใจ 4 ข้อ

- **เลข port สองตัวไม่เท่ากัน** ใน container server ฟังที่ port `5000` แต่คำสั่ง `docker run` ในหัวข้อ 3.2 เปิดออกมาที่ port `5001` ของเครื่องเรา เบราว์เซอร์บนเครื่องเราจึงใช้ `localhost:5001` ส่วนโค้ดที่รันใน container (หัวข้อ 5.4) ใช้ `localhost:5000`
- **`--host 0.0.0.0`** ทำให้ server รับการเชื่อมต่อจากนอก container ถ้าไม่ใส่ server จะรับเฉพาะจากใน container และเบราว์เซอร์บนเครื่องของเราจะเปิดไม่ได้
- **Terminal นี้ถูก server ใช้อยู่** ให้ปล่อยไว้ แล้วเปิด Terminal ใหม่สำหรับคำสั่งถัดไป กด `Ctrl+C` เมื่อต้องการหยุด server
- **server ไม่เริ่มเองหลัง restart container** ต้องสั่งคำสั่งชุดนี้ใหม่ทุกครั้ง ส่วนข้อมูลการทดลองเดิมยังอยู่ใน `/workspace/mlflow-server`

ห้ามตั้งชื่อโฟลเดอร์หรือไฟล์ของตัวเองว่า `mlflow` หรือ `mlflow.py` เพราะ Python จะ import โฟลเดอร์หรือไฟล์นั้นแทนไลบรารีจริง แล้วขึ้น `AttributeError: module 'mlflow' has no attribute ...`

### 5.4 บันทึกการทดลองครั้งแรก

เปิด Terminal ใหม่ใน container แล้วสร้างโฟลเดอร์ของสัปดาห์นี้

```bash
mkdir -p /workspace/week01
cd /workspace/week01
```

สร้างไฟล์ `hello_mlflow.py` ในโฟลเดอร์นี้ด้วย VS Code แล้วพิมพ์โค้ดด้านล่าง

```python
import mlflow

mlflow.set_tracking_uri("http://localhost:5000")   # โค้ดนี้รันใน container จึงใช้ port 5000
mlflow.set_experiment("week01-hello")

with mlflow.start_run(run_name="first-run"):
    mlflow.log_param("learning_rate", 0.01)
    mlflow.log_metric("accuracy", 0.95)

print("logged to MLflow")
```

รันไฟล์

```bash
python hello_mlflow.py
```

ต้องเห็น `logged to MLflow` เป็นบรรทัดสุดท้าย จากนั้นกลับไปที่ <http://localhost:5001> แล้วรีเฟรชหน้า

![ภาพเคลื่อนไหว ใน MLflow คลิก experiment week01-hello คลิก run first-run แล้วเห็น Metrics accuracy 0.95 และ Parameters learning_rate 0.01](assets/05-mlflow-first-run.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Google Chrome บนเครื่องตัวอย่าง แถบคำอธิบาย วงสีแดง และตัวชี้เมาส์เพิ่มเข้าไปภายหลัง (ประมาณ 13 วินาที วนซ้ำ)*

1. ที่มุมซ้ายบน เลือกโหมด **Model training** (MLflow เปิดมาที่โหมด GenAI ก่อน)
2. คลิก experiment ชื่อ **week01-hello**
3. คลิก run ชื่อ **first-run**

หน้า Overview ของ run จะแสดง metric `accuracy` = 0.95 และ parameter `learning_rate` = 0.01 ตามที่โค้ดบันทึกไว้

![หน้า MLflow UI ของ run ชื่อ first-run แสดง Metrics accuracy 0.95, Parameters learning_rate 0.01, Status Finished และ Source hello_mlflow.py](assets/07-mlflow-first-run.png)

*ภาพจริงจาก MLflow 3.18.0 ใน container ที่สร้างจาก image `2569_2` หลังรัน `hello_mlflow.py` เวลา Run ID และ Duration ของผู้เรียนจะต่างจากในภาพ*

ตัวเลขในตัวอย่างนี้พิมพ์ใส่เองเพื่อทดสอบการเชื่อมต่อ ใน LAB ถัดไปตัวเลขเหล่านี้จะมาจากการเทรนโมเดลจริง สิ่งที่ได้จากขั้นนี้คือวงจรที่ใช้ตลอดวิชา: โค้ดเทรนส่งผลไปที่ MLflow server แล้วเราเปิดดูและเปรียบเทียบจากหน้าเว็บ เมื่อย้ายการเทรนไปเครื่อง GPU ที่เช่า โค้ดส่วนนี้เปลี่ยนเพียงที่อยู่ใน `set_tracking_uri` ให้ชี้กลับมาที่ MLflow ของเรา

## 6. ดูแล container

### 6.1 คำสั่งที่ใช้บ่อย

พิมพ์บนเครื่องของเรา (PowerShell หรือ Terminal)

| คำสั่ง | ผล |
|---|---|
| `docker ps -a --filter name=devtools` | ดูสถานะ รวมถึงตอนที่หยุดอยู่ |
| `docker stop devtools` | หยุด container งานและแพ็กเกจที่ติดตั้งไว้ยังอยู่ |
| `docker start devtools` | เปิด container ตัวเดิมกลับมาใช้ต่อ |
| `docker logs devtools` | ดู log ตอนเริ่มทำงาน |
| `docker exec -it devtools bash` | เข้า shell โดยไม่ผ่าน SSH |

หลังเปิดเครื่องใหม่ ให้เปิด Docker Desktop รอจนขึ้น **Engine running** แล้วใช้ `docker start devtools` ไม่ต้อง `docker run` ซ้ำ เพราะ `docker run` สร้าง container ใหม่ และจะแจ้งว่าชื่อ `devtools` ถูกใช้แล้ว

### 6.2 เริ่มใหม่เมื่อ container มีปัญหา

```powershell
docker rm -f devtools
```

จากนั้นรันคำสั่ง `docker run` ในหัวข้อ 3.2 อีกครั้ง ผลของการเริ่มใหม่คือ

| สิ่งที่ยังอยู่ | สิ่งที่หาย |
|---|---|
| ไฟล์ทั้งหมดใน `/workspace` รวมถึงข้อมูลของ MLflow ใน `/workspace/mlflow-server` | แพ็กเกจที่ติดตั้งเพิ่มเองด้วย `pip`, `apt` หรือ `npm` |
| image `tuchsanai/devtools:2569_2` ในเครื่อง และเครื่องมือที่มากับ image เช่น MLflow | ไฟล์ที่อยู่นอก `/workspace` และ image ที่ดึงไว้ด้วย Docker ข้างใน |

จึงควรเก็บงานทุกอย่างไว้ใน `/workspace` เสมอ และจดคำสั่งติดตั้งแพ็กเกจที่เพิ่มเองไว้ในไฟล์ เช่น `requirements.txt` เพื่อติดตั้งซ้ำได้

**ถ้า `pip install` ขึ้น `Cannot uninstall ... RECORD file not found`** แปลว่าแพ็กเกจที่กำลังติดตั้งต้องการอัปเกรดแพ็กเกจที่ Ubuntu ติดตั้งมากับระบบ ซึ่ง pip ถอนไม่ได้ ให้เพิ่ม `--ignore-installed <ชื่อแพ็กเกจที่ error แจ้ง>` ในคำสั่ง เช่น `pip install --ignore-installed blinker <แพ็กเกจที่ต้องการ>` คำสั่ง `docker volume rm devtools-workspace` ลบงานทั้งหมดใน `/workspace` อย่างถาวร ใช้เมื่อแน่ใจว่าไม่ต้องการงานนั้นแล้วเท่านั้น

### 6.3 ทางเลือก: Docker Compose และการ build image เอง

โฟลเดอร์ [00_Devtool_Container](00_Devtool_Container/readme.md) มี `docker-compose.yml` ที่รวมการตั้งค่าของหัวข้อ 3.2 ไว้ในไฟล์เดียว และอ่านค่าส่วนตัว เช่น port หรือ token จากไฟล์ `.env` ในโฟลเดอร์เดียวกัน รวมถึงขั้นตอน build image จาก Dockerfile ด้วยตัวเอง ผู้เรียนที่ทำหัวข้อ 3 สำเร็จแล้วไม่จำเป็นต้องทำส่วนนี้

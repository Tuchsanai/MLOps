# คู่มือเตรียมสภาพแวดล้อมทดลองด้วย Docker และ VS Code (`devtools`)

## ก่อนเริ่ม: ทำไมวิชา MLOps จึงใช้ container `devtools`

### 1) ทุกคนใช้สภาพแวดล้อมเดียวกัน ตรวจงานและช่วยแก้ปัญหาได้ง่าย

เครื่องของผู้เรียนแต่ละคนต่างกัน ทั้งระบบปฏิบัติการ รุ่นของ Python และแพ็กเกจที่ติดตั้งไว้ ถ้าทุกคนติดตั้งเครื่องมือลงเครื่องตัวเองโดยตรง คำสั่งเดียวกันจะได้ผลต่างกัน และงานที่รันผ่านบนเครื่องผู้เรียนอาจรันไม่ผ่านบนเครื่องผู้สอน

วิชานี้ให้ทุกคนสร้าง container จาก **image เดียวกัน** คือ `tuchsanai/devtools:2569_2` ข้างในจึงเป็น Ubuntu และเครื่องมือรุ่นเดียวกันทุกเครื่อง

![Image เดียวกัน สร้างเป็น container devtools บน Windows, macOS และ Linux ได้เครื่องมือชุดเดียวกัน ผู้สอนจึงช่วยแก้ปัญหาและตรวจงานได้ง่าย](assets/00-same-image-same-environment.png)

- คำสั่งใน LAB พิมพ์ตามได้ตรงตัว ไม่ต้องแปลงตามระบบปฏิบัติการ
- เมื่อผู้เรียนติดปัญหา ผู้สอนทำซ้ำอาการเดียวกันได้บนเครื่องตัวเอง
- งานที่ส่งถูกตรวจในสภาพแวดล้อมเดียวกับตอนที่ผู้เรียนทำ

image นี้ถูก build ไว้สองแบบภายใต้ชื่อเดียว เมื่อสั่ง `docker pull` Docker จะเลือกแบบที่ตรงกับ CPU ของเครื่องให้เอง ผู้เรียนทุกคนจึงพิมพ์คำสั่งเดียวกัน

| เครื่องของผู้เรียน | CPU | แบบของ image ที่ Docker เลือกให้ |
|---|---|---|
| Windows หรือ Linux ทั่วไป และ Mac รุ่น Intel | Intel, AMD | `linux/amd64` |
| Mac ชิป Apple Silicon (M1, M2, M3 และรุ่นถัดไป) | ARM | `linux/arm64` |
| Windows on Arm และ Linux บนเครื่อง ARM | ARM | `linux/arm64` |

### 2) ได้ Linux หนึ่งเครื่องสำหรับทดลอง

`devtools` ทำงานเหมือน Linux server หนึ่งเครื่องที่อยู่ในเครื่องของเรา ข้างในติดตั้งเครื่องมือของวิชาไว้แล้ว สร้าง container เสร็จก็ใช้ได้ทันที

![ภายใน container devtools มี Ubuntu 24.04 และ Bash, Python 3 และ JupyterLab, Git, Docker, Node.js 22, SSH และ MLflow พร้อมคำอธิบายว่าแต่ละตัวใช้ทำอะไร](assets/00-devtools-tools-inside.png)

เมื่อทดลองจน container ใช้งานไม่ได้ เราลบแล้วสร้างใหม่จาก image เดิมได้ในไม่กี่นาที โดยเครื่องหลักไม่ได้รับผลกระทบ

### 3) `devtools` เป็นศูนย์กลางของ LAB และ Mini Project

![devtools เป็นศูนย์กลาง: เครื่องของเราที่ไม่มี GPU เชื่อมเข้า devtools ทาง VS Code, SSH และ Browser ข้างในรัน Frontend, Model API, Database, MLflow, JupyterLab และ Docker ส่วนงานเทรนส่งไป GPU ที่เช่าจากภายนอก แล้ว Metrics และ Model กลับมาเก็บที่ MLflow](assets/00-devtools-lab-hub.png)

### 4) เครื่องมือใน `devtools` ครอบคลุมทั้ง 3 pipeline ของวิชา

| Pipeline | สิ่งที่ทำใน `devtools` |
|---|---|
| **Build Pipeline** | เขียนโค้ดเตรียมข้อมูลและเทรนด้วย Python เก็บเวอร์ชันด้วย Git บันทึกการทดลองและขึ้นทะเบียนโมเดลด้วย MLflow |
| **Deploy Pipeline** | ห่อโมเดลเป็น Docker image เปิดเป็น REST API และต่อกับ frontend |
| **Monitoring Pipeline** | เก็บ log และผลทำนาย แล้ววิเคราะห์ drift ด้วย Python และ JupyterLab |

### container `devtools` สร้างมาจากไหน

![แผนภาพ โฟลเดอร์ 00_Devtool_Container มี Dockerfile ผ่าน docker build เป็น image tuchsanai/devtools:2569_2 แล้ว docker run เป็น container devtools](assets/00-dockerfile-to-devtools.png)

เส้นทางมี 3 ขั้น ตามภาพจากซ้ายไปขวา

1. **สูตร** อยู่ในโฟลเดอร์ [`00_Devtool_Container`](00_Devtool_Container/readme.md) ของรีโปนี้ ไฟล์ [Dockerfile](00_Devtool_Container/Dockerfile) บอกทีละขั้นว่าให้เริ่มจาก Ubuntu 24.04 แล้วติดตั้งอะไรบ้าง ส่วน [start.sh](00_Devtool_Container/start.sh) เปิด SSH, Docker และ JupyterLab ทุกครั้งที่ container เริ่มทำงาน
2. **image** ผู้สอนนำสูตรไป **build** เป็น image `tuchsanai/devtools:2569_2` แล้วเก็บไว้บน Docker Hub ผู้เรียนจึงไม่ต้อง build เอง
3. **container** ผู้เรียน **run** image นี้ตามLAB 3 ก็ได้ container `devtools` ที่เป็นพื้นที่ทำงานของตัวเอง

image คือต้นแบบที่ไม่เปลี่ยน ส่วน container คือพื้นที่ทำงานที่สร้างจากต้นแบบนั้น ไฟล์ที่สร้างใน container จะหายเมื่อลบ container

**ข้อควรระวัง** container นี้รันด้วย `--privileged` และใช้รหัสผ่าน SSH ที่เหมือนกันทุกเครื่อง จึงเหมาะกับการเรียนบนเครื่องของตัวเองเท่านั้น ห้ามเปิด port ของ container นี้ออกสู่ internet

*ภาพประกอบในส่วนนี้เป็นภาพแนวคิดที่สร้างด้วย AI ไม่ใช่ภาพหน้าจอจริง ในภาพของข้อ 3 นั้น Frontend, Model API และ Database เป็นสิ่งที่ผู้เรียนจะสร้างเองใน LAB ถัดไป และ GPU ที่เช่าต้องสมัครและสร้างเครื่องเอง*

---

## ลำดับของ LAB

บทนี้มี 5 LAB ทำตามลำดับ แต่ละ LAB มีผลที่ต้องได้ก่อนไป LAB ถัดไป

| LAB | ทำอะไร | ขั้นย่อย | ผลที่ต้องได้ |
|---|---|---|---|
| **LAB 1** | ติดตั้ง Docker Desktop | 1.1–1.4 | Docker Desktop ขึ้น **Engine running** |
| **LAB 2** | เตรียม VS Code | ติดตั้งส่วนขยาย 2 ตัว | VS Code มีแถบ **Containers** |
| **LAB 3** | สร้าง container `devtools` | 3.1–3.3 | Docker Desktop แสดง `devtools` มีจุดสีเขียว |
| **LAB 4** | เข้าไปทำงานใน container | 4.1–4.3 | เข้าได้ทั้ง VS Code, JupyterLab และ SSH |
| **LAB 5** | ตรวจเครื่องมือ และใช้ MLflow | 5.1–5.3 | MLflow แสดง run ชื่อ `first-run` ที่เราบันทึกเอง |

---

## LAB 1 · ติดตั้ง Docker Desktop บน Windows

เริ่มจากดาวน์โหลดและติดตั้ง Docker Desktop บนเครื่องของผู้เรียนก่อนสร้าง container หากติดตั้งไว้แล้ว ให้ตรวจสถานะพร้อมใช้งานตามLAB 1.4 ผู้ใช้ macOS ดาวน์โหลดจากเว็บไซต์เดียวกันและทำตาม[คู่มือติดตั้งสำหรับ Mac](https://docs.docker.com/desktop/setup/install/mac-install/) แล้วข้ามไปLAB 1.4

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

**3) เปิด PowerShell แล้วตรวจด้วยคำสั่ง** ทำตามลำดับในภาพเคลื่อนไหว

![ภาพเคลื่อนไหว คลิกช่อง Search ของ Windows พิมพ์ PowerShell กด Enter แล้วในหน้าต่าง PowerShell พิมพ์ docker --version และ docker info พร้อมผลของแต่ละคำสั่ง](assets/01-powershell-docker-check.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของหน้าต่าง PowerShell ที่รันคำสั่งจริงบนเครื่องตัวอย่าง แถบคำอธิบายและวงสีแดงเพิ่มเข้าไปภายหลัง ข้อความ prompt ตั้งเป็น `PS C:\Users\student>` เพื่อไม่ให้เห็นชื่อผู้ใช้ของเครื่อง สองขั้นแรก (ช่อง Search และผลการค้นหา) เป็นภาพประกอบที่จัดวางจากปุ่ม Start และช่อง Search จริงของเครื่อง และเบลอค่า ID ของ Docker Engine ไว้ (ประมาณ 23 วินาที วนซ้ำ)*

| ขั้น | ทำอะไร | ผลที่ต้องเห็น |
|---|---|---|
| 3.1 | คลิกช่อง **Search** บนแถบงานของ Windows (ข้างปุ่ม Start) | เคอร์เซอร์กะพริบในช่องค้นหา |
| 3.2 | พิมพ์คำว่า `PowerShell` แล้วกด **Enter** | หน้าต่าง **Windows PowerShell** เปิดขึ้นมา มีเครื่องหมาย `>` รอรับคำสั่ง |
| 3.3 | พิมพ์ `docker --version` แล้วกด Enter | `Docker version 29.x.x, build ...` |
| 3.4 | พิมพ์ `docker info` แล้วกด Enter | ผลยาวหลายบรรทัด ส่วนท้ายมี `Operating System: Docker Desktop`, `CPUs` และ `Total Memory` |

```powershell
docker --version
docker info
```

- `docker --version` ตรวจว่ามีโปรแกรม Docker ในเครื่องแล้ว เลขเวอร์ชันของแต่ละเครื่องอาจต่างกัน
- `docker info` ตรวจว่าคำสั่ง `docker` ติดต่อ Docker Engine ได้ ถ้าเห็นข้อมูลของ Server ตามกรอบแดงในภาพ แปลว่าพร้อมใช้งาน

![หน้าต่าง PowerShell หลังรัน docker info ส่วนท้ายของผลแสดง Operating System: Docker Desktop, OSType, Architecture, CPUs และ Total Memory](assets/01-powershell-docker-info.png)

*ภาพจริงของขั้น 3.4 กรอบแดงคือบรรทัดที่ใช้ยืนยันว่า Docker Engine พร้อมใช้งาน ตัวเลข CPUs และ Total Memory จะต่างกันตามเครื่อง และเบลอค่า ID ไว้*

หาก `docker info` ขึ้นข้อผิดพลาดว่าติดต่อ daemon ไม่ได้ (เช่น *error during connect* หรือ *Cannot connect to the Docker daemon*) แปลว่า engine ยังไม่พร้อม ให้รอจน Docker Desktop ขึ้น **Engine running** แล้วรันคำสั่งอีกครั้ง

## LAB 2 · เตรียม VS Code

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

ติดตั้งเสร็จแล้ว ที่แถบด้านซ้ายจะมี **ไอคอนรูปกล่อง (Containers)** เพิ่มขึ้นมา คลิกไอคอนนี้ แถบด้านข้างจะแสดงหัวข้อ **Containers**, **Images**, **Registries** และ **Networks** แปลว่า VS Code มองเห็น Docker บนเครื่องแล้ว แถบนี้ใช้ **Attach Visual Studio Code** เข้า container ในLAB 4.1 ถ้ายังไม่เคยสร้าง container หัวข้อ Containers จะยังว่าง ซึ่งถือว่าปกติ

ภาพเคลื่อนไหวด้านล่างแสดงทั้งขั้นตอน ตั้งแต่เปิด Extensions จนแถบ Containers ขึ้นมา:

![ภาพเคลื่อนไหวจริง ติดตั้ง Dev Containers และ Container Tools แล้วคลิกไอคอนรูปกล่องจนแถบ Containers ขึ้นมา](assets/02-vscode-dev-containers-install.gif)

*อัดจากหน้าจอจริงด้วย VS Code โปรไฟล์ใหม่ที่ยังไม่มีส่วนขยาย (ประมาณ 46 วินาที วนซ้ำ) ช่วงรอหลังติดตั้งเร่งความเร็ว และครอปเฉพาะหน้าต่าง VS Code*

![แถบ Containers ของ Container Tools หลังติดตั้งเสร็จ](assets/02-container-tools-panel.png)

*ผลที่ต้องได้: ไอคอนรูปกล่องที่แถบซ้าย (กรอบแดงเล็ก) และแถบ Containers ที่เปิดขึ้นมา (กรอบแดงใหญ่) ในภาพและภาพเคลื่อนไหวลบรายการใต้ Images ของเครื่องตัวอย่างออก เพื่อให้เหมือนเครื่องที่เพิ่งติดตั้ง ถ้าเครื่องผู้เรียนเคย pull image ไว้แล้ว จะเห็นรายการ image ในหัวข้อนี้*

## LAB 3 · สร้าง container `devtools` ด้วยคำสั่ง Docker

LAB นี้พิมพ์คำสั่งใน **PowerShell** (Windows) หรือ **Terminal** (macOS, Linux) บนเครื่องของเรา ก่อนเริ่ม Docker Desktop ต้องขึ้น **Engine running** ตามLAB 1.4 ให้พิมพ์ทีละคำสั่งและอ่านผลก่อนไปคำสั่งถัดไป

### 3.1 ดึง image ของวิชา และตรวจว่ามาแล้ว

เปิด PowerShell แบบเดียวกับ LAB 1.4 แล้วพิมพ์ทีละคำสั่ง

![ภาพเคลื่อนไหว ใน PowerShell พิมพ์ docker pull tuchsanai/devtools:2569_2 จนขึ้น Status: Downloaded newer image แล้วพิมพ์ docker images tuchsanai/devtools เห็นแถวของ image](assets/03-docker-pull.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของหน้าต่าง PowerShell ที่รันคำสั่งจริงบนเครื่องตัวอย่าง แถบคำอธิบายและวงสีแดงเพิ่มเข้าไปภายหลัง ข้อความ prompt ตั้งเป็น `PS C:\Users\student>` เพื่อไม่ให้เห็นชื่อผู้ใช้ของเครื่อง (ประมาณ 19 วินาที วนซ้ำ)*

**ขั้นที่ 1 ดึง image** จาก Docker Hub มาเก็บไว้ในเครื่อง

```powershell
docker pull tuchsanai/devtools:2569_2
```

Docker ดึง image ทีละชั้น ครั้งแรกใช้เวลาหลายนาทีตามความเร็ว internet เมื่อเสร็จจะขึ้นบรรทัด `Status: Downloaded newer image for tuchsanai/devtools:2569_2` (ถ้าเคยดึงมาแล้วจะขึ้น `Image is up to date` แทน)

**ขั้นที่ 2 ตรวจว่า image มาแล้ว**

```powershell
docker images tuchsanai/devtools
```

ต้องเห็นหนึ่งแถวที่ขึ้นต้นด้วย `tuchsanai/devtools:2569_2`

![หน้าต่าง PowerShell หลังรัน docker pull และ docker images กรอบแดงหมายเลข 1 คือบรรทัด Status: Downloaded newer image กรอบแดงหมายเลข 2 คือแถวของ image tuchsanai/devtools:2569_2](assets/03-docker-pull-result.png)

*ภาพจริงของผลทั้งสองคำสั่ง หมายเลข 1 คือบรรทัดที่บอกว่าดึงเสร็จ หมายเลข 2 คือแถวที่ยืนยันว่า image อยู่ในเครื่องแล้ว ค่า DISK USAGE อาจต่างกันเล็กน้อยตามเครื่อง*

### 3.2 สร้างและรัน container

พิมพ์คำสั่งด้านล่างใน PowerShell คำสั่งเป็นบรรทัดเดียว คัดลอกไปวางได้

```powershell
docker run -dit --name devtools --hostname devtools --privileged -p 2222:22 -p 8885:8888 -p 5001:5000 tuchsanai/devtools:2569_2
```

![ภาพเคลื่อนไหว ใน PowerShell พิมพ์คำสั่ง docker run ทั้งบรรทัด แล้ว Docker ตอบกลับเป็นรหัสยาวของ container](assets/03-docker-run.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของหน้าต่าง PowerShell ที่รันคำสั่งจริงบนเครื่องตัวอย่าง แถบคำอธิบายและวงสีแดงเพิ่มเข้าไปภายหลัง ข้อความ prompt ตั้งเป็น `PS C:\Users\student>` เพื่อไม่ให้เห็นชื่อผู้ใช้ของเครื่อง (ประมาณ 14 วินาที วนซ้ำ)*

Docker ตอบกลับเป็น **รหัสยาวหนึ่งบรรทัด** แปลว่าสร้าง container สำเร็จและเริ่มทำงานแล้ว รหัสของแต่ละเครื่องไม่เหมือนกัน

![หน้าต่าง PowerShell หลังรัน docker run หมายเลข 1 คือคำสั่ง หมายเลข 2 คือรหัสของ container ที่ Docker ตอบกลับ](assets/03-docker-run-result.png)

| ส่วนของคำสั่ง | ความหมาย |
|---|---|
| `-dit` | รันอยู่เบื้องหลัง และมี terminal ให้เข้าไปใช้ได้ |
| `--name devtools` | ตั้งชื่อ container ชื่อนี้ใช้ในทุกคำสั่งถัดไป |
| `--hostname devtools` | ตั้งชื่อเครื่องข้างใน prompt จึงขึ้นเป็น `root@devtools` |
| `--privileged` | จำเป็นสำหรับรัน Docker ซ้อนใน container |
| `-p <เครื่องเรา>:<container>` | เปิด port จาก container ออกมาที่เครื่องของเรา (ดูตารางถัดไป) |
| `tuchsanai/devtools:2569_2` | image ที่ใช้สร้าง |

บทนี้เปิด port เท่าที่จำเป็น 3 ตัว คือบริการที่ใช้จริงในสัปดาห์นี้

| บริการ | port บนเครื่องเรา | port ใน container | ใช้เมื่อ |
|---|---|---|---|
| SSH | 2222 | 22 | LAB 4.3 |
| JupyterLab | 8885 | 8888 | LAB 4.2 |
| MLflow UI | **5001** | 5000 | LAB 5.2 |

**ทำไม MLflow ใช้ port 5001 บนเครื่องเรา** port 5000 บน macOS ถูก AirPlay Receiver ใช้อยู่ วิชานี้จึงเปิด MLflow ออกมาที่ port `5001` เหมือนกันทุกเครื่อง เลขฝั่งขวา (`5000`) คือ port ภายใน container

**ถ้า port ชน** Docker จะแจ้ง `port is already allocated` ให้ลบ container ที่สร้างไม่สำเร็จด้วย `docker rm -f devtools` แล้วรันคำสั่งเดิมโดยเปลี่ยนเลข **ฝั่งซ้าย** ของ port ที่ชน เช่น `-p 2223:22` เลขฝั่งขวาห้ามเปลี่ยน

**ข้อควรรู้** ไฟล์ที่สร้างใน container อยู่ได้ตราบที่ยังไม่ลบ container การ `docker stop` แล้ว `docker start` ไม่ทำให้ไฟล์หาย แต่ `docker rm` ลบไฟล์ข้างในไปด้วย การเก็บงานไว้นอก container ด้วย volume จะสอนในบทถัดไป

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

## LAB 4 · เข้าไปทำงานใน container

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

`8885` คือ port บนเครื่องของเราที่ต่อไปยัง port `8888` ของ JupyterLab ใน container ตามที่กำหนดไว้ในLAB 3.2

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
5. เมื่อ prompt เปลี่ยนเป็น `root@devtools` แปลว่าเข้า container แล้ว ในภาพเคลื่อนไหวพิมพ์คำสั่ง `--version` ต่ออีก 5 คำสั่งเพื่อให้เห็นว่าพิมพ์คำสั่งได้เหมือน Terminal ทั่วไป พิมพ์ `exit` เมื่อต้องการออก

วิธีนี้เป็นวิธีเดียวกับที่ใช้เข้า Linux server จริงและเครื่อง GPU ที่เช่า ต่างกันเพียงชื่อเครื่องและ port การเข้าด้วย key แทนรหัสผ่าน และการคัดลอกไฟล์ด้วย `scp` อยู่ใน [readme ของ 00_Devtool_Container](00_Devtool_Container/readme.md) ขั้นที่ 3–4

**ถ้าเคยสร้าง `devtools` มาก่อนแล้วสร้างใหม่** ssh จะแจ้ง `REMOTE HOST IDENTIFICATION HAS CHANGED` เพราะ container ใหม่มีตัวตนใหม่ ให้ลบข้อมูลเก่าด้วย `ssh-keygen -R "[localhost]:2222"` แล้วเชื่อมต่ออีกครั้ง

## LAB 5 · ตรวจเครื่องมือ และใช้ MLflow

LAB นี้ทำในเบราว์เซอร์ทั้งหมด พิมพ์คำสั่งใน **Terminal ของ JupyterLab** ซึ่งทำงานอยู่ใน container

### 5.1 ตรวจเครื่องมือใน Terminal ของ JupyterLab

![ภาพเคลื่อนไหว ใน JupyterLab คลิก Terminal แล้วพิมพ์ python --version, node -v, git --version, docker --version และ mlflow --version พร้อมคำตอบของแต่ละคำสั่ง](assets/05-tools-check.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ JupyterLab ใน Google Chrome บนเครื่องตัวอย่าง แถบคำอธิบาย วงสีแดง และตัวชี้เมาส์เพิ่มเข้าไปภายหลัง ช่วงที่พิมพ์คำสั่งเป็นภาพขยายเฉพาะส่วน Terminal (ประมาณ 30 วินาที วนซ้ำ)*

**ขั้นที่ 1** เปิด JupyterLab ที่ `localhost:8885/lab` แล้วคลิก **Terminal** ในกลุ่ม **Other** ของหน้า Launcher

**ขั้นที่ 2** เมื่อ Terminal ขึ้นมา สังเกต prompt ต้องขึ้นต้นด้วย `root@devtools` แปลว่าคำสั่งที่พิมพ์ทำงานใน container

**ขั้นที่ 3** พิมพ์ทีละคำสั่ง กด Enter แล้วเทียบคำตอบกับตาราง

```bash
python --version
node -v
git --version
docker --version
mlflow --version
```

| คำสั่ง | คำตอบที่ต้องได้ | ใช้ทำอะไรในวิชานี้ |
|---|---|---|
| `python --version` | `Python 3.12.3` | เตรียมข้อมูลและเทรนโมเดล |
| `node -v` | `v22.23.5` | รันเว็บ frontend |
| `git --version` | `git version 2.56.1` | ควบคุมเวอร์ชันของโค้ด |
| `docker --version` | `Docker version 29.10.1, build c48360f` | ห่อโมเดลเป็น image |
| `mlflow --version` | `mlflow, version 3.18.0` | บันทึกการทดลองและขึ้นทะเบียนโมเดล |

ผลนี้ได้จาก image `tuchsanai/devtools:2569_2` ที่ทดสอบเมื่อ 8 ธันวาคม 2026 ผู้เรียนทุกคนควรได้คำตอบตรงกันทุกบรรทัด เพราะใช้ image เดียวกัน

ถ้าคำสั่งใดขึ้น `command not found` แปลว่า container ถูกสร้างจาก image รุ่นก่อน (`2569_1`) ให้กลับไปดึง image `2569_2` แล้วสร้าง container ใหม่ตาม LAB 3

### 5.2 เปิด MLflow server และหน้าเว็บ

**ขั้นที่ 1 เปิด server ใน container** ใช้ Terminal ของ JupyterLab ที่เปิดไว้ใน LAB 5.1 (หรือเปิดใหม่: หน้า Launcher → **Terminal**) แล้วพิมพ์ทีละคำสั่ง

![ภาพเคลื่อนไหว ใน JupyterLab คลิก Terminal แล้วพิมพ์ mkdir และ cd เข้า /workspace/mlflow-server จากนั้นพิมพ์ mlflow server --host 0.0.0.0 --port 5000 จนขึ้นบรรทัด Uvicorn running on http://0.0.0.0:5000](assets/05-mlflow-server-start.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ JupyterLab ใน Google Chrome บนเครื่องตัวอย่าง แถบคำอธิบาย วงสีแดง และตัวชี้เมาส์เพิ่มเข้าไปภายหลัง (ประมาณ 24 วินาที วนซ้ำ)*

```bash
mkdir -p /workspace/mlflow-server
cd /workspace/mlflow-server
mlflow server --host 0.0.0.0 --port 5000
```

| คำสั่ง | ทำอะไร |
|---|---|
| `mkdir -p /workspace/mlflow-server` | สร้างโฟลเดอร์เก็บข้อมูลของ MLflow |
| `cd /workspace/mlflow-server` | เข้าไปในโฟลเดอร์นั้น MLflow จะสร้างไฟล์ `mlflow.db` ไว้ที่นี่ |
| `mlflow server --host 0.0.0.0 --port 5000` | เปิด MLflow server |

รอจนขึ้นบรรทัดที่มี `Uvicorn running on http://0.0.0.0:5000` แปลว่า server พร้อมแล้ว ให้ปล่อยแท็บ Terminal นี้ไว้ ห้ามปิด

**ขั้นที่ 2 เปิดหน้าเว็บจากเครื่องของเรา** เปิด Google Chrome แล้วพิมพ์ `localhost:5001` ในแถบที่อยู่

![ภาพเคลื่อนไหว เปิด Google Chrome พิมพ์ localhost:5001 หน้า Welcome to MLflow ขึ้นมา แล้วคลิก Model training](assets/05-mlflow-open.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของเครื่องตัวอย่าง แถบคำอธิบายด้านล่าง วงสีแดง และตัวชี้เมาส์เพิ่มเข้าไปภายหลัง เฟรมแรกที่เป็นไอคอนบนเดสก์ท็อป และตัวอักษรที่กำลังพิมพ์ในแถบที่อยู่ เป็นภาพที่จัดวางขึ้นใหม่เพื่อไม่ให้เห็นไฟล์ส่วนตัวบนเครื่อง* *(ประมาณ 16 วินาที วนซ้ำ)*

1. เปิด **Google Chrome** แล้วพิมพ์ `localhost:5001` ในแถบที่อยู่ กด Enter
2. หน้า **Welcome to MLflow** ขึ้นมา แปลว่าเบราว์เซอร์บนเครื่องเราต่อถึง server ใน container แล้ว
3. คลิก **Model training** ที่มุมซ้ายบน (MLflow เปิดมาที่โหมด GenAI ก่อน) เมนูด้านซ้ายจะเปลี่ยนเป็น **Experiments** และ **Model registry**

จุดที่ต้องเข้าใจ 4 ข้อ

- **เลข port สองตัวไม่เท่ากัน** ใน container server ฟังที่ port `5000` แต่คำสั่ง `docker run` ในLAB 3.2 เปิดออกมาที่ port `5001` ของเครื่องเรา เบราว์เซอร์บนเครื่องเราจึงใช้ `localhost:5001` ส่วนโค้ดที่รันใน container (LAB 5.3) ใช้ `localhost:5000`
- **`--host 0.0.0.0`** ทำให้ server รับการเชื่อมต่อจากนอก container ถ้าไม่ใส่ server จะรับเฉพาะจากใน container และเบราว์เซอร์บนเครื่องของเราจะเปิดไม่ได้
- **Terminal นี้ถูก server ใช้อยู่** ให้ปล่อยไว้ แล้วเปิด Terminal ใหม่ด้วยปุ่ม **+** สำหรับคำสั่งถัดไป กด `Ctrl+C` เมื่อต้องการหยุด server
- **server ไม่เริ่มเองหลัง restart container** ต้องสั่งคำสั่งชุดนี้ใหม่ทุกครั้ง ส่วนข้อมูลการทดลองเดิมยังอยู่ใน `/workspace/mlflow-server`

ห้ามตั้งชื่อโฟลเดอร์หรือไฟล์ของตัวเองว่า `mlflow` หรือ `mlflow.py` เพราะ Python จะ import โฟลเดอร์หรือไฟล์นั้นแทนไลบรารีจริง แล้วขึ้น `AttributeError: module 'mlflow' has no attribute ...`

### 5.3 บันทึกการทดลองครั้งแรกผ่าน JupyterLab

ขั้นนี้ทำทั้งหมดในเบราว์เซอร์: เขียนโค้ดและรันใน **JupyterLab** แล้วเปิด **MLflow** อีกแท็บเพื่อดูผล ก่อนเริ่ม MLflow server ต้องเปิดอยู่ตาม LAB 5.2

![ภาพเคลื่อนไหวทั้งขั้นตอน เปิด JupyterLab เข้าโฟลเดอร์ workspace สร้างโฟลเดอร์ week01 สร้างไฟล์ hello_mlflow.py พิมพ์โค้ด รันใน Terminal แล้วเปิด MLflow ที่ localhost:5001 ดู run ชื่อ first-run](assets/05-mlflow-jupyter-pipeline.gif)

*ภาพเคลื่อนไหวประกอบจากภาพหน้าจอจริงของ Google Chrome บนเครื่องตัวอย่าง ตั้งแต่ต้นจนจบ แถบคำอธิบาย วงสีแดง และตัวชี้เมาส์เพิ่มเข้าไปภายหลัง (ประมาณ 50 วินาที วนซ้ำ) หมายเลขในแถบคำอธิบายตรงกับขั้นด้านล่าง*

**ขั้นที่ 1 เปิด JupyterLab** เปิดเบราว์เซอร์ไปที่ `localhost:8885/lab` แล้วดับเบิลคลิกโฟลเดอร์ **workspace** ในแถบไฟล์ด้านซ้าย

**ขั้นที่ 2 สร้างโฟลเดอร์ของสัปดาห์นี้** กดปุ่ม **New Folder** (รูปโฟลเดอร์มีเครื่องหมาย +) ตั้งชื่อว่า `week01` กด Enter แล้วดับเบิลคลิกเข้าไปในโฟลเดอร์

**ขั้นที่ 3 สร้างไฟล์ Python** ที่หน้า Launcher คลิก **Python File** ในกลุ่ม Other จะได้ไฟล์ชื่อ `untitled.py`

**ขั้นที่ 4 เปลี่ยนชื่อไฟล์** คลิกขวาที่ `untitled.py` เลือก **Rename** แล้วพิมพ์ `hello_mlflow.py` กด Enter

**ขั้นที่ 5 พิมพ์โค้ด** พิมพ์โค้ดด้านล่างลงในไฟล์ แล้วกด `Ctrl+S` เพื่อบันทึก

```python
import mlflow

mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("week01-hello")

with mlflow.start_run(run_name="first-run"):
    mlflow.log_param("learning_rate", 0.01)
    mlflow.log_metric("accuracy", 0.95)

print("logged to MLflow")
```

| บรรทัด | ทำอะไร |
|---|---|
| `set_tracking_uri` | บอกว่า MLflow server อยู่ที่ไหน โค้ดนี้รันใน container จึงใช้ port `5000` |
| `set_experiment` | ตั้งชื่อกลุ่มของการทดลอง |
| `start_run` | เปิดการทดลองหนึ่งครั้ง |
| `log_param`, `log_metric` | บันทึกค่าที่ตั้งไว้ และค่าที่วัดได้ |

**ขั้นที่ 6 รันไฟล์ใน Terminal ของ JupyterLab** กดปุ่ม **+** สีน้ำเงินเพื่อเปิด Launcher คลิก **Terminal** แล้วพิมพ์ทีละคำสั่ง

```bash
cd /workspace/week01
python hello_mlflow.py
```

บรรทัดสุดท้ายต้องขึ้น `logged to MLflow`

**ขั้นที่ 7 ตรวจผลใน MLflow** เปิดแท็บใหม่ของเบราว์เซอร์ไปที่ `localhost:5001` แล้วคลิกตามลำดับ **Model training** → experiment **week01-hello** → run **first-run** หน้า Overview ต้องแสดงค่าตรงกับที่โค้ดบันทึก

![หน้า MLflow ของ run ชื่อ first-run ใน Google Chrome ที่ localhost:5001 แสดง Metrics accuracy 0.95 และ Parameters learning_rate 0.01](assets/05-mlflow-first-run.png)

*ภาพจริงของขั้นที่ 7 กรอบแดงคือค่าที่ต้องตรวจ: `accuracy` = 0.95 และ `learning_rate` = 0.01 ส่วนเวลาและ Run ID ของผู้เรียนจะต่างจากในภาพ*

ตัวเลขในตัวอย่างนี้พิมพ์ใส่เองเพื่อทดสอบการเชื่อมต่อ ใน LAB ถัดไปตัวเลขเหล่านี้จะมาจากการเทรนโมเดลจริง สิ่งที่ได้จากขั้นนี้คือวงจรที่ใช้ตลอดวิชา: โค้ดส่งผลไปที่ MLflow server แล้วเราเปิดดูและเปรียบเทียบจากหน้าเว็บ

**ถ้าไม่ได้ผลตามนี้**

| อาการ | สาเหตุและวิธีแก้ |
|---|---|
| `python: can't open file 'hello_mlflow.py'` | ยังไม่ได้ `cd /workspace/week01` หรือยังไม่ได้เปลี่ยนชื่อไฟล์ |
| `ConnectionError` หรือรอนานแล้วไม่จบ | MLflow server ยังไม่ได้เปิด กลับไปทำ LAB 5.2 |
| `AttributeError: module 'mlflow' has no attribute ...` | ตั้งชื่อไฟล์หรือโฟลเดอร์ว่า `mlflow` ให้เปลี่ยนชื่อ |
| เปิด `localhost:5001` ไม่ได้ | MLflow server ถูกปิด หรือสั่งโดยไม่มี `--host 0.0.0.0` |

---

## คำสั่งที่ใช้บ่อย

พิมพ์บนเครื่องของเรา (PowerShell หรือ Terminal)

| คำสั่ง | ผล |
|---|---|
| `docker ps -a --filter name=devtools` | ดูสถานะ รวมถึงตอนที่หยุดอยู่ |
| `docker stop devtools` | หยุด container งานและแพ็กเกจที่ติดตั้งไว้ยังอยู่ |
| `docker start devtools` | เปิด container ตัวเดิมกลับมาใช้ต่อ |
| `docker logs devtools` | ดู log ตอนเริ่มทำงาน |
| `docker exec -it devtools bash` | เข้า shell โดยไม่ผ่าน SSH |

หลังเปิดเครื่องใหม่ ให้เปิด Docker Desktop รอจนขึ้น **Engine running** แล้วใช้ `docker start devtools` ไม่ต้อง `docker run` ซ้ำ เพราะ `docker run` สร้าง container ใหม่ และจะแจ้งว่าชื่อ `devtools` ถูกใช้แล้ว จากนั้นเปิด MLflow server ใหม่ตาม LAB 5.2 ถ้าจะใช้ MLflow

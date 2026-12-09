"""สร้างสคริปต์ Playwright สำหรับพิมพ์คำสั่งของ LAB ใน Terminal ของ JupyterLab ทีละบรรทัดและถ่ายภาพทุกจังหวะ
แล้วสร้าง spec ให้ annotate.py รวมเป็น GIF พร้อมแถบคำแนะนำ

  python term_segments.py js   <segment> <out.js>     เขียนสคริปต์ Playwright ของ segment
  python term_segments.py spec <frames_dir> <out_dir> <spec.json>

แต่ละคำสั่ง = (คำสั่ง, เวลารอผล ms, คำแนะนำ, มีผลลัพธ์ให้อ่านหรือไม่)
"""
import json
import os
import sys

CD = "cd /workspace/complaint-urgency"
SEGMENTS = {
    "lab1-e-git-config": {
        "cwd": "cd /workspace",
        "cmds": [
            ('git config --global user.name "Somchai Student"', 700, "ตั้งชื่อผู้ commit (ใช้ชื่อของตัวเอง)", False),
            ('git config --global user.email "student@example.com"', 700, "ตั้งอีเมล ควรตรงกับบัญชี GitHub", False),
            ("git config --global init.defaultBranch main", 700, "ให้ branch หลักชื่อ <code>main</code>", False),
            ('git config --global credential.helper "cache --timeout=14400"', 700, "ให้ Git จำ token ไว้ในหน่วยความจำ 4 ชั่วโมง", False),
            ("git config --global --list", 1200, "ตรวจค่าที่ตั้ง ต้องเห็นครบ 4 บรรทัด", True),
        ],
    },
    "lab1-f-check-clone": {
        "cwd": "cd /workspace",
        "cmds": [
            ("cd /workspace/complaint-urgency", 700, "เข้าโฟลเดอร์ที่ clone มา", False),
            ("git status", 1300, "ต้องขึ้น <code>up to date with 'origin/main'</code>", True),
            ("git log --oneline", 1300, "เห็น commit แรกที่ GitHub สร้างให้", True),
        ],
    },
    "lab2-a-not-reproducible": {
        "cwd": CD,
        "cmds": [
            ("python make_data.py", 2500, "สร้างไฟล์ข้อมูล 2,000 แถว", True),
            ("python train.py", 3500, "เทรนครั้งที่ 1 ดูบรรทัดสุดท้าย", True),
            ("python train.py", 3500, "เทรนครั้งที่ 2 โค้ดเดิม แต่ accuracy ไม่เท่าเดิม", True),
        ],
    },
    "lab2-b-fixed-seed": {
        "cwd": CD,
        "cmds": [
            ("grep -n random_state train.py", 1000, "แก้ <code>train.py</code> ให้มี <code>random_state=42</code> แล้ว", True),
            ("python train.py", 3500, "เทรนครั้งที่ 1 ได้ 0.880", True),
            ("python train.py", 3500, "เทรนครั้งที่ 2 ได้ 0.880 เท่าเดิม", True),
        ],
    },
    "lab2-c-status-add": {
        "cwd": CD,
        "cmds": [
            ("git status", 1300, "ทั้ง 5 ไฟล์ยังเป็น <b>Untracked</b>", True),
            ("git add train.py make_data.py", 800, "เลือกเฉพาะไฟล์โค้ดเข้า staging area", False),
            ("git status", 1300, "2 ไฟล์ย้ายไปอยู่ใต้ <b>Changes to be committed</b>", True),
        ],
    },
    "lab2-d-commit-log": {
        "cwd": CD,
        "cmds": [
            ('git commit -m "Add training script with fixed random_state"', 1500, "สร้าง commit พร้อมข้อความอธิบาย", True),
            ("git log --oneline", 1300, "ประวัติมี 2 commit ล่าสุดอยู่บน", True),
            ("git status", 1300, "<code>ahead by 1 commit</code> = ยังไม่ได้ push", True),
        ],
    },
    "lab3-a-gitignore": {
        "cwd": CD,
        "cmds": [
            (r"printf 'complaints.csv\nmodel.pkl\n__pycache__/\n' > .gitignore", 800, "สร้างไฟล์ <code>.gitignore</code>", False),
            ("cat .gitignore", 1000, "หนึ่งบรรทัดต่อหนึ่งชื่อที่ไม่ต้องติดตาม", True),
            ("git status", 1300, "ไฟล์ข้อมูลและโมเดลหายจากรายการ", True),
            ("git add .gitignore result.txt", 800, "เก็บ <code>.gitignore</code> และผลวัด", False),
            ('git commit -m "Ignore data and model files, track result"', 1500, "commit ที่ 3", True),
        ],
    },
    "lab3-b-status-diff": {
        "cwd": CD,
        "cmds": [
            ("python train.py", 3500, "หลังลบ <code>days_late</code>: ผลไม่ใช่ 0.880", True),
            ("git status", 1300, "<b>modified</b> 2 ไฟล์: ต่างจาก commit ล่าสุด", True),
            ("git diff", 1800, "บรรทัด <code>-</code> คือของเดิม บรรทัด <code>+</code> คือของใหม่", True),
        ],
    },
    "lab3-c-log-compare": {
        "cwd": CD,
        "cmds": [
            ("git add train.py result.txt", 800, "เลือกสองไฟล์ที่เปลี่ยน", False),
            ('git commit -m "Experiment: train without days_late"', 1500, "เก็บการทดลองเป็น commit", True),
            ("git log --oneline", 1300, "ประวัติ 4 commit", True),
            ("git diff HEAD~1 HEAD -- result.txt", 1500, "เทียบผลของสอง commit ล่าสุด", True),
        ],
    },
}

if os.environ.get("SEG_JSON"):  # สัปดาห์อื่นใช้เครื่องมือเดียวกัน โดยส่งรายการคำสั่งเป็นไฟล์ JSON
    SEGMENTS = {k: {"cwd": v["cwd"], "cmds": [tuple(c) for c in v["cmds"]]}
                for k, v in json.load(open(os.environ["SEG_JSON"], encoding="utf-8")).items()}

JS = """async (page) => {{
const D={out!r};const S={seg};
await page.setViewportSize({{width:1180,height:680}});
const front=async()=>{{for(let i=0;i<20;i++){{await page.bringToFront();if(await page.evaluate(()=>document.visibilityState)==='visible')return;await page.waitForTimeout(400);}}}};
const shot=async(n)=>{{await front();await page.screenshot({{path:D+n+'.png',timeout:15000}});}};
await front();
const lv=await page.evaluate(()=>{{const e=document.querySelector('#jp-left-stack');return !!e&&e.offsetWidth>0;}});
if(lv){{await page.locator('.jp-SideBar.jp-mod-left .lm-TabBar-tab.lm-mod-current').first().click();await page.waitForTimeout(700);}}
await page.locator('.jp-Terminal').first().click();await page.waitForTimeout(300);
await page.keyboard.type({cwd!r}+' && clear',{{delay:8}});await page.keyboard.press('Enter');await page.waitForTimeout(900);
let i=0;for(const [cmd,wait,out] of S){{i++;
await page.keyboard.type(cmd,{{delay:38}});await page.waitForTimeout(250);await shot({name!r}+'-'+i+'a');
await page.keyboard.press('Enter');await page.waitForTimeout(wait);await shot({name!r}+'-'+i+'b');}}
return 'ok '+i;}}"""


def make_js(name, out_js, frames_dir):
    s = SEGMENTS[name]
    seg = json.dumps([[c, w, o] for c, w, _, o in s["cmds"]])
    open(out_js, "w", encoding="utf-8").write(JS.format(out=frames_dir.rstrip("/") + "/", seg=seg, cwd=s["cwd"], name=name))


def make_spec(frames_dir, out_dir, spec_path, crop=(0, 0, 1180, 680), dpr=1.0, width=1000):
    gifs = []
    for name, s in SEGMENTS.items():
        frames = []
        for i, (cmd, _, cap, has_out) in enumerate(s["cmds"], 1):
            base = {"crop": list(crop), "dpr": dpr, "boxes": []}
            if has_out:
                frames.append(dict(base, src=f"{name}-{i}a.png", caption=f"พิมพ์ <code>{cmd if len(cmd) < 44 else cmd[:41] + '…'}</code>", sec=1.2))
                frames.append(dict(base, src=f"{name}-{i}b.png", caption=cap, sec=2.8))
            else:
                frames.append(dict(base, src=f"{name}-{i}b.png", caption=cap, sec=2.0))
        gifs.append({"out": name + ".gif", "width": width, "frames": frames})
    json.dump({"src_dir": frames_dir, "out_dir": out_dir, "images": [], "gifs": gifs},
              open(spec_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for g in gifs:
        print(g["out"], f"{sum(f['sec'] for f in g['frames']):.1f}s", len(g["frames"]), "frames")


if __name__ == "__main__":
    if sys.argv[1] == "js":
        make_js(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        make_spec(sys.argv[2], sys.argv[3], sys.argv[4])

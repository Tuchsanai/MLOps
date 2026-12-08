#!/usr/bin/env bash
# สร้าง branch dev ใหม่จาก main โดยเก็บเฉพาะไฟล์ข้อความและโค้ด
# ตัดรูปภาพ .html .pdf และไฟล์ไบนารีอื่นออก เพื่อให้ clone ได้เร็ว
#
# ใช้งาน (รันจากที่ใดก็ได้ใน repo ด้วย Git Bash หรือ shell บน Linux/macOS):
#   bash scripts/make-dev-branch.sh           สร้าง dev ในเครื่อง
#   bash scripts/make-dev-branch.sh --push    สร้างแล้ว push ไปทุก remote
#
# clone เฉพาะ dev:
#   git clone --branch dev --single-branch <url>
#
# สคริปต์ไม่แตะ working tree และไม่สลับ branch
# dev ไม่มีประวัติร่วมกับ main แต่ละครั้งที่รันจะเพิ่ม commit ใหม่ต่อจาก dev เดิม

set -euo pipefail

SRC=main
DST=dev
PUSH=0
EXCLUDE='\.(png|jpe?g|gif|webp|svg|bmp|ico|html?|pdf|woff2?|ttf|otf|docx?|pptx?|xlsx?|zip|mp4|mov)$'

for arg in "$@"; do
  case "$arg" in
    --push) PUSH=1 ;;
    -h|--help) sed -n '2,14p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "ไม่รู้จักตัวเลือก: $arg" >&2; exit 2 ;;
  esac
done

cd "$(git rev-parse --show-toplevel)"
git rev-parse -q --verify "refs/heads/$SRC" >/dev/null || { echo "ไม่พบ branch $SRC" >&2; exit 1; }

# ถ้าในเครื่องยังไม่มี dev ให้ลองดึงจาก remote เพื่อใช้เป็น commit ก่อนหน้า
if ! git rev-parse -q --verify "refs/heads/$DST" >/dev/null; then
  for r in $(git remote); do
    if git fetch -q "$r" "$DST:$DST" 2>/dev/null; then break; fi
  done
fi

export GIT_INDEX_FILE="$(git rev-parse --git-dir)/make-dev-index.tmp"
trap 'rm -f "$GIT_INDEX_FILE"' EXIT
rm -f "$GIT_INDEX_FILE"

git read-tree "$SRC"
total=$(git ls-files | wc -l)
git ls-files -z | { grep -z -i -E "$EXCLUDE" || true; } | xargs -0 -r git rm -q --cached --
kept=$(git ls-files | wc -l)
tree=$(git write-tree)

src_sha=$(git rev-parse --short "$SRC")
parent=$(git rev-parse -q --verify "refs/heads/$DST" || true)

if [ -n "$parent" ] && [ "$(git rev-parse "$parent^{tree}")" = "$tree" ]; then
  echo "$DST ตรงกับ $SRC ($src_sha) อยู่แล้ว ไม่มีอะไรต้องสร้างใหม่"
else
  msg="dev: text and code files only, snapshot of $SRC $src_sha"
  if [ -n "$parent" ]; then
    commit=$(git commit-tree "$tree" -p "$parent" -m "$msg")
  else
    commit=$(git commit-tree "$tree" -m "$msg")
  fi
  git update-ref "refs/heads/$DST" "$commit"
  echo "สร้าง $DST ที่ $(git rev-parse --short "$commit") จาก $SRC $src_sha"
  echo "เก็บ $kept ไฟล์ ตัดออก $((total - kept)) ไฟล์"
fi

if [ "$PUSH" = 1 ]; then
  for r in $(git remote); do
    echo "push $DST -> $r"
    git push "$r" "$DST"
  done
else
  echo "ยังไม่ได้ push ใช้ --push หรือรัน: git push <remote> $DST"
fi

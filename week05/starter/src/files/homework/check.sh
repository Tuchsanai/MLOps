#!/bin/bash
# Checks the homework from a fresh clone, the way a teammate would.   bash ../files/homework/check.sh homework
LAB=/workspace/digit8-lab
work=$(mktemp -d "$LAB/check-XXXX")
passed=0
report() { if [ "$1" = yes ]; then echo "  OK  $2"; passed=$((passed + 1)); else echo "  NO  $2"; fi; }

git clone -q -b "${1:-homework}" dev2:/srv/git/digit8.git "$work" || exit 1
cd "$work" || exit 1
dvc pull -q > /dev/null 2>&1 && good=yes || good=no
report $good "1 a fresh clone gets all the data with dvc pull"
git ls-files | grep -qE '\.(csv|joblib)$' && good=no || good=yes
report $good "2 no data and no model inside Git"
python $LAB/inbox.py 3 > /dev/null
dvc repro > repro3.txt 2>&1 && good=yes || good=no
report $good "3 good data (round 3) passes every stage"
python $LAB/inbox.py 4 > /dev/null
dvc repro train > repro4.txt 2>&1 && good=no || good=yes
report $good "4 broken data (round 4) stops the pipeline"
grep -q "failed to reproduce 'validate'" repro4.txt && good=yes || good=no
report $good "5 it stops at the stage validate"
grep -qE "failed to reproduce" repro4.txt && ! grep -q "Running stage 'train'" repro4.txt && good=yes || good=no
report $good "6 no model is trained from broken data"
echo "passed $passed of 6"
cd "$LAB" && rm -rf "$work"

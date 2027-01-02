#!/bin/bash
# Lost your way, or missed a class? This builds the folder as it is at the START of a LAB (2 to 9).
#   bash /workspace/digit8-lab/files/catchup.sh 5
# Nothing is deleted: your own folders and the ones on dev2 are renamed to old-<time>.
LAB=/workspace/digit8-lab; n=$1; now=$(date +%m%d-%H%M%S)
case "$n" in [2-9]) ;; *) echo "which LAB? a number from 2 to 9"; exit 1;; esac
command -v dvc > /dev/null || { echo "DVC is not installed: do step 1 of LAB 1 first"; exit 1; }
set -e
if [ "$n" -ge 3 ]; then
  ssh -n -o BatchMode=yes dev2 true 2> /dev/null || { echo "dev2 does not answer without a password: do the start of LAB 2 and its step 1 first"; exit 1; }
  ssh -n dev2 "mkdir -p /srv/old-$now; for d in git dvc; do [ -e /srv/\$d ] && mv /srv/\$d /srv/old-$now/; done; true"
fi
cd $LAB; mkdir -p old-$now
for d in min kong auditor broken.csv; do [ -e $d ] && mv $d old-$now/; done
mkdir min; cd min
commit() { git add .; git commit -q -m "$1"; }
send() { dvc push -q; git push -q -u origin main --tags; }

git init -q -b main; dvc init -q; python ../inbox.py 1; dvc add -q raw.csv; commit "Data round 1"                               # LAB 1
if [ "$n" -ge 3 ]; then                                                                                                       # LAB 2
  ssh -n dev2 git init -q --bare -b main /srv/git/digit8.git; git remote add origin dev2:/srv/git/digit8.git
  dvc remote add -q -d storage ssh://dev2/srv/dvc/digit8; commit "Add remote storage"; git tag data-v1; send
fi
[ "$n" -ge 4 ] && (cd ..; git clone -q dev2:/srv/git/digit8.git kong; cd kong; dvc pull -q)                                     # LAB 3
if [ "$n" -ge 5 ]; then                                                                                                       # LAB 4
  python ../inbox.py 2; dvc add -q raw.csv; commit "Data round 2"; git tag data-v2; send; (cd ../kong; git pull -q; dvc pull -q)
fi
if [ "$n" -ge 6 ]; then                                                                                                       # LAB 5
  cp ../files/lab5/* .
  dvc stage add -q -n prepare -d prepare.py -d raw.csv -o train.csv -o test.csv python prepare.py
  dvc stage add -q -n train -d train.py -d train.csv -o model.joblib python train.py
  dvc repro -q; commit "Add pipeline"
fi
if [ "$n" -ge 7 ]; then sed -i '/- train.py/a\    params:\n    - k' dvc.yaml; dvc repro -q; commit "Declare k"; fi               # LAB 6
if [ "$n" -ge 8 ]; then                                                                                                       # LAB 7
  cp ../files/lab7/evaluate_digit8.py evaluate.py; cp ../files/lab7/audit.py .
  dvc stage add -q -n evaluate -d evaluate.py -d test.csv -d model.joblib -M metrics.json python evaluate.py
  dvc repro -q; commit "Model A"; git tag model-a; send
fi
if [ "$n" -ge 9 ]; then python ../inbox.py 3; dvc add -q raw.csv; dvc repro -q; commit "Model B"; git tag model-b; send; fi      # LAB 8
case $n in 3|9) next=$LAB;; *) next=$LAB/min;; esac
echo "ready for LAB $n. Your old folders are in $LAB/old-$now. Next: cd $next"

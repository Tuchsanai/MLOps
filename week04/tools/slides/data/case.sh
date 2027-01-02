# The revert part of the theory on the 9 commits of the opening case, and git tag -n.
# docker run --rm -v <folder with digit-lab.tar.gz and this file>:/x:ro tuchsanai/devtools:2569_2 bash /x/case.sh
cd /root; tar xzf /x/digit-lab.tar.gz; cd digit-lab
printf '[user]\n\tname = Somchai Student\n\temail = student@example.com\n[core]\n\tpager = cat\n\teditor = true\n[advice]\n\tdetachedHead = false\n\tmergeConflict = false\n' > ~/.gitconfig
export PYTHONDONTWRITEBYTECODE=1
at(){ export GIT_AUTHOR_DATE="$1 +0700" GIT_COMMITTER_DATE="$1 +0700"; }
r(){ echo "\$ $*"; eval "$@" 2>&1; }
# the same three commits as story.sh
at 1798500000; echo '10110 Khlong Toei' >> postcodes.txt; git add .; git commit -q -m "Add Khlong Toei"
git tag -a v0.1 -m "Version from Kong" e39464d; git tag -a v1.0 -m "First version"
echo "=== case tag -n"; r git tag; r git tag -n; git tag -d v0.1 v1.0 >/dev/null
at 1798503600; printf 'def clean(X):\n    X = X * (X >= 14)  # keep dark ink only\n    return X / 16\n' > clean.py; git add .; git commit -q -m "Keep dark ink only"
at 1798507200; echo '10400 Phaya Thai' >> postcodes.txt; git add .; git commit -q -m "Add Phaya Thai"
at 1798510800
echo "=== case find"; r git log --oneline -3; r cat clean.py; r python reader.py; r git switch --detach 7b804db; r python reader.py; r git switch --detach f25d8a7; r python reader.py; r git switch main; r git show 7b804db
echo "=== case revert"; r git revert 7b804db; r python reader.py; r git log --oneline -4; r tail -1 postcodes.txt; r cat clean.py; r git status
echo "=== case reapply"; r git revert 9fd20f3; r python reader.py; r git log --oneline -5; r git log --oneline -3; r cat clean.py
git reset -q --hard 7e34082
echo "=== case no-commit"; r git revert --no-commit 7b804db; r git status --short; r git diff --staged; r git log --oneline -1; r cat clean.py; r git show :clean.py; r git status; r git commit; r git log --oneline -2; git reset -q --hard 7e34082
git init -q --bare /root/o.git; git remote add origin /root/o.git; git push -qu origin main; git clone -q -b main /root/o.git /root/kong
echo "=== case push"; r git reset --hard f25d8a7; r python reader.py; r tail -1 postcodes.txt; r git push; r git reset --hard origin/main; r git revert 7b804db; r git push; cd /root/kong; r git pull; r python reader.py; cd /root/digit-lab
git reset -q --hard 7e34082
echo "=== case conflict"; r git log --oneline -5; r git log --oneline -1 5687d52; r cat postcodes.txt; r git revert 5687d52; r cat postcodes.txt; r git status; r git revert --abort; r git status --short; r git log --oneline -1; r cat postcodes.txt
git revert 5687d52 >/dev/null 2>&1; printf '10520 Lat Krabang\n10530 Nong Chok\n10110 Khlong Toei\n10400 Phaya Thai\n' > postcodes.txt
echo "=== case continue"; r cat postcodes.txt; r git add postcodes.txt; r git revert --continue; r git log --oneline -3

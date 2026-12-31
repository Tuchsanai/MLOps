cd /root; tar xzf /x/digit-lab.tar.gz; cd digit-lab
printf '[user]\n\tname = Somchai Student\n\temail = student@example.com\n[core]\n\tpager = cat\n\teditor = true\n[advice]\n\tdetachedHead = false\n' > ~/.gitconfig
export PYTHONDONTWRITEBYTECODE=1 GIT_AUTHOR_DATE="1798500000 +0700" GIT_COMMITTER_DATE="1798500000 +0700"
r(){ echo "\$ $*"; eval "$@" 2>&1; }
echo '10110 Khlong Toei' >> postcodes.txt; git add .; git commit -q -m "Add Khlong Toei"
export GIT_AUTHOR_DATE="1798503600 +0700" GIT_COMMITTER_DATE="1798503600 +0700"
printf 'def clean(X):\n    X = X * (X >= 14)  # keep dark ink only\n    return X / 16\n' > clean.py; git add .; git commit -q -m "Keep dark ink only"
export GIT_AUTHOR_DATE="1798507200 +0700" GIT_COMMITTER_DATE="1798507200 +0700"
echo '10400 Phaya Thai' >> postcodes.txt; git add .; git commit -q -m "Add Phaya Thai"
echo "=== story commit"; r git show --stat 2be8021; r git log --oneline e39464d
echo "=== story history"; r git log --oneline; r 'git log --format="%h  %an  %ad  %s" --date=format:"%d %b %H:%M"'
for n in 8 7 6 5 4 3 2 1 0; do echo "=== story at $((9-n))"; r git switch --detach main~$n; r ls; r python reader.py; done
git switch -q main
echo "=== story each commit"; for n in 8 7 6 5 4 3 2 1 0; do r git show --stat --format=%s main~$n; done
export GIT_AUTHOR_DATE="1798510800 +0700" GIT_COMMITTER_DATE="1798510800 +0700"
echo "=== story switch"; r git switch --detach f25d8a7; r python reader.py; r git log --oneline --all --decorate -4; r git switch main
echo "=== story restore"; r "echo '99999 Test' >> postcodes.txt"; r git status --short; r git restore postcodes.txt; r git status --short; r git log --oneline -1
echo "=== story reset"; r git reset --hard f25d8a7; r python reader.py; r git log --oneline -2; r tail -1 postcodes.txt; r git reset --hard 7e34082
echo "=== story revert"; r git revert 7b804db; r python reader.py; r git log --oneline -4; r tail -1 postcodes.txt
echo "=== story tag"; r 'git tag -a v1.0 -m "First version"'; r git log --oneline --decorate -1

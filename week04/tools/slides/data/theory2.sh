cd /root; tar xzf /x/digit-lab.tar.gz; cd digit-lab
printf '[user]\n\tname = Somchai Student\n\temail = student@example.com\n[core]\n\tpager = cat\n\teditor = true\n[advice]\n\tdetachedHead = false\n' > ~/.gitconfig
export PYTHONDONTWRITEBYTECODE=1 GIT_AUTHOR_DATE="1798500000 +0700" GIT_COMMITTER_DATE="1798500000 +0700"
r(){ echo "\$ $*"; eval "$@" 2>&1; }
fresh(){ git restore --staged . ; git restore .; git switch -q main; git reset -q --hard e39464d; }
echo "=== restore"; r rm postcodes.txt; r git status --short; r git restore postcodes.txt; r cat postcodes.txt
echo "=== restore index"; echo '10110 Khlong Toei' >> postcodes.txt; r git add postcodes.txt; r "echo '99999 Test' >> postcodes.txt"; r git status; r cat postcodes.txt; r git restore postcodes.txt; r cat postcodes.txt; r git status --short; fresh
echo "=== restore staged"; r "echo 'call the post office' > memo.txt"; r git add .; r git status; r git restore --staged memo.txt; r git status; r cat memo.txt; rm memo.txt
echo "=== restore staged tracked"; r "echo '10110 Khlong Toei' >> postcodes.txt"; r git add postcodes.txt; r git restore --staged postcodes.txt; r git status --short; r tail -1 postcodes.txt; fresh
echo "=== restore source"; r git restore --source=HEAD~2 postcodes.txt; r cat postcodes.txt; r cat README.md; r git status; r git log --oneline -3; r git restore postcodes.txt; r cat postcodes.txt; fresh
echo "=== reset vs detach"; r git switch --detach HEAD~1; r git log --oneline --all --decorate -3; r git switch main; r git reset --hard HEAD~1; r git status; r git log --oneline --all --decorate -3; fresh
for m in --soft --mixed --hard; do echo "=== reset $m"; r git reset $m HEAD~1; r git status --short; r cat README.md; r git log --oneline -1; fresh; done
echo "=== reflog"; git reflog expire --expire=now --all; r git reset --hard HEAD~1; r git log --oneline; r git reflog; r git reset --hard e39464d; r git log --oneline -2; fresh
echo "=== revert"; r git log --oneline -3; r git show 5687d52; r git revert 5687d52; r git log --oneline; r cat postcodes.txt; r cat README.md; R=$(git rev-parse --short HEAD)
echo "=== revert the revert"; r git revert $R; r cat postcodes.txt; r git log --oneline -3; fresh
echo "=== pushed"; git init -q --bare /root/origin.git; git remote add origin /root/origin.git; r git push -u origin main; r git reset --hard HEAD~2; r git push; r git reset --hard origin/main; r git revert 5687d52; r git push; git remote remove origin; fresh
echo "=== conflict"; echo '10110 Khlong Toei' >> postcodes.txt; git add .; git commit -q -m "Add Khlong Toei"; r git log --oneline -3; r git revert 5687d52; r git status; r cat postcodes.txt; r git revert --abort; r git status; git revert 5687d52 >/dev/null 2>&1; printf '10520 Lat Krabang\n10530 Nong Chok\n10110 Khlong Toei\n' > postcodes.txt; r git add postcodes.txt; r git revert --continue; r cat postcodes.txt; r git log --oneline -3; fresh
echo "=== tag"; r 'git tag -a v1.0 -m "First version"'; r git log --oneline -2; echo '10110 Khlong Toei' >> postcodes.txt; git add .; r 'git commit -m "Add Khlong Toei"'; r git log --oneline -3; r git tag; r git show v1.0 --stat
echo "=== hotfix"; r git switch -c fix-v1.0 v1.0; r cat postcodes.txt; sed -i 's/# Digit reader/# Postcode reader/' README.md; r git add README.md; r 'git commit -m "Fix README title"'; r 'git tag -a v1.0.1 -m "Fix README title"'; r git log --oneline --graph --all; r git switch main; r cat README.md; r git merge fix-v1.0; r git log --oneline --graph --all; r cat README.md; r tail -1 postcodes.txt; r git tag

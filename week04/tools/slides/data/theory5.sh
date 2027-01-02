# git tag and git stash, pages 23-27: one story that goes on from the revert of commit 8 (case.sh).
# docker run --rm -v <folder with digit-lab.tar.gz and this file>:/x:ro tuchsanai/devtools:2569_2 bash /x/theory5.sh
cd /root; tar xzf /x/digit-lab.tar.gz; cd digit-lab
printf '[user]\n\tname = Somchai Student\n\temail = student@example.com\n[core]\n\tpager = cat\n\teditor = true\n[advice]\n\tdetachedHead = false\n' > ~/.gitconfig
export PYTHONDONTWRITEBYTECODE=1
at(){ export GIT_AUTHOR_DATE="$1 +0700" GIT_COMMITTER_DATE="$1 +0700"; }
r(){ echo "\$ $*"; eval "$@" 2>&1; }
git for-each-ref --format='%(refname:short)' refs/heads | grep -vx main | xargs -r git branch -qD
# commits 7, 8, 9 and R, with the same hashes as in case.sh
at 1798500000; echo '10110 Khlong Toei' >> postcodes.txt; git add .; git commit -q -m "Add Khlong Toei"
at 1798503600; printf 'def clean(X):\n    X = X * (X >= 14)  # keep dark ink only\n    return X / 16\n' > clean.py; git add .; git commit -q -m "Keep dark ink only"
at 1798507200; echo '10400 Phaya Thai' >> postcodes.txt; git add .; git commit -q -m "Add Phaya Thai"
at 1798510800; git revert 7b804db >/dev/null 2>&1
git init -q --bare /root/o.git; git remote add origin /root/o.git; git push -qu origin main
at 1798514400
echo "=== ver tag"; r git log --oneline -5; r git status --short; r python reader.py; r 'git tag -a v1.0 -m "First version"'; r git log --oneline --decorate -1; r 'git tag -a v0.1 -m "Version from Kong" e39464d'; r git tag; r git tag -n; r git log --oneline -1
echo "=== ver compare"; r git log --oneline v0.1..v1.0; r git diff --stat v0.1 v1.0; r git diff v0.1 v1.0
echo "=== ver push"; r git push; r git ls-remote --tags origin; r git push origin v1.0; r git push origin --tags; r git ls-remote --tags origin
at 1798518000; echo '10510 Min Buri' >> postcodes.txt; git add .; git commit -q -m "Add Min Buri"
echo "=== ver stash"; r git log --oneline --decorate -2; r git log --oneline -2; r "echo '10900 Chatuchak' >> postcodes.txt"; r "echo 'call the post office' > memo.txt"; r git status --short; r tail -3 postcodes.txt; r cat memo.txt; r git switch --detach v1.0; r git stash; r git status --short; r tail -2 postcodes.txt; r git stash list; r git stash pop
echo "=== ver stash -u"; r git stash -u; r git status --short; r ls; r git stash list
git stash pop >/dev/null 2>&1; git stash >/dev/null
echo "=== ver drop"; r git stash list; r git stash drop; r git stash list; r git status --short; r tail -2 postcodes.txt; rm memo.txt
echo '10900 Chatuchak' >> postcodes.txt; git stash -q   # put away again, for the last step of ver fix
at 1798521600
echo "=== ver fix"; r git switch -c fix-v1.0 v1.0; r cat README.md; r tail -2 postcodes.txt; r "sed -i 's/Digit reader/Postcode reader/' README.md"; r cat README.md; r git add README.md; r 'git commit -m "Fix README title"'; r 'git tag -a v1.0.1 -m "Fix README title"'; r git tag -n; r git log --oneline --graph --decorate main fix-v1.0 -4; r git switch main; r cat README.md; r git merge fix-v1.0; r cat README.md; r git log --oneline --graph --decorate -5; r tail -1 postcodes.txt; r git stash list; r git stash pop; r git stash list; r git diff; r tail -2 postcodes.txt; r cat README.md; r git log --oneline -1

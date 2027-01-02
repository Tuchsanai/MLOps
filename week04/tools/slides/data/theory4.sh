# git reset, pages 11-14: one use case for each row of the table on page 10, all starting at commit 6.
# docker run --rm -v <folder with digit-lab.tar.gz and this file>:/x:ro tuchsanai/devtools:2569_2 bash /x/theory4.sh
cd /root; tar xzf /x/digit-lab.tar.gz; cd digit-lab
printf '[user]\n\tname = Somchai Student\n\temail = student@example.com\n[core]\n\tpager = cat\n\teditor = true\n[advice]\n\tdetachedHead = false\n' > ~/.gitconfig
export GIT_AUTHOR_DATE="1798500000 +0700" GIT_COMMITTER_DATE="1798500000 +0700"
r(){ echo "\$ $*"; eval "$@" 2>&1; }
git for-each-ref --format='%(refname:short)' refs/heads | grep -vx main | xargs -r git branch -qD
base(){ git reset -q --hard; git clean -fdq; git switch -q main; git reset -q --hard e39464d; }
base
echo "=== back soft"; r git log --oneline -3; r git log --oneline -2; r git show :README.md; r git reset --soft HEAD~1; r git status; r cat README.md; r git show :README.md; r git show HEAD:README.md; r 'git commit -m "Add run command"'; r git log --oneline -2; r git status
base
echo "=== back join"; n=''; for l in '10110 Khlong Toei' '10900 Chatuchak' '10300 Dusit'; do r "echo '$l' >> postcodes.txt"; r git add postcodes.txt; r "git commit -m \"wip$n\""; [ -z "$n" ] && n=' 2' || n=' 3'; done; r git log --oneline -4; r git log --oneline -3; r cat postcodes.txt; r git reset --soft HEAD~3; r git status; r git show :postcodes.txt; r git show HEAD:postcodes.txt; r 'git commit -m "Add three areas"'; r git log --oneline -2
base
echo "=== back split"; r "echo '10400 Phaya Thai' >> postcodes.txt"; r "echo 'Areas: postcodes.txt' >> README.md"; r git add .; r 'git commit -m "Update"'; r git log --oneline -2; r git show --stat --oneline HEAD; r git reset HEAD~1; r git status; for f in README.md postcodes.txt; do r cat $f; r git show :$f; done; r git add postcodes.txt; r 'git commit -m "Add Phaya Thai"'; r git status --short; r git add README.md; r 'git commit -m "Explain areas"'; r git log --oneline -3
base
echo "=== back hard"; r "echo '00000 Temp' >> postcodes.txt"; r git add postcodes.txt; r 'git commit -m "Add temp area"'; r "echo '99999 Test' >> postcodes.txt"; r git log --oneline -3; r git log --oneline -2; r git status --short; r cat postcodes.txt; r git show :postcodes.txt; r git reset --hard e39464d; r git status; r cat postcodes.txt; r git show :postcodes.txt; r git log --oneline -2
base
echo "=== back branch"; r "echo 'Lat Krabang: east' > map.txt"; r git add map.txt; r 'git commit -m "Start area map"'; r git log --oneline -2; r cat map.txt; r git branch area-map; r git branch -v; r git reset --hard HEAD~1; r ls; r git ls-files; r git log --oneline -2; r git log --oneline -2 area-map
base; git branch -qD area-map
git init -q --bare /root/o.git; git remote add origin /root/o.git; git push -qu origin main
echo "=== back github"; r git reset --hard HEAD~1; r git log --oneline -2; r git status; r cat README.md; r git reset --hard origin/main; r git log --oneline -2; r git status; r cat README.md
git branch --unset-upstream; git remote remove origin; base; git reflog expire --expire=now --all; git reset -q --hard 5687d52; git reset -q --hard e39464d
echo "=== back reflog"; r git reset --hard HEAD~1; r git log --oneline -2; r git reflog -2; r git reset --hard e39464d; r git log --oneline -2; r git status; r cat README.md

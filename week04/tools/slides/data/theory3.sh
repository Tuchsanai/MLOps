# Theory that the LABs use and the first two files do not show: reading git status, git diff and git show,
# joining and splitting commits, moving a commit to another branch, and comparing two versions.
# docker run --rm -v <folder with digit-lab.tar.gz and this file>:/x:ro tuchsanai/devtools:2569_2 bash /x/theory3.sh
cd /root; tar xzf /x/digit-lab.tar.gz; cd digit-lab
printf '[user]\n\tname = Somchai Student\n\temail = student@example.com\n[core]\n\tpager = cat\n\teditor = true\n[advice]\n\tdetachedHead = false\n' > ~/.gitconfig
export GIT_AUTHOR_DATE="1798500000 +0700" GIT_COMMITTER_DATE="1798500000 +0700"
r(){ echo "\$ $*"; eval "$@" 2>&1; }
git for-each-ref --format='%(refname:short)' refs/heads | grep -vx main | xargs -r git branch -qD
base(){ git reset -q --hard; git clean -fdq; git switch -q main; git reset -q --hard e39464d; }
# the history of the theory part: add-area leaves main at commit 4
git switch -qc add-area fb272e4; for l in '10110 Khlong Toei' '10900 Chatuchak' '10300 Dusit'; do echo "$l" >> postcodes.txt; git commit -qam "Add ${l#* }"; done
base
echo "=== file versions"; for f in postcodes.txt README.md; do for n in 2 1 0; do r git show HEAD~$n:$f; done; done
echo "=== source file"; r git restore --source=HEAD~2 postcodes.txt; r git status --short; r cat README.md; r cat postcodes.txt; r git log --oneline -1
base
echo "=== source dot"; r cat README.md; r cat postcodes.txt; r git restore --source=HEAD~2 .; r git status --short; r cat README.md; r cat postcodes.txt; r git log --oneline -1
base
echo "=== use file"; r git status; r cat postcodes.txt; r "echo '00000 Temp' >> postcodes.txt"; r "echo '99999 Test' >> postcodes.txt"; r cat postcodes.txt; r git show :postcodes.txt; r git status; r git diff; r git restore postcodes.txt; r git status; r cat postcodes.txt
base
echo "=== use index"; r "echo '10110 Khlong Toei' >> postcodes.txt"; r git add postcodes.txt; r "echo '99999 Test' >> postcodes.txt"; r git status --short; r git diff; r cat postcodes.txt; r git show :postcodes.txt; r git show HEAD:postcodes.txt; r git restore postcodes.txt; r git status --short; r cat postcodes.txt; r git show :postcodes.txt
base
echo "=== use dot"; r git status; r ls; r cat README.md; r cat postcodes.txt; r "echo 'Draft' >> README.md"; r rm postcodes.txt; r ls; r cat README.md; r git status; r git restore .; r git status; r ls; r cat README.md; r cat postcodes.txt
base
echo "=== use staged"; r "echo '10110 Khlong Toei' >> postcodes.txt"; r "echo 'call the post office' > memo.txt"; r git status; r git add .; r git status; r git show :postcodes.txt; r git show :memo.txt; r git restore --staged memo.txt; r git status; r cat postcodes.txt; r cat memo.txt; r git show :postcodes.txt; r git ls-files
base
echo "=== use source"; r git log --oneline -3; r git show --stat --oneline HEAD~1; r git restore --source=HEAD~2 postcodes.txt; r git status; r git log --oneline -3
base
echo "=== join commits"; r git switch add-area; r git log --oneline -4; r git reset --soft HEAD~3; r git status --short; r git diff --staged --stat; r 'git commit -m "Add three areas"'; r git log --oneline -2; r git show --stat --oneline HEAD
base
echo "=== split commit"; r "echo '10400 Phaya Thai' >> postcodes.txt"; r "echo 'Areas: postcodes.txt' >> README.md"; r git add .; r 'git commit -m "Update"'; r git show --stat --oneline HEAD; r git reset HEAD~1; r git status --short; r git add postcodes.txt; r 'git commit -m "Add Phaya Thai"'; r git add README.md; r 'git commit -m "Explain areas"'; r git log --oneline -3
base
echo "=== move commit"; r "echo 'Lat Krabang: east' > map.txt"; r git add map.txt; r 'git commit -m "Start area map"'; r git log --oneline -2; r git branch area-map; r git log --oneline -2; r git reset --hard HEAD~1; r ls; r git log --oneline -2 main; r git log --oneline -2 area-map; r git log --oneline --graph main area-map -3
base
echo "=== compare versions"; r 'git tag -a v0.1 -m "First reader" e2c0658'; r 'git tag -a v1.0 -m "First version" e39464d'; r git log --oneline v0.1..v1.0; r git diff --stat v0.1 v1.0; r git diff v0.1 v1.0

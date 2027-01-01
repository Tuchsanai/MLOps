# The start, the command with its answer, and the end of every form on the pages "รูปแบบของคำสั่ง".
# docker run --rm -v <folder with digit-lab.tar.gz and this file>:/x:ro tuchsanai/devtools:2569_2 bash /x/forms.sh
cd /root; tar xzf /x/digit-lab.tar.gz; cd digit-lab
printf '[user]\n\tname = Somchai Student\n\temail = student@example.com\n[core]\n\tpager = cat\n\teditor = true\n[advice]\n\tdetachedHead = false\n\tmergeConflict = false\n' > ~/.gitconfig
export GIT_AUTHOR_DATE="1798500000 +0700" GIT_COMMITTER_DATE="1798500000 +0700"
r(){ echo "\$ $*"; eval "$@" 2>&1; }
st(){ echo "[$1]"; echo "work: $(git diff -U0 | grep -E '^(\+\+\+|---|[-+][^-+]|diff)' | grep -vE '^(---|\+\+\+)' | sed 's/^diff --git a\/\([^ ]*\).*/<\1>/' | tr '\n' ' ') new: $(git ls-files -o --exclude-standard | tr '\n' ' ') short: $(git status --short | tr '\n' '|')"
 echo "stage: $(git diff --cached -U0 | grep -E '^(diff|[-+][^-+])' | sed 's/^diff --git a\/\([^ ]*\).*/<\1>/' | tr '\n' ' ')"; echo "repo: $(git log --oneline -4 | tr '\n' '|')"
 echo "head: $(git symbolic-ref -q --short HEAD || echo detached) $(git rev-parse --short HEAD); branches: $(git for-each-ref --format='%(refname:short)=%(objectname:short)' refs/heads refs/remotes | tr '\n' ' '); tags: $(for t in $(git tag); do echo -n "$t=$(git rev-parse --short $t^{commit}) "; done)"; echo "stash: $(git stash list | tr '\n' '|')"; }
base(){ git revert --abort 2>/dev/null; git reset -q --hard; git clean -fdq; git switch -q main; git reset -q --hard ${1:-e39464d}; git stash clear; for b in $(git for-each-ref --format='%(refname:short)' refs/heads | grep -vxE 'main|add-area'); do git branch -qD $b; done; git tag | xargs -r git tag -d >/dev/null; }
go(){ echo "=== form $1"; st start; shift; for c in "$@"; do r "$c"; done; st end; }
# the history of the theory part: add-area leaves main at commit 4, commit 7 follows commit 6
git for-each-ref --format='%(refname:short)' refs/heads | grep -vx main | xargs -r git branch -qD
git switch -qc add-area fb272e4; for l in '10110 Khlong Toei' '10900 Chatuchak' '10300 Dusit'; do echo "$l" >> postcodes.txt; git commit -qam "Add ${l#* }"; done; git log --oneline -3; git switch -q main
echo '10110 Khlong Toei' >> postcodes.txt; git commit -qam "Add Khlong Toei"; C7=$(git rev-parse --short HEAD); echo "commit 7 = $C7"; git --version
base; go 'switch 1' 'git switch add-area'
go 'switch 5' 'git switch -'
base; go 'switch 2' 'git switch -c open-days'
base $C7; git tag -a v1.0 -m x e39464d; go 'switch 3' 'git switch -c fix-v1.0 v1.0'
base; go 'switch 4' 'git switch --detach fb272e4'
w(){ echo '10400 Phaya Thai' >> postcodes.txt; echo 'call the post office' > memo.txt; }
base; w; go 'stash 1' 'git stash'
base; w; go 'stash 2' 'git stash -u'
base; echo '10400 Phaya Thai' >> postcodes.txt; git stash -q; go 'stash 3' 'git stash list'
go 'stash 4' 'git stash pop'
base; echo '10400 Phaya Thai' >> postcodes.txt; git stash -q; go 'stash 5' 'git stash drop'
m(){ echo '10110 Khlong Toei' >> postcodes.txt; git add postcodes.txt; echo '99999 Test' >> postcodes.txt; }
base; m; go 'restore 1' 'git restore postcodes.txt'
base; echo '99999 Test' >> postcodes.txt; echo 'Draft' >> README.md; go 'restore 2' 'git restore .'
base; echo 'call the post office' > memo.txt; git add .; go 'restore 3' 'git restore --staged memo.txt'
base; go 'restore 5' 'git restore --source=HEAD~2 postcodes.txt' 'cat postcodes.txt'
base; go 'reset 1' 'git reset --soft HEAD~1'
base; go 'reset 2' 'git reset 5687d52'
base; echo '99999 Test' >> postcodes.txt; go 'reset 3' 'git reset --hard 5687d52'
base; git init -q --bare /root/o.git; git remote add origin /root/o.git; git push -qu origin main; git reset -q --hard HEAD~1; go 'reset 4' 'git reset --hard origin/main'
base; git reflog expire --expire=now --all; git commit -q --amend --no-edit --allow-empty; git reset -q --hard HEAD~1; git reflog expire --expire=now --all; git reset -q --hard e39464d; git reset -q --hard HEAD~1; go 'reset 5' 'git reflog -2'
base; go 'revert 1' 'git revert 5687d52'
go 'revert 2' "git revert $(git rev-parse --short HEAD)"
base; go 'revert 3' 'git revert --no-commit 5687d52'
base $C7; git revert 5687d52 >/dev/null 2>&1; printf '10520 Lat Krabang\n10530 Nong Chok\n10110 Khlong Toei\n' > postcodes.txt; git add postcodes.txt; go 'revert 4' 'git revert --continue'
base $C7; git revert 5687d52 >/dev/null 2>&1; echo "--- conflict file"; cat postcodes.txt; go 'revert 5' 'git revert --abort'
base; go 'tag 2' 'git tag -a v1.0 -m "First version"'
base $C7; go 'tag 3' 'git tag -a v0.1 -m "Version from Kong" e39464d'
git tag -a v1.0 -m "First version"; go 'tag 1' 'git tag'
git push -q origin main; go 'tag 4' 'git push origin v1.0' 'git ls-remote --tags origin'
go 'tag 5' 'git push origin --tags' 'git ls-remote --tags origin'

cd /root; tar xzf /x/digit-lab.tar.gz; cd digit-lab
printf '[user]\n\tname = Somchai Student\n\temail = student@example.com\n[core]\n\tpager = cat\n' > ~/.gitconfig
export PYTHONDONTWRITEBYTECODE=1 GIT_AUTHOR_DATE="1798500000 +0700" GIT_COMMITTER_DATE="1798500000 +0700"
r(){ echo "\$ $*"; eval "$@" 2>&1; }
# add-area leaves main at commit 4 and has three commits of its own
git switch -q -c add-area HEAD~2
for area in 'Khlong Toei:10110' 'Chatuchak:10900' 'Dusit:10300'; do echo "${area#*:} ${area%:*}" >> postcodes.txt; git add .; git commit -q -m "Add ${area%:*}"; done
git switch -q main
echo "=== HEAD"; r git branch; r git log --oneline; r git log --oneline --graph --all
echo "=== switch"; r cat postcodes.txt; r git switch add-area; r git branch; r cat postcodes.txt; r git switch main; r cat postcodes.txt
echo "=== stash"; echo '10400 Phaya Thai' >> postcodes.txt; r git status; r git switch add-area; r git stash; r git status; r git switch add-area; r git switch main; r git stash pop; r tail -1 postcodes.txt; git restore .
echo "=== detach"; r git switch --detach HEAD~2; r git branch; r git log --oneline; r cat README.md; r cat postcodes.txt; r git switch main
echo "=== detach other branch"; r git switch --detach HEAD~2; r git switch --detach add-area~2; r git log --oneline -1; r cat postcodes.txt; r git switch --detach add-area~1; r git log --oneline -1; r cat postcodes.txt; r git log --oneline --graph --all; r git switch main; r cat postcodes.txt
echo "=== commit there"; r git switch --detach HEAD~2; echo 'Open: Mon-Fri' >> README.md; r git add README.md; r 'git commit -m "Add opening days"'; r git log --oneline --graph --all; X=$(git rev-parse --short HEAD); r git switch main; r git log --oneline --all; r git branch keep-days $X; r git log --oneline --graph --all; git branch -q -D keep-days
echo "=== right way"; r git switch --detach HEAD~2; r git switch -c open-days; echo 'Open: Mon-Fri' >> README.md; r git add README.md; r 'git commit -m "Add opening days"'; r git switch main; r git log --oneline --graph --all

# builds /workspace/digit-lab as Kong left it: 6 commits, fixed names and dates, so everybody gets the same hashes
set -e
export GIT_AUTHOR_NAME=Kong GIT_AUTHOR_EMAIL=kong@example.com GIT_COMMITTER_NAME=Kong GIT_COMMITTER_EMAIL=kong@example.com
T=1798423200; c(){ T=$((T+5400)); export GIT_AUTHOR_DATE="$T +0700" GIT_COMMITTER_DATE="$T +0700"; git add .; git commit -q -m "$1"; }
mkdir -p "${1:-/workspace/digit-lab}"; cd "${1:-/workspace/digit-lab}"; git init -q -b main
cat > reader.py <<'PY'
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

from clean import clean

X, y = load_digits(return_X_y=True)
X = clean(X)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y)
model = SVC().fit(X_train, y_train)

print("Wrong:", (model.predict(X_test) != y_test).sum(), "of", len(y_test), "digits")
PY
echo '__pycache__/' > .gitignore; printf 'def clean(X):\n    return X\n' > clean.py; c "Add digit reader"
printf '10520 Lat Krabang\n10530 Nong Chok\n' > postcodes.txt
cat > reader.py <<'PY'
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

from clean import clean

LETTER = [11, 10, 25, 1241, 55]  # five digits from one envelope

X, y = load_digits(return_X_y=True)
X = clean(X)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y)
model = SVC().fit(X_train, y_train)

code = "".join(str(d) for d in model.predict(X[LETTER]))
areas = dict(line.split(maxsplit=1) for line in open("postcodes.txt"))
print("Letter:", code, areas.get(code, "unknown").strip())
print("Wrong:", (model.predict(X_test) != y_test).sum(), "of", len(y_test), "digits")
PY
c "Read postcode from a letter"
printf 'def clean(X):\n    return X / 16\n' > clean.py; c "Scale pixels to 0-1"
echo '# Digit reader' > README.md; c "Add README"
echo '10500 Bang Rak' >> postcodes.txt; c "Add Bang Rak"
echo 'Run: python reader.py' >> README.md; c "Explain how to run"

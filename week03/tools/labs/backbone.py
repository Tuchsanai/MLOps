"""The commits every LAB must end with. run_lab.py uses this to prepare the starting point of a LAB
and to check that the commands written in the guide really lead to the same commits.
Dates are fixed, so a commit always gets the same hash no matter who runs the guide."""

LOAD = '''cat > load_data.py <<'EOF'
from sklearn.datasets import load_wine

X, y = load_wine(return_X_y=True)
print("Rows:", len(X), " Features:", X.shape[1])
EOF'''
TRAIN = '''cat > train.py <<'EOF'
import json
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

k = json.load(open("params.json"))["k"]
X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y)

model = KNeighborsClassifier(n_neighbors=k)
model.fit(X_train, y_train)
print(f"k={k} Accuracy: {model.score(X_test, y_test):.3f}")
EOF'''
SCALED = TRAIN.replace('import KNeighborsClassifier\n', 'import KNeighborsClassifier\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\n').replace(
    'model = KNeighborsClassifier(n_neighbors=k)', 'model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k))')
REPORT = SCALED.replace('from sklearn.model_selection', 'from sklearn.metrics import confusion_matrix\nfrom sklearn.model_selection').replace(
    ':.3f}")\nEOF', ':.3f}")\nprint(confusion_matrix(y_test, model.predict(X_test)))\nEOF')
CHECK = '''cat > check_data.py <<'EOF'
from sklearn.datasets import load_wine

X, y = load_wine(return_X_y=True, as_frame=True)
print("Missing values:", X.isna().sum().sum())
EOF'''
CLASSES = '''echo 'print("Rows per class:", y.value_counts().sort_index().tolist())' >> check_data.py'''
K = lambda k: f"echo '{{\"k\": {k}}}' > params.json"

# (node name used in the drawings, commit message, commands before `git add`)  ---  '!' lines are other Git commands
LAB = {
    1: ['!mkdir -p /workspace/wine-lab && cd /workspace/wine-lab && git init -q -b main',
        ('1', 'Load wine data', [LOAD]), ('2', 'Add KNN baseline', [K(5), TRAIN]), ('3', 'Add README', ["echo '# Wine KNN' > README.md"]),
        '!git switch -q -c add-scaling',
        ('S1', 'Scale features', [SCALED]), ('S2', 'Explain scaling', ["echo 'Features are scaled before KNN' >> README.md"]),
        '!git switch -q main'],
    2: ['!git switch -q -c experiment', ('X1', 'Try k=31', [K(31)]), ('X2', 'Try k=51', [K(51)]), ('X3', 'Try k=101', [K(101)]),
        '!git switch -q main && git branch -q -D experiment'],
    3: ['!git merge -q add-scaling && git branch -q -d add-scaling && git switch -q -c check-data',
        ('D1', 'Check missing values', [CHECK]), ('D2', 'Check class balance', [CLASSES]), '!git switch -q main',
        ('4', 'Add requirements', ["echo 'scikit-learn' > requirements.txt"]), ('5', 'Record accuracy 0.944', ["echo 'Accuracy 0.944 (k=5)' >> README.md"]),
        ('M1', "Merge branch 'check-data'", 'git merge -q --no-edit check-data'), '!git branch -q -d check-data'],
    4: ['!git switch -q -c min-k15', ('K1', 'Try k=11', [K(11)]), ('K2', 'Set k to 15', [K(15)]), '!git switch -q main',
        ('6', 'Set k to 75', [K(75)]), ('M2', 'Merge min-k15, keep k=15', f'git merge -q min-k15 >/dev/null || true; {K(15)}; git add params.json; git commit -q -m "Merge min-k15, keep k=15"'),
        '!git branch -q -d min-k15'],
    5: ['!git switch -q -c add-report', ('R1', 'Add confusion matrix', [REPORT])],
}
BASE = 1798163400                      # 2026-12-24 10:30 +07:00
ORDER = [m for n in LAB for c in LAB[n] if isinstance(c, tuple) for m in [c[1]]]


def date_of(message):
    """fixed time of a commit; messages that only appear in exercises come later than all others"""
    if message in ORDER:
        return BASE + 60 * ORDER.index(message)
    return BASE + 60 * 200 + sum(ord(ch) * (i + 1) for i, ch in enumerate(message)) % 5000


def env(message):
    return f'export GIT_AUTHOR_DATE="{date_of(message)} +0700" GIT_COMMITTER_DATE="{date_of(message)} +0700"'


def script(upto):
    """shell script that rebuilds wine-lab as it is after LAB `upto` and prints: node hash message"""
    o = ['set -e']
    for n in range(1, upto + 1):
        for c in LAB[n]:
            if isinstance(c, str):
                o.append(c[1:])
                continue
            node, msg, how = c
            o.append(env(msg))
            o += [how] if isinstance(how, str) else [*how, 'git add .', f'git commit -q -m "{msg}"']
            o.append(f'echo "@{node} $(git rev-parse --short HEAD) {msg}"')
    return '\n'.join(o) + '\n'

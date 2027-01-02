"""Build the slides of this week: python week0N/tools/slides/make.py [--check <folder for pictures>]

Design and templates: cyolo1, see DESIGN_NOTES.md (how to add a page) and KIT_CHANGES.md.
Terminal text is read from the README.md of every LAB, pictures from assets/ of both weeks, so run the LABs first
(week05/tools/labs/run.py), then this. The result is one offline HTML file in the folder of the week.
--check opens every step in Chromium, saves a picture and reports text that is cut, covered or too small
(pip install playwright pillow, playwright install chromium; about a minute).
"""
import argparse, glob, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
WEEK = os.path.normpath(os.path.join(HERE, '..', '..'))
REPOSITORY = os.path.dirname(WEEK)
NAME = os.path.basename(WEEK)

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('--check', metavar='FOLDER')
a = a.parse_args()
with tempfile.TemporaryDirectory() as box:
    at = lambda *p: os.path.join(box, *p)
    shutil.copytree(os.path.join(HERE, 'kit'), at('kit'))
    shutil.copytree(os.path.join(HERE, 'pages'), at(NAME, 'pages'))
    shutil.copy(os.path.join(HERE, 'deck.json'), at(NAME, 'deck.json'))
    shutil.copy(os.path.join(HERE, 'check.py'), at('check.py'))
    shutil.copytree(os.path.join(REPOSITORY, 'week05', 'tools', 'slides', 'fonts'), at('fonts'))
    os.makedirs(at('labs')); os.makedirs(at('img'))
    shutil.copy(os.path.join(REPOSITORY, 'week05', 'tools', 'slides', 'lab0.md'), at('labs', 'lab0.md'))
    for readme in glob.glob(os.path.join(REPOSITORY, 'week0[56]', '*_LAB*', 'README.md')):
        shutil.copy(readme, at('labs', 'lab' + re.search(r'_LAB(\d+)', readme)[1] + '.md'))
    for picture in glob.glob(os.path.join(REPOSITORY, 'week0[56]', 'assets', '*.*')):
        shutil.copy(picture, at('img'))
    env = {**os.environ, 'PYTHONUTF8': '1', 'PYTHONDONTWRITEBYTECODE': '1'}
    subprocess.run([sys.executable, at('kit', 'build.py'), NAME], check=True, env=env)
    html = f'{NAME.capitalize()}_DVC_Slides.html'
    shutil.copy(at(html), os.path.join(WEEK, html))
    print(os.path.join(WEEK, html), os.path.getsize(at(html)) // 1024, 'KB')
    if a.check:
        os.makedirs(a.check, exist_ok=True)
        sys.exit(subprocess.run([sys.executable, at('check.py'), NAME, '--out', os.path.abspath(a.check)], env=env).returncode)

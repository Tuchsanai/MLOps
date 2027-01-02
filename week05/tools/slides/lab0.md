# ผลจริงที่ไม่ได้อยู่ใน LAB

## 1. ดูวิธีใช้จากในเครื่อง

![a](images/lab0-01a.gif)

```text
$ dvc --help
usage: dvc [-q | -v] [-h] [-V] [--cd <path>] [--wait-for-lock] command ...

Data Version Control

options:
  -q, --quiet        Be quiet.
  -v, --verbose      Be verbose.
  -h, --help         Show this help message and exit.
  -V, --version      Show program's version.
  --cd <path>        Change to directory before executing.
  --wait-for-lock    Wait for the lock if it is already held by another process, instead of failing immediately.

Available Commands:
  command            Use `dvc command --help` for command-specific help.
$ dvc add --help
usage: dvc add [-h] [-q | -v] [--no-commit] [--glob] [-o <path>] [--to-remote] [-r <name>]
               [--remote-jobs <number>] [-f] [--no-relink]
               targets [targets ...]

Track data files or directories with DVC.
Documentation: <https://man.dvc.org/add>

positional arguments:
  targets               Input files/directories to add.

options:
  -h, --help            show this help message and exit
```

## 2. ตั้ง remote หลังมี tag แล้ว แล้วย้อนไป tag เก่าใน clone ใหม่

![b](images/lab0-02a.gif)

```text
$ dvc pull
No remote provided and no default remote set.
Everything is up to date.
ERROR: failed to pull data from the cloud - Checkout failed for following targets:
d
Is your cache up to date?
<https://error.dvc.org/missing-files>
```

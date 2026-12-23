"""Assemble the available parts in order. Run python content.py [output.html]."""
import argparse
import importlib
from pathlib import Path

import kit


def main(out=kit.DEFAULT):
    kit.reset()
    for part in ('p1', 'p2', 'p3', 'p4', 'web'):
        if (kit.ROOT / f'{part}.py').is_file():
            importlib.import_module(part).add()
    return kit.build(out)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', nargs='?', type=Path, default=kit.DEFAULT)
    print(main(parser.parse_args().out))

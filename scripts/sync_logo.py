"""Take the logo SVGs from a checkout of the Adroit repository, which draws them.

https://github.com/adroit-app/Adroit holds the geometry (scripts/logo.ts) and
the SVGs drawn from it (assets/logo/). This repository keeps exact copies.
"""

import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
SOURCE = "assets/logo"


def git(checkout, *arguments):
    return subprocess.run(["git", "-C", str(checkout), *arguments], check=True, stdout=subprocess.PIPE).stdout


def drawings(checkout, revision):
    names = git(checkout, "ls-tree", "--name-only", f"{revision}:{SOURCE}").decode().split()
    return {name: git(checkout, "show", f"{revision}:{SOURCE}/{name}") for name in names if name.endswith(".svg")}


def differences(source, directory):
    kept = {file.name: file.read_bytes() for file in Path(directory).glob("*.svg")}
    return sorted(name for name in source.keys() | kept.keys() if source.get(name) != kept.get(name))


def sync(source, directory):
    if not source:
        raise ValueError(f"no SVG in {SOURCE}")
    for name in differences(source, directory):
        file = Path(directory) / name
        if name in source:
            file.write_bytes(source[name])
        else:
            file.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("checkout", help="a clone of the Adroit repository")
    parser.add_argument("--rev", default="origin/main", help="the revision to take (default: %(default)s)")
    parser.add_argument("--check", action="store_true", help="only report whether logo/ differs")
    arguments = parser.parse_args()
    source = drawings(arguments.checkout, arguments.rev)
    changed = differences(source, ROOT / "logo")
    if not arguments.check:
        sync(source, ROOT / "logo")
    commit = git(arguments.checkout, "rev-parse", "--short", arguments.rev).decode().strip()
    print(f"Adroit {commit}: " + (", ".join(changed) if changed else "logo/ is up to date"))
    return 1 if arguments.check and changed else 0


if __name__ == "__main__":
    sys.exit(main())

"""`ctrl-ai`: find or copy the CTRL-AI library that this package installed."""
import argparse
import os
import shutil
import sys
from importlib import resources

from ctrl_ai import __version__


def library():
    lib = resources.files("ctrl_ai").joinpath("library")
    if not lib.is_dir():
        sys.exit("This install has no bundled library; reinstall ctrl-ai.")
    return lib


def main(argv=None):
    ap = argparse.ArgumentParser(prog="ctrl-ai", description=__doc__)
    ap.add_argument("--version", action="version", version=__version__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("path", help="print the folder that holds the installed library")
    cp = sub.add_parser("copy", help="copy the library into a new folder, for example ./ctrl-ai")
    cp.add_argument("folder")
    a = ap.parse_args(argv)
    if a.cmd == "path":
        with resources.as_file(library()) as src:
            print(src)
    elif a.cmd == "copy":
        if os.path.exists(a.folder) and os.listdir(a.folder):
            sys.exit("REFUSED: %s exists and is not empty." % a.folder)
        with resources.as_file(library()) as src:
            shutil.copytree(src, a.folder, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        print("Copied CTRL-AI %s to %s. Start with its README.md and AGENTS.md." % (__version__, a.folder))
    return 0


if __name__ == "__main__":
    sys.exit(main())

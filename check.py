"""Tests your code for one session:  python check.py 1

It needs no key and no internet, so run it as often as you like. It stops at
the first gap that is wrong and says what to look at.
"""
import importlib
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).parent


class Wrong(Exception):
    """A check that failed. Its text is a hint."""


def explain(error, file):
    """One line about a crash in the student's own file."""
    if isinstance(error, SyntaxError):
        return (f"{Path(error.filename or file).name}, line {error.lineno}: "
                f"Python cannot read this line ({error.msg}). Look for a missing "
                "bracket, quote or colon, here or on the line above.")
    mine = [f for f in traceback.extract_tb(error.__traceback__)
            if Path(f.filename).name == file]
    where = f"{file}, line {mine[-1].lineno}: {mine[-1].line}\n       " if mine else ""
    return f"{where}{type(error).__name__}: {error}"


def main(number):
    session = importlib.import_module(f"checks.session_{number}")
    for name, check in session.CHECKS:
        try:
            check()
        except Wrong as hint:
            print(f"  FIX  {name}\n       {hint}")
        except Exception as error:
            print(f"  FIX  {name}\n       {explain(error, session.FILE)}")
        else:
            print(f"  ok   {name}")
            continue
        left = [n for n, _ in session.CHECKS]
        left = left[left.index(name) + 1:]
        if left:
            print("  Still to check: " + "; ".join(left))
        return 1
    print(f"Session {number} is done. Now run it for real: python {session.FILE}")
    return 0


if __name__ == "__main__":
    given = sys.argv[1] if len(sys.argv) > 1 else ""
    ready = sorted(p.stem.removeprefix("session_")
                   for p in (HERE / "checks").glob("session_*.py"))
    if given not in ready:
        raise SystemExit(f"Give a session number: {', '.join(ready)}")
    sys.modules["check"] = sys.modules["__main__"]      # one Wrong, not two
    raise SystemExit(main(given))

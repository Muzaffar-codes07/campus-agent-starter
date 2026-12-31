"""Tests your code for one session.

Run it         python check.py 1       every gap of Session 1
               python check.py 7 3     only TODO 3 of Session 7

What it does   Runs small tests on the file you are working on. It stops at the
               first gap that is wrong, and says what to look at.
Good to know   It needs no key and no internet, because a pretend model plays the
               other side. Run it as often as you like.
Do not edit    This file, or the tests in the checks folder.
"""
import importlib
import logging
import os
import sys
import threading
import traceback
import warnings
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 90          # seconds. Slower than this means a loop that never ends


class Wrong(Exception):
    """A test that failed. Its text is a hint for the student."""


def their_line(stack, files):
    """Find the student's own line in a list of Python frames, or return ""."""
    where = ""
    for frame in stack:
        path = Path(frame.filename)
        name = path.relative_to(HERE).as_posix() if HERE in path.parents else ""
        if name in files:               # the last one is closest to the problem
            where = f"{name}, line {frame.lineno}: {frame.line}\n       "
    return where


def explain(error, files):
    """Turn a crash into one or two lines that name the student's own line."""
    if isinstance(error, SyntaxError):
        return (f"{Path(error.filename or files[0]).name}, line {error.lineno}: "
                f"Python cannot read this line ({error.msg}). Look for a missing "
                "bracket, quote or colon, here or on the line above.")
    where = their_line(traceback.extract_tb(error.__traceback__), files)
    said = " ".join(str(error).split())[:300]
    return f"{where}{type(error).__name__}: {said}"


def first_problem(session, checks):
    """Run the tests in order. Return the first failure as (name, hint)."""
    for name, check in checks:
        try:
            check()
        except Wrong as hint:
            return name, str(hint)
        except (Exception, SystemExit) as error:
            return name, explain(error, session.FILES)
    return None


def give_up(files):
    """The tests take too long. Say where the code is now, and stop."""
    frame = sys._current_frames()[threading.main_thread().ident]
    where = their_line(traceback.extract_stack(frame), files)
    print(f"  FIX  A loop that never ends\n       {where}Your code was still running "
          f"after {LIMIT} seconds, so we stopped it.", file=sys.__stdout__, flush=True)
    os._exit(1)


def load(number):
    """Import the tests of one session."""
    return importlib.import_module(f"checks.session_{number}")


def main(number, gap=None):
    """Test one session, or one gap of it. Returns 0 when all is well."""
    session = load(number)
    clock = threading.Timer(LIMIT, give_up, [session.FILES])
    clock.daemon = True                 # it must not keep the program open
    clock.start()
    checks = [(name, check) for name, check in session.CHECKS
              if not gap or name.startswith(f"TODO {gap},")]
    if not checks:
        print(f"Session {number} has no TODO {gap}.")
        return 1

    # A session may use a file from an earlier one. Is that file finished?
    for earlier in session.NEEDS:
        before = load(earlier)
        if first_problem(before, before.CHECKS):
            print(f"  FIX  Session {number} uses your work from Session {earlier}, "
                  f"which is not finished.\n       Run python check.py {earlier}, or "
                  f"take our version with python catch_up.py {earlier}")
            return 1

    problem = first_problem(session, checks)
    names = [name for name, _ in checks]
    if problem is None:
        for name in names:
            print(f"  ok   {name}")
        print(f"TODO {gap} is right. python check.py {number} tests every gap." if gap
              else f"Session {number} is done. Now run it for real: {session.RUN}")
        return 0

    name, hint = problem
    at = names.index(name)
    for passed in names[:at]:
        print(f"  ok   {passed}")
    print(f"  FIX  {name}\n       {hint}")
    if names[at + 1:]:
        print("  Still to check: " + "; ".join(names[at + 1:]))
    return 1


if __name__ == "__main__":
    given = sys.argv[1] if len(sys.argv) > 1 else ""
    ready = sorted(p.stem.removeprefix("session_")
                   for p in (HERE / "checks").glob("session_*.py"))
    if given not in ready:
        raise SystemExit(f"Give a session number: {', '.join(ready)}")
    sys.modules["check"] = sys.modules["__main__"]      # one Wrong, not two
    warnings.filterwarnings("ignore")                   # keep the output short
    logging.disable(logging.CRITICAL)
    raise SystemExit(main(given, *sys.argv[2:3]))

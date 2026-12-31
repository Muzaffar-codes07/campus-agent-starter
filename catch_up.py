"""Puts our finished files in place of yours:  python catch_up.py 1

What it does   Copies the answers of one session into your folder, so that you
               can start the next session with code that works.
Your work      Is kept. Your versions go into before_catch_up/ first.
When           After the session. The answers arrive with git pull.
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main(number):
    """Copy every answer of one session, and keep what it replaces."""
    answers = HERE / "answers" / f"session_{number}"
    if not answers.is_dir():
        raise SystemExit(f"There are no answers for Session {number} yet. They "
                         "come after the session. Run git pull, then try again.")
    kept = HERE / "before_catch_up" / f"session_{number}"
    for answer in sorted(p for p in answers.rglob("*") if p.is_file()):
        name = answer.relative_to(answers)
        yours = HERE / name
        # Keep the first version only, so a second run cannot lose your work.
        if yours.exists() and not (kept / name).exists():
            (kept / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(yours, kept / name)
        yours.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(answer, yours)
        print(f"  {name.as_posix()} is now our version")
    print(f"Your own versions are in {kept.relative_to(HERE).as_posix()}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        raise SystemExit("Give a session number: python catch_up.py 1")
    main(sys.argv[1])

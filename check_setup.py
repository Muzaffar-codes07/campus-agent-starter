"""Checks your laptop:  python check_setup.py

It imports every library the eight sessions need and tries your key once.
"""
import importlib
import sys

LIBRARIES = {"google.genai": "google-genai", "dotenv": "python-dotenv",
             "pydantic": "pydantic", "bs4": "beautifulsoup4",
             "google.adk": "google-adk", "mcp": "mcp", "a2a": "a2a-sdk",
             "uvicorn": "uvicorn"}


def main():
    ok = True

    def line(good, words, fix=""):
        nonlocal ok
        ok = ok and good
        print(("  ok   " if good else "  FIX  ") + words
              + ("" if good or not fix else f"\n       {fix}"), flush=True)

    v = sys.version_info
    line(v >= (3, 11), f"Python {v.major}.{v.minor}", "Install Python 3.11 or newer.")
    line(sys.prefix != sys.base_prefix, "virtual environment is active",
         "Run the activate line in README.md.")
    installed = True
    for module, name in LIBRARIES.items():
        try:
            importlib.import_module(module)
            line(True, f"{name} is installed")
        except ImportError:
            installed = False
            line(False, f"{name} is missing", "pip install -r requirements.txt")
    if installed:
        import gemini
        try:
            gemini.ask("Reply with the word ok.", tries=2)
            line(True, f"your key works with {gemini.MODEL}")
        except SystemExit as e:
            line(False, "no key", str(e))
        except Exception as e:
            busy = getattr(e, "code", None) == 429
            line(False, f"the test call failed: {str(e)[:160]}",
                 "The free quota is busy or used up. Wait a minute, or set MODEL "
                 "in .env to another free model." if busy else
                 "Check the key in .env, your internet, and the MODEL name.")
    print("You are ready." if ok else "Not ready yet. Fix the lines marked FIX.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

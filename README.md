# Campus agent starter

You build one agent over eight sessions. This folder holds the setup, some made-up
college data, and one file for each session with gaps for you to fill.

## Set up (once, before Session 1)

You need Python 3.11 or newer and a free Gemini key from
[aistudio.google.com](https://aistudio.google.com). Use a personal Google account.

Get the folder with Git:

```
git clone https://github.com/Muzaffar-codes07/campus-agent-starter campus-agent
```

No Git? On the GitHub page choose Code, then Download ZIP. Unzip it and rename the
folder to `campus-agent`.

Windows PowerShell:

```powershell
cd campus-agent
py -m venv .venv
Set-ExecutionPolicy -Scope Process RemoteSigned
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
notepad .env
python check_setup.py
```

macOS or Linux:

```bash
cd campus-agent
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
nano .env
python check_setup.py
```

You are done when the last line says `You are ready.` The install is large, so do
it at home. Each time you open a new terminal, run the `cd` and activate lines again.

## In each session

1. **Fill the gaps.** Open the session's file and look for `TODO`. The slides show
   the code for each one.
2. **Check it.** `python check.py 1` tests your code for Session 1. It needs no key
   and no internet. It names the first gap that is wrong and tells you what to look
   at.
3. **Run it for real.** Then change it and make it yours.

| Session | File |
| --- | --- |
| 1. Agent loop | `loop.py` |

Fell behind? After each session the finished file appears in the `answers` folder.
Compare it with yours, or copy it over yours, so that you start the next session with
code that works.

New sessions only add files, so `git pull` never touches the work you have done. If
you use the ZIP, download it again and copy only the new files.

## Good to know

- Never share your key or commit `.env`.
- Everything in `campus_data.py` is made up.
- Use made-up personal details. Free tier prompts may be used to improve Google's
  products.
- `the service is busy (429)` means the free quota needs a moment. The code waits
  and tries again by itself.

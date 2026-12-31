# Campus agent starter

You build one agent over eight sessions. This folder holds the setup, some made-up
college data, and files with gaps for you to fill. The files for each session arrive
just before it.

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

1. **Get the new files.** Run `git pull`. If you use the ZIP, download it again and
   copy only the files you do not have yet.
2. **Fill the gaps.** Open the file and look for `TODO`. The top of every file says
   what it does and what your job is. The slides show the code for each gap.
3. **Check it.** `python check.py 2` tests your code for Session 2. It names the first
   gap that is wrong and tells you what to look at. `python check.py 2 3` tests only
   TODO 3. It needs no key and no internet, so run it as often as you like.
4. **Run it for real.** Then change it and make it yours.

| Session | You fill the gaps in | Then run |
| --- | --- | --- |
| 1. Agent loop | `loop.py` | `python loop.py` |
| 2. Tools | `tools.py` | `python tools.py` |
| 3. Context and memory | `memory.py` | `python memory.py` |
| 4. Planning graph | `planner/agent.py` | `adk run planner` |
| 5. MCP and skills | `mcp_server.py`, `assistant/agent.py` | `python mcp_server.py`, then `python mcp_client.py` in a second terminal |
| 6. Agent team | `team/agent.py` | `adk run team` |
| 7. Harness | `harness.py` | `python harness.py start` |
| 8. Evals and guard | `guard.py`, `cases.json` | `python evals.py` |

From Session 6 on, your team's own agent is `my_agent.py`.

## If you fall behind

After each session our finished files appear in the `answers` folder. Read them next to
yours, or take them:

```
git pull
python catch_up.py 2
```

This puts our Session 2 files in place of yours, so the next session starts with code
that works. Your own versions are kept in `before_catch_up`.

## Your work and git pull

New sessions only add files, so `git pull` never touches what you have written. To keep
it that way, start the names of files you add yourself with `own_`, such as
`own_ideas.py`.

## The other files

| File | What it does |
| --- | --- |
| `check_setup.py` | Tells you if your laptop is ready |
| `check.py`, `checks/` | Test your code. Do not edit them |
| `catch_up.py` | Puts our finished files in place of yours |
| `campus_data.py` | A made-up timetable and notices. Add your own |
| `gemini.py` | Sends every request to the model, and tries again if it is busy |

## Good to know

- Never share your key or commit `.env`.
- Everything in `campus_data.py` is made up.
- Use made-up personal details. Free tier prompts may be used to improve Google's
  products.
- `the service is busy (429)` means the free quota needs a moment. The code waits
  and tries again by itself.

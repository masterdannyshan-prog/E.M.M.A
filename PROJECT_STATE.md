# E.M.M.A. — Project State

**Last updated:** 2026-12-15 (Day 2)
**Phase:** 1 — Foundation

## Current status
- Repo has docs, `frontend/index.html` (unchanged HUD) and `scripts/check_env.py`. No backend.
- The HUD still runs in demo mode. Its backend hooks are `window.JARVIS.onUserMessage`, `.say`, `.setListening`.
- `check_env.py` is written and its logic was tested against a fake server. **It has not been run on your laptop. Your environment is NOT verified yet.**
- Architecture is proposed in `ARCHITECTURE.md`. Nothing is installed.

## Decisions needed from you
1. **Frontend file.** Is the HUD built in the earlier chat the one you want to use? It was added unchanged as `frontend/index.html` on Day 2. If it is the wrong file, send the right one.
2. **Name on the HUD.** It still says J.A.R.V.I.S. Change the text to E.M.M.A.? (text only)
3. **Audio ownership.** Backend handles microphone and speakers (recommended, wake-word library has no browser version). Or the browser does.
4. **Model details.** Exact model name, size and quantisation in LM Studio, and LM Studio version. (The check script prints the exact ID.)
5. **Python.** Which version is installed on Windows (need 3.10 or newer)? (The check script reports it.)
6. **Wake word.** Use the ready "hey jarvis" at first, or train a custom "Hey Emma" later (extra work, English only).
7. **Frontend additions.** Allow small additive changes: streaming text, approval dialog, offline fonts.
8. **Repo licence.** Choose one (MIT is common). Note Piper is GPL, which matters only if you distribute E.M.M.A.

## Waiting on you
1. Run the check (see `docs/RUN_ENV_CHECK.md`) and send the full output. Run it twice and send the second run too.
2. Confirm the HUD file is the one you want (Day 1 decision 1).

## Next session (Day 3)
Ask: "Read PROJECT_STATE.md and do Day 3."
Plan, only after your output arrives:
1. Read your results: Python version, exact model ID, tokens per second.
2. Create a Python virtual environment and install FastAPI and uvicorn (first dependencies).
3. Serve `frontend/index.html` from a tiny local server and open it in the browser. No AI yet.

## Known risks
- Voice on 4 CPU cores plus a 4 GB GPU while the LLM runs. Benchmark on Day 8.
- Small models are unreliable at tool use. Tools stay few and validated by code.
- LM Studio must be open with its server on. Backend will show a clear message if it is not.
- Piper has maintenance risk. Keep a fallback voice.

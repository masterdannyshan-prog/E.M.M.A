# E.M.M.A. — Project State

**Last updated:** 2026-12-15 (Day 1)
**Phase:** 1 — Foundation

## Current status
- Repo contains docs only. No code yet.
- Frontend `index.html` exists but is **not in the repo yet**. It was built earlier as a standalone page with a demo mode. It has hooks for a backend (`window.JARVIS.onUserMessage`, `.say`, `.setListening`).
- Architecture is proposed in `ARCHITECTURE.md`. Nothing is installed.

## Decisions needed from you
1. **Frontend file.** Is the HUD built in the earlier chat the one you want to use? If yes, add it unchanged as `frontend/index.html` on Day 2.
2. **Name on the HUD.** It still says J.A.R.V.I.S. Change the text to E.M.M.A.? (text only)
3. **Audio ownership.** Backend handles microphone and speakers (recommended, wake-word library has no browser version). Or the browser does.
4. **Model details.** Exact model name, size and quantisation in LM Studio, and LM Studio version.
5. **Python.** Which version is installed on Windows (need 3.10 or newer)?
6. **Wake word.** Use the ready "hey jarvis" at first, or train a custom "Hey Emma" later (extra work, English only).
7. **Frontend additions.** Allow small additive changes: streaming text, approval dialog, offline fonts.
8. **Repo licence.** Choose one (MIT is common). Note Piper is GPL, which matters only if you distribute E.M.M.A.

## Next session (Day 2)
Ask: "Read PROJECT_STATE.md and do Day 2."
Day 2 plan, no installs:
1. Add `frontend/index.html` (after decision 1).
2. Write `scripts/check_env.py` using only the standard library. It checks the Python version, whether LM Studio's server answers at `localhost:1234`, lists the loaded models, and times one short reply.
3. You run it and paste the output. That gives the real tokens-per-second for your laptop.

## Known risks
- Voice on 4 CPU cores plus a 4 GB GPU while the LLM runs. Benchmark on Day 8.
- Small models are unreliable at tool use. Tools stay few and validated by code.
- LM Studio must be open with its server on. Backend will show a clear message if it is not.
- Piper has maintenance risk. Keep a fallback voice.

# E.M.M.A. — Task Tracker

Legend: [x] done, [ ] to do, [~] waiting for your approval

## Phase 1 — Foundation (Days 1–10)
### Day 1 (2026-12-15)
- [x] Inspect GitHub repo (empty: README only)
- [x] Inspect existing frontend
- [x] Evaluate architecture for the hardware
- [x] Evaluate open-source components
- [x] Propose architecture
- [x] Write the 5 project documents
- [~] Approve decisions listed in PROJECT_STATE.md

### Day 2 (2026-12-15)
- [x] Add existing HUD unchanged as `frontend/index.html` (byte-identical copy of the file built earlier; assumed to be the intended one, not yet confirmed by you)
- [x] Write `scripts/check_env.py` (standard library only)
- [x] Test the script's logic against a fake local server (not your laptop)
- [x] Write `docs/RUN_ENV_CHECK.md` (Windows instructions)
- [ ] **You run `check_env.py` on your laptop and send the output** (not done, so the environment is NOT yet verified)
- [~] Confirm the HUD file is the one you want (Day 1 decision 1)

### Next
- [ ] Day 3 (after your check_env output): create Python virtual environment, install FastAPI, serve the frontend
- [ ] Day 4–7: skeleton backend, config files, project README
- [ ] Day 8: benchmark model + speech-to-text + text-to-speech together
- [ ] Day 9–10: review benchmark, lock Phase 2 plan

## Phase 2 — AI brain (Days 11–25)
- [ ] LM Studio client
- [ ] Chat endpoint with streaming
- [ ] Model config and switching
- [ ] Connect HUD (`onUserMessage`, streaming, processing state)

## Phase 3 — Voice (Days 26–45)
- [ ] Microphone capture
- [ ] Speech-to-text
- [ ] Text-to-speech
- [ ] Listening/speaking states on HUD
- [ ] Wake word

## Phase 4 — Memory (Days 46–60)
- [ ] SQLite schema and history
- [ ] Save and recall facts
- [ ] Memory viewer and delete

## Phase 5 — Computer control (Days 61–75)
- [ ] Tool registry and risk levels
- [ ] Approval dialog in HUD
- [ ] Open apps, open files, create folders, search files, system info

## Phase 6 — Vision and knowledge (Days 76–90)
- [ ] PDF reading and Q&A
- [ ] Document extraction
- [ ] Screenshot understanding (if the model supports images)

## Phase 7 — Internet and workflows (Days 91–105)
- [ ] Web research with clear local/online labels
- [ ] Reminders and tasks
- [ ] Daily summary

## Phase 8 — Final integration (Days 106–120)
- [ ] Bug fixes and reliability
- [ ] Offline test
- [ ] Startup script and setup guide

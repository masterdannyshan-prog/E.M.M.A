# How to run the environment check (Windows)

You need: Python 3.10 or newer, LM Studio, and this project's files on your laptop.
Menu names in LM Studio can differ slightly between versions. The idea is the same.

## 1. Get the project files
1. Open the branch page on GitHub: `https://github.com/masterdannyshan-prog/E.M.M.A/tree/claude/day-2-environment`
2. Click the green **Code** button, then **Download ZIP**.
3. Right-click the ZIP, choose **Extract All**, and remember where it went (for example your Downloads folder).

## 2. Open LM Studio and load the model
1. Open **LM Studio** from the Start menu.
2. Load your model: use the model selector at the top, pick your small model, and click **Load**. Wait until it shows as loaded.

## 3. Start the local server
1. In the left sidebar, open the **Developer** tab (the `</>` icon).
2. Switch the server to **Running** (the status changes from Stopped to Running).
3. Check that the address shows port **1234**. That is what E.M.M.A. expects.
4. Make sure your model is shown as loaded in this tab.

## 4. Run the check
1. Open the extracted folder until you can see the `scripts` and `frontend` folders inside it.
2. Click the address bar at the top of the File Explorer window, type `cmd`, and press **Enter**. A black window opens in that folder.
3. Type this and press **Enter**:
   ```
   python scripts\check_env.py
   ```
   If Windows says Python is not found, try:
   ```
   py scripts\check_env.py
   ```
4. Wait. The first reply can take up to a minute or more on a small laptop.
5. Run it a second time. The second run shows the real speed, because the first one includes warm-up.

## 5. What success looks like
You should see four `[ OK ]` lines (Python, server reachable, models found, model answered). The AI reply is printed. The summary at the bottom shows four **PASS** lines:
```
  PASS  Python version
  PASS  LM Studio server reachable
  PASS  Model available
  PASS  Test message answered
```

## 6. If something fails
| Message | What to do |
|---|---|
| Python is too old / not found | Install Python 3.10+ from python.org. Tick "Add Python to PATH" in the installer |
| Could not reach LM Studio | Start the server in the Developer tab (step 3) |
| Server running but no models | Load a model in LM Studio (step 2) |
| Refused the request: no model loaded | Same, load the model and run again |
| No reply within 180 seconds | The model may be too big. Tell me the model name and size |

## 7. What to send back
Copy everything in the black window (select with the mouse, press Enter to copy, or right-click) and paste it into the chat. The script prints no passwords or keys. It shows only your Python version, the model names LM Studio reports, and the test reply.

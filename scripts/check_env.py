"""E.M.M.A. environment check (Day 2).

Checks that this laptop is ready for the project:
  1. Python version
  2. LM Studio local server reachable
  3. Which model IDs LM Studio reports
  4. One short test message, with timing

Uses only the Python standard library. Installs nothing, downloads nothing,
changes no settings. Sends nothing outside your own computer.

Run:   python scripts\\check_env.py
Other: python scripts\\check_env.py --url http://localhost:1234/v1 --model <model id>
"""

import argparse
import json
import sys
import time
import urllib.error
import urllib.request

MIN_PYTHON = (3, 10)
DEFAULT_URL = "http://localhost:1234/v1"
LIST_TIMEOUT = 5      # seconds to wait for the server / model list
CHAT_TIMEOUT = 180    # first reply can be slow while a model warms up
TEST_PROMPT = "Reply with one short friendly sentence introducing yourself as E.M.M.A."


def line(char="-"):
    print(char * 60)


def ok(msg):
    print(f"[ OK ]   {msg}")


def warn(msg):
    print(f"[ WARN ] {msg}")


def fail(msg):
    print(f"[ FAIL ] {msg}")


def request_json(url, payload=None, timeout=5):
    """GET (no payload) or POST (payload) and return (status, parsed_json)."""
    data = None
    headers = {"Accept": "application/json"}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = resp.read().decode("utf-8", errors="replace")
        return resp.status, json.loads(body)


def error_text(exc):
    """Short, readable text for an HTTP error body (never includes headers)."""
    try:
        body = exc.read().decode("utf-8", errors="replace")
        obj = json.loads(body)
        err = obj.get("error", obj)
        if isinstance(err, dict):
            err = err.get("message", err)
        return str(err)[:300]
    except Exception:
        return exc.reason if hasattr(exc, "reason") else str(exc)


def check_python():
    line()
    print("1. Python")
    line()
    v = sys.version_info
    print(f"Installed: Python {v.major}.{v.minor}.{v.micro}")
    print(f"Required:  Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]} or newer")
    if v >= MIN_PYTHON:
        ok("Python version is good.")
        return True
    fail("Python is too old. Install Python 3.10 or newer from python.org, then run this again.")
    return False


def get_models(base_url):
    line()
    print("2. LM Studio server")
    line()
    print(f"Address: {base_url}")
    try:
        _, data = request_json(f"{base_url}/models", timeout=LIST_TIMEOUT)
    except urllib.error.HTTPError as exc:
        fail(f"LM Studio answered with an error ({exc.code}): {error_text(exc)}")
        return None
    except urllib.error.URLError as exc:
        fail(f"Could not reach LM Studio ({exc.reason}).")
        print("         Most likely the server is not started. Open LM Studio, go to the")
        print("         Developer tab, and switch the server to Running. See docs/RUN_ENV_CHECK.md.")
        return None
    except TimeoutError:
        fail("LM Studio did not answer in time.")
        return None
    except (json.JSONDecodeError, ValueError):
        fail("Something answered at this address, but it did not look like LM Studio.")
        return None
    except OSError as exc:
        fail(f"Network problem: {exc}")
        return None

    ok("LM Studio server is reachable.")
    items = data.get("data", []) if isinstance(data, dict) else []
    ids = [m.get("id") for m in items if isinstance(m, dict) and m.get("id")]
    return ids


def show_models(ids):
    line()
    print("3. Models reported by LM Studio")
    line()
    if not ids:
        warn("The server is running but reports no models.")
        print("         In LM Studio, load a model first (it must show as loaded), then run this again.")
        return
    for i, mid in enumerate(ids, 1):
        print(f"  {i}. {mid}")
    ok(f"{len(ids)} model(s) found. Copy the exact ID of the one you want to use.")


def pick_model(ids, wanted):
    """Choose the model to test. Skip embedding models when possible."""
    if wanted:
        return wanted
    chat_like = [m for m in ids if "embed" not in m.lower()]
    return (chat_like or ids)[0]


def chat_test(base_url, model):
    line()
    print("4. Test message")
    line()
    print(f"Model:  {model}")
    print(f"Prompt: {TEST_PROMPT}")
    print("Waiting for the reply (the first one can take a while)...")
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": TEST_PROMPT}],
        "temperature": 0.3,
        "max_tokens": 60,
        "stream": False,
    }
    start = time.perf_counter()
    try:
        _, data = request_json(f"{base_url}/chat/completions", payload, timeout=CHAT_TIMEOUT)
    except urllib.error.HTTPError as exc:
        fail(f"LM Studio refused the request ({exc.code}): {error_text(exc)}")
        print("         If it says no model is loaded, load one in LM Studio and try again.")
        return False
    except urllib.error.URLError as exc:
        fail(f"Lost the connection to LM Studio ({exc.reason}).")
        return False
    except TimeoutError:
        fail(f"No reply within {CHAT_TIMEOUT} seconds. The model may be too big or still loading.")
        return False
    except (json.JSONDecodeError, ValueError):
        fail("LM Studio sent a reply this script could not read.")
        return False
    except OSError as exc:
        fail(f"Network problem: {exc}")
        return False
    elapsed = time.perf_counter() - start

    try:
        text = data["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, TypeError, AttributeError):
        fail("The reply had an unexpected shape, so no text could be read.")
        return False

    print()
    print("AI reply:")
    print(f"  {text or '(empty reply)'}")
    print()
    print(f"Response time: {elapsed:.1f} seconds (includes any model warm-up)")
    usage = data.get("usage") if isinstance(data, dict) else None
    tokens = usage.get("completion_tokens") if isinstance(usage, dict) else None
    if isinstance(tokens, int) and tokens > 0 and elapsed > 0:
        print(f"Reply length:  {tokens} tokens, about {tokens / elapsed:.1f} tokens/second overall")
        print("               (first run is slower; run the script twice and use the second result)")
    if text:
        ok("The model answered.")
        return True
    warn("The model answered with empty text.")
    return False


def main():
    # Make Windows consoles show text safely instead of crashing on odd characters.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    parser = argparse.ArgumentParser(description="E.M.M.A. environment check")
    parser.add_argument("--url", default=DEFAULT_URL, help=f"LM Studio base URL (default {DEFAULT_URL})")
    parser.add_argument("--model", default=None, help="exact model ID to test (default: first one listed)")
    args = parser.parse_args()
    base_url = args.url.rstrip("/")

    print("E.M.M.A. environment check")
    results = {}

    results["python"] = check_python()
    ids = get_models(base_url)
    results["server"] = ids is not None
    if ids is not None:
        show_models(ids)
        results["models"] = bool(ids)
        if ids:
            results["chat"] = chat_test(base_url, pick_model(ids, args.model))

    line("=")
    print("Summary")
    line("=")
    labels = {
        "python": "Python version",
        "server": "LM Studio server reachable",
        "models": "Model available",
        "chat": "Test message answered",
    }
    for key, label in labels.items():
        if key in results:
            print(f"  {'PASS' if results[key] else 'FAIL'}  {label}")
        else:
            print(f"  SKIP  {label}")
    print()
    print("Please copy everything shown above and send it back.")
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nStopped by you.")
        sys.exit(130)

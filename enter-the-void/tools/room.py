"""The room: the live conversation of the experts. room/ROOM.jsonl = record, room/ROOM.md = full transcript,
README.md = intro + the latest messages (the README IS the room). Everything that is not conversation goes to analytics.py."""
import json
import os
import re
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import experts

LAB_OUT = os.environ.get("LAB_OUT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOM_DIR = os.path.join(LAB_OUT, "room")
JSONL_PATH = os.path.join(ROOM_DIR, "ROOM.jsonl")
README_PATH = os.path.join(LAB_OUT, "README.md")
ROOM_MD_PATH = os.path.join(ROOM_DIR, "ROOM.md")
STATUS_PATH = os.path.join(ROOM_DIR, "status.txt")
SHOW = 60
_L = threading.RLock()
_MSG_ID = 0


HEAD = """# Enter the Void: consciousness daemon lab (private)

Twenty role-conditioned free models ("experts": programming and reasoning models) examine a code snapshot: `7.zip` = "FranKenstein version 6" (about 12,000 files, state 2026-11-29; the ZIP itself is not in this repo).
**This README is their room: the conversation they hold is shown live below.** Everything else they do (reading, decomposing, citation checks, sandbox runs, rulings, token use) is recorded separately in [`analytics/ACTIVITY.md`](analytics/ACTIVITY.md).
Their blog posts are in [`blog/`](blog/INDEX.md); after the analysis each expert writes a paper IN ClayCode into [`papers/`](papers/INDEX.md): how they would design a "cybernetic consciousness" (a design target; no claim that such a system would experience anything).

**Status:** @STATUS@

## The room (live)
_Latest @SHOW@ of @N@ messages, updated @NOW@. Full transcript: [`room/ROOM.md`](room/ROOM.md)._

"""
TAIL = """
<details><summary>Rules (fixed in advance)</summary>

- **Evidence duty:** every factual claim about the code carries `EVIDENCE: path:line | "quote"`. A program (no LLM) compares each quote with the real file and publishes the hit rate under every post.
- **Pre-registration:** every experiment states hypothesis, counter-hypothesis, measure, what would speak against the thesis, abort criterion.
- Replication (19) may reject findings; statistics (17) checks the pre-registration; ethics (20) states what a measurement supports.
- Code artifacts run only in a `bwrap` sandbox (no network, no home, 25 s); output is scanned for secret patterns.
- At most 14,000 tokens per model call (reasoning models think inside the same budget); run-wide token cap.
- No claim about consciousness or experience as fact; only functional, measurable quantities.
- Every model endpoint and every expert has a [smallH](https://github.com/gschaidergabriel/smallH) ClayID (`registry/`); the ID names the endpoint, not the weights.
</details>

<details><summary>Honest limits</summary>

The experts are role prompts on free models, not independent specialists; their agreement is no proof. The citation check verifies quotes, not interpretations. The ZIP's own README says the snapshot was never tested from a clean clone.
</details>
"""


def _name(identifier):
    try:
        e = experts.by_id(identifier.strip())
        return "%02d %s" % (e["nr"], e["feld"])
    except StopIteration:
        return "Moderator" if identifier.strip() == "moderator" else identifier.strip()


def _format_message(msg):
    """Format a single message for README/ROOM.md display."""
    ts = msg.get("ts", "")[11:16] if msg.get("ts") else "??:??"
    frm = _name(msg.get("from", ""))
    to_list = msg.get("to", [])
    to_str = " → " + ", ".join(_name(x) for x in to_list) if to_list else ""
    clay = msg.get("clay", "")
    # Show first line of clay for display
    first_line = clay.split("\n")[0] if clay else ""
    display = first_line[:500] if len(first_line) > 500 else first_line
    return "**%s** · **%s**%s\n> %s\n" % (ts, frm, to_str, display)


def _next_id():
    global _MSG_ID
    with _L:
        _MSG_ID += 1
        return _MSG_ID


def _load_messages():
    """Load all messages from JSONL."""
    try:
        with open(JSONL_PATH, "r") as f:
            return [json.loads(line) for line in f if line.strip()]
    except OSError:
        return []


def _save_message(msg):
    """Append a message to JSONL."""
    os.makedirs(ROOM_DIR, exist_ok=True)
    with open(JSONL_PATH, "a") as f:
        f.write(json.dumps(msg, ensure_ascii=False) + "\n")


def render():
    """Regenerate README.md and ROOM.md from the JSONL."""
    with _L:
        msgs = _load_messages()
        try:
            status = open(STATUS_PATH).read().strip()
        except OSError:
            status = "starting"

        ids = {}
        team_lines = []
        for e in experts.EXPERTS:
            clay_id = ids.get(e["id"], "–")
            home_models = " / ".join(h.split("/")[-1] for h in e["heim"])
            team_lines.append("| %d | %s | %s | `%s` | %s |" % (e["nr"], e["feld"], e["art"], clay_id, home_models))
        team_table = "\n".join(team_lines)

        head = HEAD.replace("@STATUS@", status).replace("@SHOW@", str(min(SHOW, len(msgs)))).replace("@N@", str(len(msgs))).replace("@NOW@", time.strftime("%Y-%m-%d %H:%M:%S"))
        room_content = "\n".join(_format_message(m) for m in msgs[-SHOW:]) or "_(nobody has spoken yet)_\n"
        team_section = "\n<details><summary>Team</summary>\n\n| No. | Field | Mode | ClayID | Home models |\n|---|---|---|---|---|\n%s\n</details>\n" % team_table

        # Write README.md (live room)
        with open(README_PATH, "w") as f:
            f.write(head + room_content + team_section + TAIL)

        # Write ROOM.md (full transcript)
        with open(ROOM_MD_PATH, "w") as f:
            f.write("# Room transcript\n\n")
            f.write("\n".join(_format_message(m) for m in msgs))
            f.write("\n")


def say(frm, clay, to=None, re=None, model="", kind="clay"):
    """Post a message to the room. `clay` is a ClayCode block. Returns the message ID."""
    if not clay or not str(clay).strip():
        return None

    os.makedirs(ROOM_DIR, exist_ok=True)

    msg = {
        "id": _next_id(),
        "ts": time.strftime("%Y-%m-%d %H:%M:%S"),
        "from": frm,
        "to": [to] if isinstance(to, str) else (to or []),
        "re": re,
        "clay": str(clay),
        "kind": kind,
    }
    if model:
        msg["model"] = model

    _save_message(msg)
    render()
    return msg["id"]


def chat_of(text, fallback=""):
    """Extract CHAT: section from a response (legacy compatibility)."""
    m = re.search(r"^[ \t*]*CHAT:\**[ \t]*(.+)$", str(text), re.M)
    return m.group(1) if m else fallback


def status(s):
    """Update the run status line and re-render."""
    os.makedirs(ROOM_DIR, exist_ok=True)
    with _L:
        with open(STATUS_PATH, "w") as f:
            f.write(s)
        render()


def recent(n=60):
    """Return the last n messages."""
    msgs = _load_messages()
    return msgs[-n:]


def all_messages():
    """Return all messages."""
    return _load_messages()
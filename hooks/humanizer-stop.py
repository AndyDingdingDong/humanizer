#!/usr/bin/env python3
"""Ask the main agent to run the humanizer review once before a turn stays finished."""

import json
import sys
from pathlib import Path

STATE_PATH = Path.home() / ".cursor" / "hooks" / "state" / "humanizer-stop.json"
FOLLOWUP = (
    "结束前审查：读取并执行 humanizer 技能。"
    "审查你刚才准备提交的最终结果，包括返回给用户的对话，以及这一轮写出或改过的产物。"
    "按 humanizer 的英文、简体中文或代码场景润色。"
    "不要重新做原任务，不要扩大范围。"
    "然后提交润色后的最终结果。"
    "如果回复和产物都已经合适，保留原来的最终回复。"
)


def load_state():
    if not STATE_PATH.exists():
        return {}
    try:
        data = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def save_state(state):
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        print("{}")
        return 0

    conversation_id = str(payload.get("conversation_id") or payload.get("session_id") or "unknown")
    state = load_state()
    entry = state.get(conversation_id) or {}

    # The review turn itself must not trigger another review.
    if entry.get("awaiting_review"):
        entry["awaiting_review"] = False
        state[conversation_id] = entry
        save_state(state)
        print("{}")
        return 0

    if payload.get("status") != "completed":
        print("{}")
        return 0

    entry["awaiting_review"] = True
    state[conversation_id] = entry
    save_state(state)
    print(json.dumps({"followup_message": FOLLOWUP}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

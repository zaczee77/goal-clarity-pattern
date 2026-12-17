"""Goal clarity check reference demo.

Plain Python, no external packages, no network calls.
Every session below is invented for illustration.
This drafts no opener and sends no message.
"""

KNOWN_CHANNELS = {"email", "dating", "linkedin"}
READY_MIN_WORDS = 6

SAMPLE_SESSIONS = [
    {"id": "session 1", "goal": "Ask a former colleague about product roles", "context": "Worked together two years ago on a payments launch", "channel": "linkedin"},
    {"id": "session 2", "goal": "Thank a recruiter who shared a role", "context": "Recruiter sent a product manager opening last week", "channel": "email"},
    {"id": "session 3", "goal": "Say hello", "context": "Matched last week and both like hiking", "channel": "dating"},
    {"id": "session 4", "goal": "Reconnect", "context": "Met at a product meetup last spring", "channel": "linkedin"},
    {"id": "session 5", "goal": "Ask a founder about their hiring plans", "context": "Founder posted about a new AI product launch", "channel": "linkedin"},
    {"id": "session 5", "goal": "Ask a founder about their hiring plans again", "context": "Repeated session", "channel": "linkedin"},
    {"id": "", "goal": "Ask about a role", "context": "A session with no identifier", "channel": "email"},
    {"id": "session 6", "goal": "", "context": "Context with no goal", "channel": "email"},
    {"id": "session 7", "goal": "Ask about a role today", "context": "", "channel": "email"},
    {"id": "session 8", "goal": "Ask about a role today please", "context": "Some context", "channel": "sms"},
]


def check_sessions(sessions):
    accepted = []
    rejections = []
    seen_ids = set()
    ready = []
    needs_clarification = []

    for item in sessions:
        item_id = item.get("id", "")
        if not item_id:
            rejections.append("missing identifier")
            continue
        if item_id in seen_ids:
            rejections.append("duplicate item")
            continue
        if not item.get("goal", ""):
            rejections.append("missing goal")
            continue
        if not item.get("context", ""):
            rejections.append("missing context")
            continue
        if item.get("channel", "") not in KNOWN_CHANNELS:
            rejections.append("unknown channel")
            continue
        seen_ids.add(item_id)
        accepted.append(item)
        if len(item["goal"].split()) >= READY_MIN_WORDS:
            ready.append(item_id)
        else:
            needs_clarification.append(item_id)

    return {
        "received": len(sessions),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "ready": ready,
        "needs_clarification": needs_clarification,
        "drafts_created": 0,
        "messages_sent": 0,
    }


def main():
    result = check_sessions(SAMPLE_SESSIONS)

    print("Goal clarity check reference demo")
    print("All sample sessions are invented.")
    print(f"Sessions received: {result['received']}")
    print(f"Sessions accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    print(f"Ready: {', '.join(result['ready'])}")
    print(f"Needs clarification: {', '.join(result['needs_clarification'])}")
    print(f"Drafts created: {result['drafts_created']}")
    print(f"Messages sent: {result['messages_sent']}")

    assert result["received"] == 10
    assert result["accepted"] == 5
    assert result["rejections"] == [
        "duplicate item",
        "missing context",
        "missing goal",
        "missing identifier",
        "unknown channel",
    ]
    assert result["ready"] == ["session 1", "session 2", "session 5"]
    assert result["needs_clarification"] == ["session 3", "session 4"]
    assert result["drafts_created"] == 0
    assert result["messages_sent"] == 0

    print("All checks passed.")


if __name__ == "__main__":
    main()

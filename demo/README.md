# Demo: goal clarity check

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every session in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 goal_demo.py

## What it does

1. It receives 10 invented sessions, each with an identifier, a stated goal, supplied context, and a channel.
2. Intake rejects a duplicate item, a missing identifier, a missing goal, a missing context, and an unknown channel, which leaves 5 accepted sessions.
3. It sorts the accepted goals by word count. Goals with six or more words are ready, and shorter goals need clarification.
4. It reports three ready sessions and two sessions needing clarification.
5. It creates no draft and sends no message. The counts for both stay at zero.

## Expected result

Five sessions are accepted and five are rejected, one for each named reason. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not the Saybe product. It drafts no opener, shapes no voice, and sends nothing to anyone. It sorts invented goals by a simple word count, which is a first signal only and not a judgement of meaning.

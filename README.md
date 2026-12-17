# Goal clarity check pattern

A pattern note and a small runnable reference demo for checking that a stated goal is clear enough before a writing agent suggests an opener. The pattern connects to Saybe, a writing agent built by Nirmeet Rao and presented on his portfolio. Saybe helps a person know what to say in a conversation, suggests a natural opener in the voice of the person from a stated goal and supplied context, works across email, dating, and LinkedIn, and never sends for the person. This repository shows one small mechanism that supports that kind of product, which is a clarity check that sorts each session into ready or needs clarification before any opener is drafted.

## The problem

An opener drafted from a vague goal sounds vague. A goal that names no action gives the drafter nothing to aim at. A goal that names no audience gives the drafter no sense of who will read the words. The result is a polite opening that could go to anyone and says nothing in particular.

The fix is to check each goal at intake. A session needs an identifier, a stated goal, supplied context, and a known channel. Among accepted sessions, a goal is ready when it is long enough to name an action and an audience, and it needs clarification when it is too short to carry either one. A session that fails intake is never drafted from. It goes back with its reason named.

## What the pattern requires

1. Every session carries an identifier, a stated goal, supplied context, and a channel.
2. Intake rejects a session with no identifier as a missing identifier, a repeated identifier as a duplicate item, a session with no goal as a missing goal, a session with no context as a missing context, and a session on a channel outside email, dating, and LinkedIn as an unknown channel.
3. The known channel list is held in one place, so every session is judged against the same set of channels.
4. Only accepted sessions are sorted, and each accepted goal is reported as ready or needs clarification based on its word count.
5. A rejected session is never sorted. It goes back with its reason named.
6. No message is sent by this check at any point.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented sessions into the check. Five sessions are accepted, five are rejected for five named reasons, and the accepted sessions are reported as three ready and two needing clarification. No opener is drafted and no message is sent. All of its built in checks pass.

The docs folder holds the pattern note: why clarity is checked before drafting, why each rejection names its reason, and what the demo does and does not model.

## What this is not

This demo is not the Saybe product and it drafts no opener. It works on invented sessions in memory only, reads no file from disk, and sends nothing to anyone. A real product would add the steps this demo does not model, such as drafting the opener itself, adapting the next move as replies arrive, and shaping the words to the voice of the person. None of those are modeled here.

## Links

1. Saybe writing agent case study: https://github.com/zaczee77/saybe-writing-agent
2. Opener drafting pattern: https://github.com/zaczee77/opener-drafting-pattern
3. Reply adaptation pattern: https://github.com/zaczee77/reply-adaptation-pattern
4. Portfolio: https://nirmeetrao.com
5. GitHub: https://github.com/Zaczee77
6. LinkedIn: https://www.linkedin.com/in/nirmeet-rao

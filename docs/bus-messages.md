# Bus messages
<!-- agent-hint
covers: the messages that the skill sends and reads
source: __init__.py
generated: no
verify: python3 docs/check_examples.py
see: recording.md
-->

This page lists the messages of the skill on the OVOS messagebus.

## Messages that the skill sends

| Message | Data | When |
| :--- | :--- | :--- |
| `recognizer_loop:state.set` | `state` is `recording`, `recording_name` is the title | A recording starts. |
| `recognizer_loop:record_stop` | none | The time limit passes for a session that records, or the skill receives a stop, or the skill shuts down. |

## Messages that the skill reads

| Message | Effect |
| :--- | :--- |
| `recognizer_loop:record_stop` | The skill marks the recording of that session as ended. |

The skill keeps one recording state for each session.
It does not read the message that the listener sends when a recording ends:
`ovos.listener.record.ended`, with the legacy name `recognizer_loop:record_end`.
After the stop word or the silence limit, the skill thus still marks the session as recording.
The mark stays until a stop or the time limit.

## Stop messages

`ovos-workshop` 9.10.15a1 and later subscribes the skill to these messages.
An earlier version reads `mycroft.stop` in place of `ovos.stop`.
A version before 9.7.4a1 does not read `ovos.stop.ping`.
It answers the `stop.ping` message of the skill with `skill.stop.pong`.

| Message | What the skill does |
| :--- | :--- |
| `ovos.stop.ping` | Answers with `ovos.stop.pong`. `can_handle` is true while the session records. |
| `ovos-skill-audio-recording.openvoiceos.stop.ping` | The same answer. |
| `ovos-skill-audio-recording.openvoiceos.stop` | Ends the recording of the session. |
| `ovos.stop` | The same action, for a global stop. |

For a session that records, the skill sends `recognizer_loop:record_stop` in the context of that session.
For another session, the skill also sends `recognizer_loop:record_stop`, with no context.
The listener then ends its recording, if one runs.

---
[← Prev](recording.md) · [Home](index.md)

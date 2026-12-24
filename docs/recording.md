# Recording
<!-- agent-hint
covers: the start and end of a recording, the stop word, the files and the limits
source: __init__.py
generated: no
verify: python3 docs/check_examples.py
see: bus-messages.md
-->

This page tells you how a recording starts, how it ends and where the audio goes.
The skill starts and stops the recording. `ovos-dinkum-listener` captures the audio and writes the file.

## Example

1. Say "record audio named meeting". The recording starts.
2. Speak.
3. Stop speaking. The listener ends the recording after the silence limit.
4. Read `meeting.wav` in `~/.local/share/mycroft/listener/recordings/`.

```mermaid
flowchart LR
    A[Intent] --> B[Skill sends state.set]
    B --> C[Listener records]
    C --> D[Stop word, silence, time limit or stop command]
    D --> E[Listener writes WAV and JSON]
```

The audio comes from the microphone of the device that runs `ovos-dinkum-listener`.

## How a recording ends

| Cause | Who acts |
| :--- | :--- |
| The listener hears the stop word. | Listener |
| Nobody speaks for the silence limit. | Listener |
| The time limit of the skill passes. | Skill |
| A stop command arrives. | Skill |
| A `recognizer_loop:record_stop` message arrives. | Listener |
| A `mycroft.stop` message arrives (`ovos-dinkum-listener` 0.7.1a1 and later). | Listener |

You cannot say a normal voice command during a recording, because the listener does no speech to text.

While this skill is loaded, a global stop makes it send `recognizer_loop:record_stop`.
This also ends a recording that the skill did not start.
[Bus messages](bus-messages.md) gives the details.

## Stop word

The listener checks a stop word only while it records.
A `hotwords` entry with `"stopword": true` is a stop word.

`ovos-dinkum-listener` 0.11.0a1 and later enables the entry that the `listener.stop_word` key in `mycroft.conf` names,
unless the entry has `"active": false`. The default of the key is `stop_recording`.
An earlier listener does not read this key. It enables a stop word only when the entry has `"active": true`.

`ovos-config` 3.8.0a1 and later defines the `stop_recording` entry, with the English phrases "stop recording" and "end recording".
The entry has no `active` key.
An earlier `ovos-config` defines no stop word.

The `stop_recording` entry uses the `ovos-ww-plugin-wakeforge-zeroshot` plugin.
The `ovos-ww-plugin-wakeforge` package, version 0.11.0a1 and later, provides this plugin.
The fallback is the `stop_recording_vosk` entry, which uses the `ovos-ww-plugin-vosk` package.
This stop word works only when one of these two packages is installed.

## Silence limit

By default, the listener ends a recording after 30 seconds without speech.
Change the limit in `mycroft.conf`:

```json
{
  "listener": {
    "recording_mode_max_silence_seconds": 30
  }
}
```

## Time limit

By default, the skill ends a recording after 240 seconds.
Change the limit in the settings file of the skill,
`~/.config/mycroft/skills/ovos-skill-audio-recording.openvoiceos/settings.json`:

| Key | Default | Effect |
| :--- | :--- | :--- |
| `max_recording_seconds` | `240` | The time limit of one recording, in seconds. |

The skill does not cancel this timer when a recording ends early.
All recordings share one timer name.

The scheduler of `ovos-bus-client` 2.11.0a1 and later keeps one timer for each name.
A later recording then replaces the timer, and the limit counts from the start of the later recording.
The limit then applies only to the session of the later recording.

An older scheduler keeps both timers.
The timer of an earlier recording can then end a later recording of the same session before its limit.

## Files

The listener writes two files when the recording ends:

| File | Content |
| :--- | :--- |
| `recordings/<title>.wav` | The audio |
| `recordings/<title>.json` | The title, in the `recording_name` field |

Both paths are below the `listener.save_path` folder. The default folder is `~/.local/share/mycroft/listener/`.
A recording with the same title as an earlier one replaces its files.
Without a title, the file name is the local date and time of the start.
The skill deletes no file.

---
[← Prev](voice-commands.md) · [Home](index.md) · [Next →](bus-messages.md)

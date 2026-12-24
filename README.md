# Audio Recording Skill
<!-- agent-hint
covers: what the skill does, install, sentences, the setting
source: __init__.py, pyproject.toml, locale/en-US/intents/
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill records your voice to an audio file.
It needs [ovos-dinkum-listener](https://github.com/OpenVoiceOS/ovos-dinkum-listener).
While a recording runs, the listener ignores the wake word and does no speech to text.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-audio-recording
```

Use `--prerelease=allow`, because the stable release on PyPI has fewer languages.
Run the command in the environment that runs OpenVoiceOS.
Then restart OpenVoiceOS.
The skill needs no network.

## What to say

| You say | Result |
| :--- | :--- |
| "start recording" | A recording starts. The date and time are its title. |
| "new recording" | A recording starts. |
| "start an audio recording" | A recording starts. |
| "start the voice recorder" | A recording starts. |
| "record audio named meeting" | A recording starts with the title `meeting`. |
| "new recording called interview" | A recording starts with the title `interview`. |

The skill speaks no answer.

Sentences in other languages: `pt-PT`: "começar gravação de áudio", `fr-FR`: "démarre un enregistrement audio",
`de-DE`: "Starte eine Audioaufnahme". [Voice commands](docs/voice-commands.md) has more languages.

A recording ends on the stop word, after a period of silence, at the time limit, or on a stop command.
[Recording](docs/recording.md) tells you each way, and where the file goes.

## Settings

| Key | Default | Effect |
| :--- | :--- | :--- |
| `max_recording_seconds` | `240` | The time limit of one recording, in seconds. |

The settings file is `~/.config/mycroft/skills/ovos-skill-audio-recording.openvoiceos/settings.json`.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | Sentences, titles and languages |
| [Recording](docs/recording.md) | How a recording ends, the stop word, the files |
| [Bus messages](docs/bus-messages.md) | The messages that the skill sends and reads |
| [OVOS technical manual: utility skills](https://openvoiceos.github.io/beta-technical-manual/skill-examples-utilities/) | This skill among the other utility skills |

## Related skill

[ovos-skill-dictation](https://github.com/OpenVoiceOS/ovos-skill-dictation) saves a text transcription instead of audio.

## Credits

[NeonGecko](https://github.com/NeonGeckoCom/skill-audio-recording)

## License

[Apache-2.0](LICENSE)

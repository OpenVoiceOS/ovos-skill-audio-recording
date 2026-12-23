# Voice commands
<!-- agent-hint
covers: the intent, the title slot and the languages
source: __init__.py, locale/*/intents/start_recording.intent, locale/en-US/intents/name.entity, locale/en-US/intents/name.blacklist
generated: no
verify: python3 docs/check_examples.py
see: recording.md
-->

This page tells you what to say to start a recording.
The skill has one intent, `start_recording.intent`.
It has no intent that stops a recording.

## Sentences

| Sentence | Title |
| :--- | :--- |
| "start recording" | The date and time |
| "start an audio recording" | The date and time |
| "record audio" | The date and time |
| "start a recording session" | The date and time |
| "switch the voice recorder on" | The date and time |
| "record audio named meeting" | `meeting` |
| "new recording as rehearsal" | `rehearsal` |

The full list of `en-US` patterns is in
[start_recording.intent](../locale/en-US/intents/start_recording.intent).

## Titles

In `en-US`, say a word such as "named", "called" or "as", and then the title.
The title is the file name of the recording.

- [name.entity](../locale/en-US/intents/name.entity) lists example titles, such as `voice memo` and `meeting`.
  The list is a hint. A title that is not in the list also works.
- [name.blacklist](../locale/en-US/intents/name.blacklist) lists words that are not titles:
  `it`, `that`, `this`, `one`, `usual`, `normal`.
  `ovos-workshop` gives these words to the intent engine as excluded values.

Each language has its own two files.

## Languages

| Language | Tag | Sentence |
| :--- | :--- | :--- |
| Portuguese (Portugal) | `pt-PT` | "começar gravação de áudio" |
| Portuguese (Brazil) | `pt-BR` | "nova gravação" |
| Spanish (Colombia) | `es-CO` | "inicia una nueva grabación" |
| French | `fr-FR` | "démarre un enregistrement audio" |
| Italian | `it-IT` | "nuova registrazione audio" |
| German | `de-DE` | "Starte eine Audioaufnahme" |
| Dutch | `nl-NL` | "nieuwe opname" |
| Danish | `da-DK` | "start lydoptagelse" |
| Kabyle | `kab` | "bdu asekles" |
| Hindi | `hi-IN` | not supported |
| Bengali | `bn-IN` | not supported |
| Marwari | `mwr` | not supported |
| English | `en-US` | "start recording" |

The skill has more languages. Each one has a folder in [locale/](../locale).
This command lists them:

```bash
ls locale
```

---
[← Prev](index.md) · [Home](index.md) · [Next →](recording.md)

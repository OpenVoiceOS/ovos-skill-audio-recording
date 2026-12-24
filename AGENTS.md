# ovos-skill-audio-recording

An OpenVoiceOS skill that puts `ovos-dinkum-listener` into recording mode and ends that mode.
The listener captures and writes the audio. The skill writes no audio.

## Map

| Path | Content |
| :--- | :--- |
| `__init__.py` | `AudioRecordingSkill`: the intent, the time limit, the stop handling |
| `locale/<lang>/intents/` | `start_recording.intent`, `name.entity`, `name.blacklist` |
| `locale/<lang>/skill.json` | Skill metadata for one language |
| `test/unittests/` | Loader tests and intent registration tests |
| `test/end2end/` | ovoscope tests, golden and negative utterance rows |
| `version.py` | Version block, written by the release workflows |
| `docs/` | User documentation, `docs/check_examples.py` compares it with the source |

## Setup and tests

Unit tests, as `build-tests.yml` and `coverage.yml` run them:

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest test/unittests
```

End-to-end tests, as `ovoscope.yml` runs them:

```bash
uv pip install --python .venv/bin/python --prerelease=allow -e '.[end2end]'
.venv/bin/pytest test/end2end/
```

Lint, as `lint.yml` runs it: `ruff check .`

Docs check: `python3 docs/check_examples.py`

## Rules

- Each locale with an `.intent` file has a `test/end2end/golden_utterances_<lang>.jsonl` file
  (`test/end2end/test_golden_utterances.py`).
- A golden row reaches its intent. A negative row reaches no intent of this skill.
- The routing rate is 0.9 or more (`ovoscope_min_routing_rate` in `pyproject.toml`).
- The `en-US` words of `name.blacklist` reach the intent registration (`test/unittests/test_skill_loading.py`).
- `name.entity` registers once, with no call in the skill code (the same file).
- `en-US` files are necessary (`skill-check.yml`, `fail_on_missing_en_us`).
- Do not edit `version.py`.
- Open pull requests against `dev`.

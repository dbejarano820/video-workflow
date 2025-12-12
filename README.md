# Video Workflow

Turn raw podcast audio into editor-ready timeline guides with AI.

## What It Does

1. **Transcribes** your audio using faster-whisper with precise timestamps
2. **Analyzes** the conversation to identify topics, questions, and key moments
3. **Generates** a detailed editing guide with shot recommendations, B-roll suggestions, and social media clip timestamps

## Quick Start

```bash
# Setup
python3 -m venv venv && source venv/bin/activate
pip install -r scripts/requirements.txt

# Run (in Claude Code)
/timeline-guide audios/my-podcast.m4a
```

## The Timeline Guide

The generated guide gives your editor everything they need:

| Time | Shot | Speaker | Topic | Notes |
|------|------|---------|-------|-------|
| 00:01:23 | FULL | Daniel | Intro | "Welcome to the show" |
| 00:01:45 | REACTION | Luis | — | Nodding, engaged |
| 00:02:10 | 2-SHOT | Both | Guest intro | [B-ROLL: company logo] |

**Shot types:**
- `FULL` - Focus on speaker
- `REACTION` - Show listener's response
- `2-SHOT` - Both speakers in frame
- `CUT` - Remove this section

**Also includes:**
- Chapter markers for all topics discussed
- B-roll suggestions with timestamps
- Best moments for social media clips (with exact timestamps)

## Usage

### Full Workflow

```bash
/timeline-guide audios/episode-42.m4a
```

Transcribes the audio, then generates the timeline guide.

### Skip Transcription

```bash
/timeline-guide audios/episode-42.m4a --skip-transcribe
```

Use an existing transcript from `output/`.

### Transcribe Only

```bash
./venv/bin/python scripts/transcribe.py audios/episode-42.m4a
```

Options: `--model` (tiny/base/small/medium/large-v2/large-v3), `--language` (en/es/etc)

## Requirements

- Python 3.10+
- [Claude Code](https://claude.com/claude-code)
- ~4GB disk space for Whisper models

## License

MIT

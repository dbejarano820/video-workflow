# Video Workflow

AI-powered podcast editing workflow using Claude Code. Transcribes audio with speaker diarization and generates detailed timeline editing guides.

## Features

- **Audio Transcription**: Uses WhisperX for accurate transcription with word-level timestamps
- **Speaker Diarization**: Identifies different speakers using pyannote.audio
- **Timeline Guide Generation**: AI-generated editing guides with shot recommendations, B-roll suggestions, and social media clip timestamps

## Setup

### 1. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r scripts/requirements.txt
```

### 3. Configure environment

```bash
cp .env.example .env
```

Edit `.env` and add your Hugging Face token:

```
HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxx
```

**Required**: Accept the model licenses on Hugging Face:
- [pyannote/segmentation-3.0](https://huggingface.co/pyannote/segmentation-3.0)
- [pyannote/speaker-diarization-3.1](https://huggingface.co/pyannote/speaker-diarization-3.1)

## Usage

### Transcribe Audio

```bash
./venv/bin/python scripts/transcribe.py <audio-file>
```

Options:
- `--model`: Whisper model size (`tiny`, `base`, `small`, `medium`, `large-v2`, `large-v3`). Default: `base`
- `--language`: Language code (e.g., `en`, `es`). Auto-detects if not specified
- `--output-dir`: Output directory for transcript JSON. Default: `output`

Output is saved to `output/<filename>-transcript.json`

### Generate Timeline Guide (Claude Code)

Using the Claude Code slash command:

```bash
# Full workflow (transcribe + generate guide)
/timeline-guide audios/my-podcast.m4a

# Skip transcription if transcript already exists
/timeline-guide audios/my-podcast.m4a --skip-transcribe
```

Output is saved to `output/<filename>-timeline-guide.md`

## Output Format

### Transcript JSON

```json
{
  "audio_file": "audios/podcast.m4a",
  "duration_sec": 2662.24,
  "duration_formatted": "00:44:22",
  "language": "es",
  "segments": [
    {
      "start": 11.07,
      "end": 13.51,
      "start_timecode": "00:00:11.070",
      "end_timecode": "00:00:13.510",
      "duration_sec": 2.44,
      "speaker": "SPEAKER_00",
      "text": "Bueno, Luis, bienvenido, man."
    }
  ]
}
```

### Timeline Guide

The generated markdown guide includes:

- **Episode Information**: Duration, language, speakers
- **Topic Summary**: Chapter markers for all topics discussed
- **Edit Points Table**: Shot-by-shot breakdown with:
  - `Time`: Timestamp
  - `Shot`: FULL, REACTION, 2-SHOT, or CUT
  - `Speaker`: Who is speaking
  - `Topic`: What's being discussed
  - `Notes`: Key quotes, B-roll suggestions
- **B-Roll Suggestions**: Timestamps with footage recommendations
- **Social Media Clips**: Best moments for short-form content
- **Sections to Cut**: Pre-roll, technical breaks, post-roll

## Project Structure

```
video-workflow/
├── .claude/
│   └── commands/
│       └── timeline-guide.md    # Claude Code slash command
├── audios/                      # Input audio files
├── output/                      # Generated transcripts and guides
├── scripts/
│   ├── requirements.txt
│   └── transcribe.py            # Transcription script
├── .env                         # Environment variables (not tracked)
├── .env.example                 # Environment template
└── README.md
```

## Requirements

- Python 3.10+
- [Claude Code](https://claude.com/claude-code) for timeline guide generation
- Hugging Face account (for speaker diarization models)
- ~4GB disk space for Whisper models

## License

MIT

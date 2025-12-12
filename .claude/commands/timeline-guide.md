---
description: Generate podcast editing timeline guide from audio file
argument-hint: [audio-file-path] [--skip-transcribe]
---

# Podcast Timeline Guide Generator

Generate an editing timeline guide for the podcast audio file: **$1**

**Flags provided:** `$2`

## Step 0: Ask User Questions

Before starting the workflow, use the `AskUserQuestion` tool to gather the following information:

### Question 1: Guide Language
Ask what language the timeline guide should be written in.
- Options: "English", "Spanish"

### Question 2: Number of Speakers
Ask how many people are speaking in the podcast.
- Options: "1 (Solo)", "2 (Interview)", "3+  (Panel)"

### Question 3: Speaker Names (if 2+ speakers)
If user selected 2 or more speakers, ask a follow-up question for speaker names/roles.
- This should be a free-form text input where user can provide names like "Daniel (Host), Luis (Guest)"

Store these answers and use them throughout the guide generation:
- Write the guide in the selected language
- Use the speaker names in the Edit Points Table instead of generic "SPEAKER_00"
- Adjust shot recommendations based on number of speakers (e.g., no REACTION shots for solo podcasts)

---

## Step 1: Transcribe

**Check if transcription should be skipped:**

- If `$2` contains `--skip-transcribe`: Skip to reading existing transcript from `output/[episode-name]-transcript.json`
- Otherwise: Run transcription (script auto-saves to `output/`)

### If running transcription:

```bash
./venv/bin/python scripts/transcribe.py "$1"
```

The script automatically saves to `output/[episode-name]-transcript.json`.

### Reading the transcript:

After transcription (or if skipping), read the transcript JSON from `output/[episode-name]-transcript.json` where `[episode-name]` is derived from the audio filename (e.g., `audios/my-podcast.m4a` → `output/my-podcast-transcript.json`).

## Step 2: Analyze Transcript - Topic Extraction

Before generating the guide, you MUST first analyze the ENTIRE transcript to extract ALL topics discussed. Go through every segment and identify:

1. **Every topic shift** - When the conversation moves to a new subject, no matter how brief
2. **Every question asked** - Mark who asked and what the question was about
3. **Every story/anecdote** - Personal experiences shared by speakers
4. **Key statements** - Important quotes, advice, insights, or opinions
5. **Introductions/transitions** - When speakers introduce themselves or transition topics

Create a mental map of the conversation flow. DO NOT skip any part of the transcript. Every minute of content should have at least 1-2 edit points.

## Step 3: Generate Timeline Guide

Using your topic analysis, generate a **Timeline Editing Guide** in Markdown format.

### Edit Points Table - Column Definitions

The table must have these columns with SPECIFIC allowed values:

| Column | Allowed Values | Description |
|--------|----------------|-------------|
| **Time** | `HH:MM:SS` | Single timestamp marking start of this edit point |
| **Shot** | `FULL`, `REACTION`, `2-SHOT`, `CUT` | What camera angle to use |
| **Speaker** | Speaker name or `—` for cuts | Who is speaking/featured |
| **Topic** | Brief topic label | What is being discussed (2-5 words) |
| **Notes** | Description | What's happening, key quote, or edit instruction |

### Shot Type Definitions

- `FULL` - Full screen on the speaker (default for whoever is talking)
- `REACTION` - Show the listener's reaction while other person speaks
- `2-SHOT` - Show both speakers (for greetings, rapid back-and-forth, conclusions)
- `CUT` - Remove this section (dead air, technical issues, off-topic)

### Editing Rules

1. **Frequency**: Create an edit point every 15-30 seconds minimum, or whenever:
   - Topic changes
   - Speaker changes
   - A question is asked
   - An important statement is made
   - 30 seconds of continuous speaking has passed (insert REACTION shot)

2. **30-Second Rule**: Never let one speaker be on FULL shot for more than 30 seconds continuously. Insert a REACTION shot to break it up.

3. **Questions**: When someone asks a question → `FULL` on questioner

4. **Answers**: When answering → `FULL` on answerer, then `REACTION` shots every 20-30 sec

5. **B-Roll moments**: In Notes column, add `[B-ROLL: suggestion]` when a visual would enhance the topic

### Output Format

Create a markdown file **in the language selected by the user** with:

1. **Header**: Episode name, duration, speakers identified (use the names provided by the user)

2. **Topic Summary**: Bulleted list of ALL major topics covered with timestamps (for chapter markers)

3. **Edit Points Table**: The detailed edit-by-edit breakdown following the column definitions above
   - Use speaker names from user input (e.g., "Daniel" instead of "SPEAKER_00")

4. **B-Roll Suggestions**: Consolidated list of all B-Roll opportunities with timestamps and footage ideas

5. **Social Media Clips**: 3-5 best moments for short-form content with exact timestamps and why they'd work

### Quality Checklist

Before saving, verify:
- [ ] Every minute of content has at least 2 edit points
- [ ] No FULL shot on same speaker exceeds 30 seconds without a REACTION
- [ ] All topic changes are captured
- [ ] All questions are marked
- [ ] B-Roll suggestions are specific and actionable

## Step 4: Save the Guide

Save the generated guide to: `output/[episode-name]-timeline-guide.md`

Where `[episode-name]` is derived from the input audio filename.

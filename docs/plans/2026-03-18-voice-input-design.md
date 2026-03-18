# Voice Input Design

**Date:** 2026-03-18

## Goal
Build a local voice input tool for macOS that records audio while a global hotkey is held, transcribes it locally with Whisper, inserts the recognized text into the currently focused system input, and writes both concise speech logs and detailed debug logs. All dependencies should live inside the project directory to support later packaging.

## Requirements
- Trigger recording with a global hotkey.
- Start recording on key press and stop on key release.
- Use local `ffmpeg` for microphone capture.
- Use local Whisper inference for speech-to-text.
- Insert recognized text at the current system cursor position.
- Write a concise speech log and a detailed debug log.
- Keep Python environment, ffmpeg binary, and model files inside the project folder.

## Recommended Approach
Use a Python application with these modules:
- `hotkey`: global press/release detection
- `audio_recorder`: manage `ffmpeg` subprocess and temporary WAV files
- `transcriber`: load local Whisper model with `faster-whisper`
- `text_injector`: type recognized text into the currently focused application
- `logger`: write `logs/speech.log` and `logs/debug.log`
- `config`: centralize all project-local paths and runtime settings

## Directory Layout
```text
cdemo/
├─ main.py
├─ pyproject.toml
├─ .venv/
├─ bin/
│  └─ ffmpeg
├─ models/
│  └─ whisper/
├─ logs/
│  ├─ speech.log
│  └─ debug.log
├─ temp/
│  └─ *.wav
└─ src/
   └─ voice_input/
      ├─ config.py
      ├─ hotkey.py
      ├─ audio_recorder.py
      ├─ transcriber.py
      ├─ text_injector.py
      └─ logger.py
```

## Data Flow
1. User presses the global hotkey.
2. `audio_recorder` starts `ffmpeg` and records to a temporary WAV file.
3. User releases the global hotkey.
4. Recording stops and returns the WAV path.
5. `transcriber` runs local Whisper transcription.
6. `text_injector` inserts recognized text into the focused app.
7. `logger` writes concise and detailed logs.

## Error Handling
- Missing `ffmpeg`: fail fast at startup with a clear error.
- Missing model files: fail fast or on first transcription with a clear error.
- Missing microphone permission: log details and stop the transcription flow.
- Missing accessibility permission: log details and stop text injection.
- Empty transcription: do not inject; log a no-text event.
- Injection failure: log the exception without crashing the program.

## Permissions
The app needs:
- Microphone permission for recording.
- Accessibility permission for typing into the current focused app.

## Logging
### `logs/speech.log`
Record:
- timestamp
- transcription text
- injection success/failure

### `logs/debug.log`
Record:
- hotkey press/release
- ffmpeg command and exit status
- recording duration
- transcription duration
- exceptions and permission-related failures

## Scope
### In scope for v1
- Hold-to-record global hotkey
- Local WAV recording
- Local transcription
- Direct text insertion
- Dual log files
- Project-local dependency paths

### Out of scope for v1
- Tray icon
- Wake word
- Continuous listening
- GUI history panel
- Multi-model UI
- Installer packaging

## Risks
- macOS permission setup may block recording or text injection.
- Some target apps may not accept simple simulated typing equally well.
- Bundling models inside the project increases project size.

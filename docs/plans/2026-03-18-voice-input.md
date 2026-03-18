# Voice Input Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a local macOS voice input tool that records while a global hotkey is held, transcribes locally with Whisper, inserts text into the current focused application, and keeps all dependencies and assets inside the project directory.

**Architecture:** Use a small Python package under `src/voice_input` with focused modules for config, logging, audio recording, transcription, hotkey handling, and text injection. Keep all runtime paths project-local (`.venv`, `bin`, `models`, `logs`, `temp`) and drive the workflow from a thin `main.py` entrypoint.

**Tech Stack:** Python 3.13, pytest, ffmpeg, faster-whisper, pynput, pyautogui

---

### Task 1: Set up project-local package structure and dependency declarations

**Files:**
- Modify: `pyproject.toml:1-7`
- Create: `src/voice_input/__init__.py`
- Create: `src/voice_input/config.py`
- Create: `tests/test_config.py`

**Step 1: Write the failing test**

```python
from pathlib import Path

from voice_input.config import AppConfig


def test_app_config_uses_project_local_paths():
    config = AppConfig.from_project_root(Path("/tmp/demo"))

    assert config.venv_dir == Path("/tmp/demo/.venv")
    assert config.ffmpeg_path == Path("/tmp/demo/bin/ffmpeg")
    assert config.model_dir == Path("/tmp/demo/models/whisper")
    assert config.logs_dir == Path("/tmp/demo/logs")
    assert config.temp_dir == Path("/tmp/demo/temp")
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_config.py::test_app_config_uses_project_local_paths -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'voice_input'`

**Step 3: Write minimal implementation**

```python
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    project_root: Path
    venv_dir: Path
    ffmpeg_path: Path
    model_dir: Path
    logs_dir: Path
    temp_dir: Path

    @classmethod
    def from_project_root(cls, project_root: Path) -> "AppConfig":
        return cls(
            project_root=project_root,
            venv_dir=project_root / ".venv",
            ffmpeg_path=project_root / "bin" / "ffmpeg",
            model_dir=project_root / "models" / "whisper",
            logs_dir=project_root / "logs",
            temp_dir=project_root / "temp",
        )
```

Also update `pyproject.toml` so `pytest` can import from `src` and declare the runtime/test dependencies.

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_config.py::test_app_config_uses_project_local_paths -v`
Expected: PASS

**Step 5: Commit**

```bash
git add pyproject.toml src/voice_input/__init__.py src/voice_input/config.py tests/test_config.py
git commit -m "feat: add project-local voice input config"
```

### Task 2: Add logging setup for speech and debug logs

**Files:**
- Modify: `src/voice_input/config.py`
- Create: `src/voice_input/logger.py`
- Create: `tests/test_logger.py`

**Step 1: Write the failing test**

```python
from pathlib import Path

from voice_input.config import AppConfig
from voice_input.logger import build_log_paths


def test_build_log_paths_returns_project_logs():
    config = AppConfig.from_project_root(Path("/tmp/demo"))

    speech_log, debug_log = build_log_paths(config)

    assert speech_log == Path("/tmp/demo/logs/speech.log")
    assert debug_log == Path("/tmp/demo/logs/debug.log")
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_logger.py::test_build_log_paths_returns_project_logs -v`
Expected: FAIL with `ModuleNotFoundError` or missing function error

**Step 3: Write minimal implementation**

```python
from pathlib import Path

from voice_input.config import AppConfig


def build_log_paths(config: AppConfig) -> tuple[Path, Path]:
    return config.logs_dir / "speech.log", config.logs_dir / "debug.log"
```

Then add logger construction that creates `logs/` and configures one concise logger and one debug logger.

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_logger.py::test_build_log_paths_returns_project_logs -v`
Expected: PASS

**Step 5: Commit**

```bash
git add src/voice_input/config.py src/voice_input/logger.py tests/test_logger.py
git commit -m "feat: add voice input logging setup"
```

### Task 3: Add audio recorder wrapper around project-local ffmpeg

**Files:**
- Modify: `src/voice_input/config.py`
- Create: `src/voice_input/audio_recorder.py`
- Create: `tests/test_audio_recorder.py`

**Step 1: Write the failing test**

```python
from pathlib import Path

from voice_input.audio_recorder import build_ffmpeg_command
from voice_input.config import AppConfig


def test_build_ffmpeg_command_uses_project_local_binary_and_temp_file():
    config = AppConfig.from_project_root(Path("/tmp/demo"))
    output_path = Path("/tmp/demo/temp/sample.wav")

    command = build_ffmpeg_command(config, output_path)

    assert command[0] == "/tmp/demo/bin/ffmpeg"
    assert command[-1] == "/tmp/demo/temp/sample.wav"
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_audio_recorder.py::test_build_ffmpeg_command_uses_project_local_binary_and_temp_file -v`
Expected: FAIL because `audio_recorder.py` or `build_ffmpeg_command` does not exist

**Step 3: Write minimal implementation**

```python
from pathlib import Path

from voice_input.config import AppConfig


def build_ffmpeg_command(config: AppConfig, output_path: Path) -> list[str]:
    return [
        str(config.ffmpeg_path),
        "-y",
        "-f",
        "avfoundation",
        "-i",
        ":0",
        str(output_path),
    ]
```

Then implement a small recorder class that starts and stops the subprocess and ensures `temp/` exists.

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_audio_recorder.py::test_build_ffmpeg_command_uses_project_local_binary_and_temp_file -v`
Expected: PASS

**Step 5: Commit**

```bash
git add src/voice_input/config.py src/voice_input/audio_recorder.py tests/test_audio_recorder.py
git commit -m "feat: add ffmpeg audio recorder"
```

### Task 4: Add local Whisper transcription wrapper

**Files:**
- Modify: `src/voice_input/config.py`
- Create: `src/voice_input/transcriber.py`
- Create: `tests/test_transcriber.py`

**Step 1: Write the failing test**

```python
from pathlib import Path

from voice_input.config import AppConfig
from voice_input.transcriber import build_transcriber_settings


def test_build_transcriber_settings_uses_project_local_model_dir():
    config = AppConfig.from_project_root(Path("/tmp/demo"))

    settings = build_transcriber_settings(config)

    assert settings.model_dir == Path("/tmp/demo/models/whisper")
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_transcriber.py::test_build_transcriber_settings_uses_project_local_model_dir -v`
Expected: FAIL because `transcriber.py` or `build_transcriber_settings` does not exist

**Step 3: Write minimal implementation**

```python
from dataclasses import dataclass
from pathlib import Path

from voice_input.config import AppConfig


@dataclass(frozen=True)
class TranscriberSettings:
    model_dir: Path


def build_transcriber_settings(config: AppConfig) -> TranscriberSettings:
    return TranscriberSettings(model_dir=config.model_dir)
```

Then implement a `WhisperTranscriber` class that loads `faster_whisper.WhisperModel` from the configured local model directory and returns the joined transcript text.

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_transcriber.py::test_build_transcriber_settings_uses_project_local_model_dir -v`
Expected: PASS

**Step 5: Commit**

```bash
git add src/voice_input/config.py src/voice_input/transcriber.py tests/test_transcriber.py
git commit -m "feat: add local whisper transcriber"
```

### Task 5: Add text injector for focused application typing

**Files:**
- Create: `src/voice_input/text_injector.py`
- Create: `tests/test_text_injector.py`

**Step 1: Write the failing test**

```python
from voice_input.text_injector import normalize_text_for_typing


def test_normalize_text_for_typing_strips_outer_whitespace():
    assert normalize_text_for_typing("  hello world  ") == "hello world"
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_text_injector.py::test_normalize_text_for_typing_strips_outer_whitespace -v`
Expected: FAIL because `text_injector.py` or `normalize_text_for_typing` does not exist

**Step 3: Write minimal implementation**

```python
def normalize_text_for_typing(text: str) -> str:
    return text.strip()
```

Then implement a `TextInjector` class that uses `pyautogui.write()` to type the normalized text into the currently focused application and returns a success flag.

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_text_injector.py::test_normalize_text_for_typing_strips_outer_whitespace -v`
Expected: PASS

**Step 5: Commit**

```bash
git add src/voice_input/text_injector.py tests/test_text_injector.py
git commit -m "feat: add text injection module"
```

### Task 6: Add hotkey controller for hold-to-record flow

**Files:**
- Create: `src/voice_input/hotkey.py`
- Create: `tests/test_hotkey.py`

**Step 1: Write the failing test**

```python
from voice_input.hotkey import should_start_recording


def test_should_start_recording_matches_configured_key():
    assert should_start_recording("f8", "f8") is True
    assert should_start_recording("f8", "f9") is False
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_hotkey.py::test_should_start_recording_matches_configured_key -v`
Expected: FAIL because `hotkey.py` or `should_start_recording` does not exist

**Step 3: Write minimal implementation**

```python
def should_start_recording(configured_key: str, pressed_key: str) -> bool:
    return configured_key == pressed_key
```

Then implement a hotkey listener built on `pynput.keyboard.Listener` that calls the recorder on press and the transcription/injection flow on release.

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_hotkey.py::test_should_start_recording_matches_configured_key -v`
Expected: PASS

**Step 5: Commit**

```bash
git add src/voice_input/hotkey.py tests/test_hotkey.py
git commit -m "feat: add hold-to-record hotkey controller"
```

### Task 7: Wire the application flow in the CLI entrypoint

**Files:**
- Modify: `main.py:1-5`
- Create: `tests/test_main.py`

**Step 1: Write the failing test**

```python
from pathlib import Path

from voice_input.config import AppConfig
from main import build_app_config


def test_build_app_config_uses_current_project_root():
    config = build_app_config(Path("/tmp/demo"))

    assert isinstance(config, AppConfig)
    assert config.project_root == Path("/tmp/demo")
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_main.py::test_build_app_config_uses_current_project_root -v`
Expected: FAIL because `build_app_config` does not exist

**Step 3: Write minimal implementation**

```python
from pathlib import Path

from voice_input.config import AppConfig


def build_app_config(project_root: Path | None = None) -> AppConfig:
    root = project_root or Path(__file__).resolve().parent
    return AppConfig.from_project_root(root)
```

Then replace the hello-world `main()` with application bootstrap logic that:
- builds config
- ensures runtime directories exist
- configures logging
- checks local ffmpeg path
- starts the hotkey controller

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_main.py::test_build_app_config_uses_current_project_root -v`
Expected: PASS

**Step 5: Commit**

```bash
git add main.py tests/test_main.py
git commit -m "feat: wire voice input application entrypoint"
```

### Task 8: Add integration-level tests for the end-to-end flow helpers

**Files:**
- Create: `tests/test_workflow.py`
- Modify: `src/voice_input/audio_recorder.py`
- Modify: `src/voice_input/transcriber.py`
- Modify: `src/voice_input/text_injector.py`
- Modify: `src/voice_input/logger.py`

**Step 1: Write the failing test**

```python
from voice_input.logger import summarize_event


def test_summarize_event_reports_successful_injection():
    summary = summarize_event(text="hello", injected=True)

    assert "hello" in summary
    assert "success" in summary.lower()
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_workflow.py::test_summarize_event_reports_successful_injection -v`
Expected: FAIL because `summarize_event` does not exist

**Step 3: Write minimal implementation**

```python
def summarize_event(text: str, injected: bool) -> str:
    state = "success" if injected else "failure"
    return f"transcription={text!r} injection={state}"
```

Then use that helper in the workflow so speech log entries are consistent and testable.

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_workflow.py::test_summarize_event_reports_successful_injection -v`
Expected: PASS

**Step 5: Commit**

```bash
git add tests/test_workflow.py src/voice_input/audio_recorder.py src/voice_input/transcriber.py src/voice_input/text_injector.py src/voice_input/logger.py
git commit -m "test: add workflow helper coverage"
```

### Task 9: Document local dependency layout and manual verification steps

**Files:**
- Modify: `README.md:1-1`

**Step 1: Write the failing test**

There is no automated test for README content. Instead, add a short manual verification checklist covering project-local dependencies and runtime permissions.

**Step 2: Run test to verify it fails**

Run: `pytest -q`
Expected: PASS or unrelated failures only; documentation task has no dedicated failing test

**Step 3: Write minimal implementation**

Add README sections for:
- required local layout (`.venv`, `bin/ffmpeg`, `models/whisper`)
- how to install dependencies into `.venv`
- how to run the app
- macOS permissions needed
- manual smoke test steps

**Step 4: Run test to verify it passes**

Run: `pytest -q`
Expected: PASS

**Step 5: Commit**

```bash
git add README.md
git commit -m "docs: add local setup and smoke test guide"
```

### Task 10: Run full verification before implementation handoff

**Files:**
- Modify: `docs/plans/2026-03-18-voice-input.md`

**Step 1: Write the failing test**

No new test file is needed. This task is for final verification and updating the plan with any deviations discovered during implementation.

**Step 2: Run test to verify it fails**

Run: `pytest -q`
Expected: If anything fails, stop and fix before handoff

**Step 3: Write minimal implementation**

Update the plan notes with any implementation deviations and final manual verification results.

**Implementation notes (2026-03-18)**
- Project-local package layout was added under `src/voice_input`.
- Runtime and test dependencies were installed into the project-local `.venv`.
- The user requested `uv` as the preferred installer going forward; README now documents `uv` commands.
- `python -m pytest tests -q` passes in the worktree with `8 passed`.
- Running `pytest -q` from repo root returned `no tests ran`, so explicit `tests` path execution was used for verification.
- `main.py` now validates project-local `bin/ffmpeg`, creates `logs/` and `temp/`, then starts the hold-to-record controller.
- End-to-end runtime still requires a real local `bin/ffmpeg`, local Whisper model files under `models/whisper`, and macOS permissions before manual smoke testing.

**Step 4: Run test to verify it passes**

Run: `pytest -q`
Expected: PASS

Run: `python main.py`
Expected: App starts, validates local paths, and waits for the configured hotkey

**Step 5: Commit**

```bash
git add docs/plans/2026-03-18-voice-input.md
git commit -m "chore: record final verification results"
```

from pathlib import Path

from voice_input.config import AppConfig
from voice_input.logger import build_log_paths


def test_build_log_paths_returns_project_logs():
    config = AppConfig.from_project_root(Path("/tmp/demo"))

    speech_log, debug_log = build_log_paths(config)

    assert speech_log == Path("/tmp/demo/logs/speech.log")
    assert debug_log == Path("/tmp/demo/logs/debug.log")

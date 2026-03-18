from pathlib import Path

from voice_input.config import AppConfig
from voice_input.transcriber import build_transcriber_settings


def test_build_transcriber_settings_uses_project_local_model_dir():
    config = AppConfig.from_project_root(Path("/tmp/demo"))

    settings = build_transcriber_settings(config)

    assert settings.model_dir == Path("/tmp/demo/models/whisper")

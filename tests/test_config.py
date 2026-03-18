from pathlib import Path

from voice_input.config import AppConfig


def test_app_config_uses_project_local_paths():
    config = AppConfig.from_project_root(Path("/tmp/demo"))

    assert config.venv_dir == Path("/tmp/demo/.venv")
    assert config.ffmpeg_path == Path("/tmp/demo/bin/ffmpeg")
    assert config.model_dir == Path("/tmp/demo/models/whisper")
    assert config.logs_dir == Path("/tmp/demo/logs")
    assert config.temp_dir == Path("/tmp/demo/temp")

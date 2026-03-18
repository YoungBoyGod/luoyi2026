from pathlib import Path

from voice_input.config import AppConfig
from main import build_app_config


def test_build_app_config_uses_current_project_root():
    config = build_app_config(Path("/tmp/demo"))

    assert isinstance(config, AppConfig)
    assert config.project_root == Path("/tmp/demo")

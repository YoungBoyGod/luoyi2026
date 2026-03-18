from pathlib import Path

from voice_input.audio_recorder import build_ffmpeg_command
from voice_input.config import AppConfig


def test_build_ffmpeg_command_uses_project_local_binary_and_temp_file():
    config = AppConfig.from_project_root(Path("/tmp/demo"))
    output_path = Path("/tmp/demo/temp/sample.wav")

    command = build_ffmpeg_command(config, output_path)

    assert command[0] == "/tmp/demo/bin/ffmpeg"
    assert command[-1] == "/tmp/demo/temp/sample.wav"

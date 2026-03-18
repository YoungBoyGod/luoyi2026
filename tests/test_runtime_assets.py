from pathlib import Path

from voice_input.config import AppConfig
from voice_input.runtime_setup import ensure_local_ffmpeg


def test_ensure_local_ffmpeg_creates_binary_in_project(tmp_path: Path):
    ffmpeg_path = tmp_path / "bin" / "ffmpeg"

    result = ensure_local_ffmpeg(ffmpeg_path)

    assert result == ffmpeg_path
    assert ffmpeg_path.exists()
    assert ffmpeg_path.is_file()

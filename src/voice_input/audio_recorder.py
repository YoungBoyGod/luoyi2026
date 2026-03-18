from pathlib import Path
import subprocess
import uuid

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


class AudioRecorder:
    def __init__(self, config: AppConfig) -> None:
        self.config = config
        self.process: subprocess.Popen[str] | None = None
        self.output_path: Path | None = None

    def start(self) -> Path:
        self.config.temp_dir.mkdir(parents=True, exist_ok=True)
        self.output_path = self.config.temp_dir / f"recording-{uuid.uuid4().hex}.wav"
        command = build_ffmpeg_command(self.config, self.output_path)
        self.process = subprocess.Popen(command)
        return self.output_path

    def stop(self) -> Path | None:
        if self.process is None:
            return self.output_path
        self.process.terminate()
        try:
            self.process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait(timeout=5)
        return self.output_path

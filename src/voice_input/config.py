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

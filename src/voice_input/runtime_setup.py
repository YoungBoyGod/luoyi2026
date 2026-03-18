from pathlib import Path
import shutil

from huggingface_hub import snapshot_download
import imageio_ffmpeg


MODEL_REPOS = {
    "tiny": "Systran/faster-whisper-tiny",
    "base": "Systran/faster-whisper-base",
    "small": "Systran/faster-whisper-small",
}


def model_repo_id(model_size: str) -> str:
    try:
        return MODEL_REPOS[model_size]
    except KeyError as exc:
        raise ValueError(f"Unsupported model size: {model_size}") from exc


def ensure_local_ffmpeg(ffmpeg_path: Path) -> Path:
    ffmpeg_path.parent.mkdir(parents=True, exist_ok=True)
    if ffmpeg_path.exists():
        return ffmpeg_path
    source = Path(imageio_ffmpeg.get_ffmpeg_exe())
    shutil.copy2(source, ffmpeg_path)
    ffmpeg_path.chmod(0o755)
    return ffmpeg_path


def ensure_local_model(model_dir: Path, model_size: str = "tiny") -> Path:
    model_dir.parent.mkdir(parents=True, exist_ok=True)
    if model_dir.exists() and any(model_dir.iterdir()):
        return model_dir
    snapshot_download(
        repo_id=model_repo_id(model_size),
        local_dir=str(model_dir),
        local_dir_use_symlinks=False,
    )
    return model_dir

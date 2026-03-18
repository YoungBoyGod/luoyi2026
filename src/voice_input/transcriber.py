from dataclasses import dataclass
from pathlib import Path

from faster_whisper import WhisperModel

from voice_input.config import AppConfig


@dataclass(frozen=True)
class TranscriberSettings:
    model_dir: Path


def build_transcriber_settings(config: AppConfig) -> TranscriberSettings:
    return TranscriberSettings(model_dir=config.model_dir)


class WhisperTranscriber:
    def __init__(self, config: AppConfig) -> None:
        self.settings = build_transcriber_settings(config)
        self._model: WhisperModel | None = None

    def _get_model(self) -> WhisperModel:
        if self._model is None:
            self._model = WhisperModel(str(self.settings.model_dir))
        return self._model

    def transcribe(self, audio_path: Path) -> str:
        segments, _ = self._get_model().transcribe(str(audio_path))
        return " ".join(segment.text.strip() for segment in segments).strip()

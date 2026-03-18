from pathlib import Path

from voice_input.audio_recorder import AudioRecorder
from voice_input.config import AppConfig
from voice_input.hotkey import HoldToRecordController
from voice_input.logger import setup_loggers, summarize_event
from voice_input.runtime_setup import ensure_local_ffmpeg, ensure_local_model
from voice_input.text_injector import TextInjector
from voice_input.transcriber import WhisperTranscriber


def build_app_config(project_root: Path | None = None) -> AppConfig:
    root = project_root or Path(__file__).resolve().parent
    return AppConfig.from_project_root(root)


def main() -> None:
    config = build_app_config()
    config.logs_dir.mkdir(parents=True, exist_ok=True)
    config.temp_dir.mkdir(parents=True, exist_ok=True)

    ensure_local_ffmpeg(config.ffmpeg_path)
    ensure_local_model(config.model_dir)

    speech_logger, debug_logger = setup_loggers(config)
    recorder = AudioRecorder(config)
    transcriber = WhisperTranscriber(config)
    injector = TextInjector()

    def on_press() -> None:
        recorder.start()
        debug_logger.debug("recording_started")

    def on_release() -> None:
        audio_path = recorder.stop()
        if audio_path is None:
            return
        text = transcriber.transcribe(audio_path)
        injected = injector.inject(text)
        speech_logger.info(summarize_event(text, injected))

    controller = HoldToRecordController("f8", on_press, on_release)
    controller.listen()


if __name__ == "__main__":
    main()

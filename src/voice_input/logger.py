import logging
from pathlib import Path

from voice_input.config import AppConfig


def build_log_paths(config: AppConfig) -> tuple[Path, Path]:
    return config.logs_dir / "speech.log", config.logs_dir / "debug.log"


def summarize_event(text: str, injected: bool) -> str:
    state = "success" if injected else "failure"
    return f"transcription={text!r} injection={state}"


def setup_loggers(config: AppConfig) -> tuple[logging.Logger, logging.Logger]:
    config.logs_dir.mkdir(parents=True, exist_ok=True)
    speech_path, debug_path = build_log_paths(config)

    speech_logger = logging.getLogger("voice_input.speech")
    debug_logger = logging.getLogger("voice_input.debug")

    for logger in (speech_logger, debug_logger):
        logger.handlers.clear()
        logger.propagate = False

    speech_logger.setLevel(logging.INFO)
    debug_logger.setLevel(logging.DEBUG)

    speech_handler = logging.FileHandler(speech_path, encoding="utf-8")
    debug_handler = logging.FileHandler(debug_path, encoding="utf-8")
    formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    speech_handler.setFormatter(formatter)
    debug_handler.setFormatter(formatter)
    speech_logger.addHandler(speech_handler)
    debug_logger.addHandler(debug_handler)

    return speech_logger, debug_logger

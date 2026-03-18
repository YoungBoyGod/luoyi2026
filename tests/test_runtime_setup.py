from pathlib import Path

from voice_input.runtime_setup import model_repo_id


def test_model_repo_id_for_tiny_model():
    assert model_repo_id("tiny") == "Systran/faster-whisper-tiny"


def test_model_repo_id_rejects_unknown_model():
    try:
        model_repo_id("unknown")
    except ValueError as exc:
        assert "Unsupported model size" in str(exc)
    else:
        raise AssertionError("Expected ValueError for unknown model size")

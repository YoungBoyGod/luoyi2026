from voice_input.hotkey import should_start_recording


def test_should_start_recording_matches_configured_key():
    assert should_start_recording("f8", "f8") is True
    assert should_start_recording("f8", "f9") is False

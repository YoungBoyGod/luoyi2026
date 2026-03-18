from voice_input.text_injector import normalize_text_for_typing


def test_normalize_text_for_typing_strips_outer_whitespace():
    assert normalize_text_for_typing("  hello world  ") == "hello world"

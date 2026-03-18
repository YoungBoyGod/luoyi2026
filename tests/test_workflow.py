from voice_input.logger import summarize_event


def test_summarize_event_reports_successful_injection():
    summary = summarize_event(text="hello", injected=True)

    assert "hello" in summary
    assert "success" in summary.lower()

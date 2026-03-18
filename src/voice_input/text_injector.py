def normalize_text_for_typing(text: str) -> str:
    return text.strip()


class TextInjector:
    def inject(self, text: str) -> bool:
        normalized = normalize_text_for_typing(text)
        if not normalized:
            return False

        import pyautogui

        pyautogui.write(normalized)
        return True

from collections.abc import Callable
from pynput import keyboard


def should_start_recording(configured_key: str, pressed_key: str) -> bool:
    return configured_key == pressed_key


class HoldToRecordController:
    def __init__(
        self,
        hotkey: str,
        on_press: Callable[[], None],
        on_release: Callable[[], None],
    ) -> None:
        self.hotkey = hotkey
        self.on_press = on_press
        self.on_release = on_release
        self.is_recording = False

    def handle_press(self, key_name: str) -> None:
        if should_start_recording(self.hotkey, key_name) and not self.is_recording:
            self.is_recording = True
            self.on_press()

    def handle_release(self, key_name: str) -> None:
        if should_start_recording(self.hotkey, key_name) and self.is_recording:
            self.is_recording = False
            self.on_release()

    def listen(self) -> None:
        def on_press(key: keyboard.Key | keyboard.KeyCode) -> None:
            name = getattr(key, "name", None) or getattr(key, "char", "")
            self.handle_press(str(name).lower())

        def on_release(key: keyboard.Key | keyboard.KeyCode) -> None:
            name = getattr(key, "name", None) or getattr(key, "char", "")
            self.handle_release(str(name).lower())

        with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
            listener.join()

"""Global hotkey listener using pynput."""

from typing import Callable

from pynput import keyboard


def start_hotkey_listener(hotkey_str: str, on_activate: Callable[[], None]) -> None:
    """
    Block and listen for a global hotkey, invoking a callback when triggered.

    Args:
        hotkey_str: Hotkey string in pynput format (e.g., '<cmd>', '<ctrl>+r').
        on_activate: Callback function invoked each time the hotkey is pressed.
    """
    hotkey = keyboard.HotKey(keyboard.HotKey.parse(hotkey_str), on_activate)

    def on_press(key: keyboard.Key) -> None:
        hotkey.press(listener.canonical(key))

    def on_release(key: keyboard.Key) -> None:
        hotkey.release(listener.canonical(key))

    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()

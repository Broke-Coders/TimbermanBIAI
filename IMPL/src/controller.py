import pydirectinput
import time
import pygetwindow as gw
import ctypes

class TimbermanController:
    def __init__(self, window_title="Timberman"):
        # Set PAUSE to 0 for maximum speed
        pydirectinput.PAUSE = 0
        self.window_title = window_title

    def focus_window(self):
        """Activates and brings the game window to the foreground."""
        try:
            windows = [w for w in gw.getWindowsWithTitle(self.window_title) if w.title == self.window_title]
            if windows:
                win = windows[0]
                # Use Win32 API for reliable window activation
                hwnd = win._hWnd
                ctypes.windll.user32.ShowWindow(hwnd, 5) # SW_SHOW
                ctypes.windll.user32.SetForegroundWindow(hwnd)
                time.sleep(0.5)
                return True
        except Exception as e:
            print(f"Error activating window: {e}")
        return False

    def move_left(self):
        """Simulates left arrow key press."""
        pydirectinput.press('left')

    def move_right(self):
        """Simulates right arrow key press."""
        pydirectinput.press('right')

    def restart_game(self):
        """Triggers game restart sequence by focusing window and pressing Space/Enter."""
        self.focus_window()
        
        # Send keys to restart/start the game
        pydirectinput.press('space')
        time.sleep(0.2)
        pydirectinput.press('enter')
        time.sleep(0.5)
        
        # Backup presses to ensure we pass through menus
        pydirectinput.press('space')
        time.sleep(1.0)

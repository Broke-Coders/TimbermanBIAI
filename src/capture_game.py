import cv2
import numpy as np
from mss import mss
import pygetwindow as gw
import time

def capture_debug():
    # Znajdź okno - bardziej precyzyjne wyszukiwanie
    title = "Timberman"
    all_windows = gw.getWindowsWithTitle(title)
    
    # Filtrujemy, aby nie złapać VS Code (który ma w tytule nazwę projektu/pliku)
    windows = [w for w in all_windows if w.title == title]
    
    if not windows:
        print(f"Nie znaleziono okna o DOKŁADNYM tytule '{title}'")
        print("Dostępne okna z tym słowem:")
        for w in all_windows:
            print(f" - {w.title}")
        return

    win = windows[0]
    win.activate()
    time.sleep(1)

    # Region okna
    region = {
        "top": win.top,
        "left": win.left,
        "width": win.width,
        "height": win.height
    }

    with mss() as sct:
        screenshot = sct.grab(region)
        img = np.array(screenshot)
        cv2.imwrite("game_debug.png", img)
        print(f"Zapisano zrzut ekranu do game_debug.png (Rozmiar: {win.width}x{win.height})")

if __name__ == "__main__":
    capture_debug()

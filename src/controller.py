import pydirectinput
import time

class TimbermanController:
    def __init__(self):
        # Konfiguracja pydirectinput
        pydirectinput.PAUSE = 0.01

    def move_left(self):
        pydirectinput.press('left')

    def move_right(self):
        pydirectinput.press('right')

    def restart_game(self):
        # Wciśnięce spacji/konkretnego klawisza restartu
        pydirectinput.press('space')
        time.sleep(1)

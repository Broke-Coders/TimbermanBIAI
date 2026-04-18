import cv2
import numpy as np
from mss import mss

class TimbermanVision:
    def __init__(self, region=None):
        """
        region: dict z polami {top, left, width, height} określający okno gry
        """
        self.sct = mss()
        self.region = region

    def get_observation(self):
        # 1. Przechwytuwanie obrazu
        screenshot = self.sct.grab(self.region)
        img = np.array(screenshot)
        
        # 2. Przetwarzanie (ROI / Ekstrakcja cech)
        # TODO: Implementacja detekcji punktowej gałęzi
        # Na razie zwracany placeholder (wektor stanu)
        state_vector = np.array([0, 0, 0], dtype=np.float32) 
        return state_vector

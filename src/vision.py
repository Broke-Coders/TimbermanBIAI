import cv2
import numpy as np
from mss import mss
import ctypes

# Enable DPI awareness for Windows to ensure accurate screen capture coordinates
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    ctypes.windll.user32.SetProcessDPIAware()

class TimbermanVision:
    def __init__(self, region=None):
        """
        region: dict with {top, left, width, height} defining the game window area
        """
        self.sct = mss()
        self.region = region

    def get_screenshot(self):
        """Captures the defined region and returns it as a numpy array."""
        screenshot = self.sct.grab(self.region)
        return np.array(screenshot)

    def is_game_over(self):
        """Detects if the Game Over screen is visible."""
        # TODO: Implement game over detection (e.g., pixel color check or template matching)
        img = self.get_screenshot()
        return False

    def get_observation(self):
        """Processes the screenshot and returns the state observation vector."""
        # 1. Capture current frame
        img = self.get_screenshot()
        
        # 2. Process image (ROI / Feature extraction)
        # TODO: Implement branch detection logic
        # Placeholder return for state vector
        state_vector = np.array([0, 0, 0], dtype=np.float32) 
        return state_vector

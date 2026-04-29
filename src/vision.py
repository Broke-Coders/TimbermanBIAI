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
        """Detects if the Game Over screen is visible by checking for specific BGR values."""
        img = self.get_screenshot()
        height, width = img.shape[:2]
        
        # Check coordinates matching debug_game_over.py
        check_y = int(height * 0.45)
        check_x = int(width * 0.5)
        pixel = img[check_y, check_x]
        
        # Target BGR: B:98 G:191 R:233
        # We allow a small tolerance (+/- 10) in case of minor lighting/compression shifts
        target_bgr = [98, 191, 233]
        if (abs(pixel[0] - target_bgr[0]) < 10 and 
            abs(pixel[1] - target_bgr[1]) < 10 and 
            abs(pixel[2] - target_bgr[2]) < 10):
             return True
        return False

    def get_observation(self):
        """Processes the screenshot and returns the state observation vector."""
        img = self.get_screenshot()
        height, width = img.shape[:2]
        
        # Branch detection coordinates (fine-tuned inward/outward)
        # Moved slightly outward from 40/60 to 37.5/62.5
        left_x = int(width * 0.375)
        right_x = int(width * 0.625)
        y_level = int(height * 0.55)
        
        # Player position detection (checking where the character is standing)
        # We sample points at the bottom to see which side is "busier" or has specific colors
        player_y = int(height * 0.85)
        left_player_check = img[player_y, int(width * 0.30)]
        
        # Simplified player position: 0 for Left, 1 for Right
        # Based on average brightness (player is usually darker/more colorful than snow/grass)
        player_pos = 0 if np.mean(left_player_check) < 180 else 1
        
        # Sample branch pixels
        left_branch_pixel = img[y_level, left_x]
        right_branch_pixel = img[y_level, right_x]
        
        def has_branch(pixel):
            # Check if pixel is dark (branch)
            return 1.0 if np.mean(pixel) < 120 else 0.0

        # State vector: [branch_left, branch_right, player_position]
        obs = np.array([
            has_branch(left_branch_pixel),
            has_branch(right_branch_pixel),
            float(player_pos)
        ], dtype=np.float32)
        
        return obs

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
        """Captures the defined region and returns it as a numpy array (BGR)."""
        screenshot = self.sct.grab(self.region)
        img = np.array(screenshot)
        # Drop alpha channel if present (BGRA -> BGR) and ensure memory is contiguous
        if img.shape[2] == 4:
            img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        return img

    def is_game_over(self):
        """Detects if the Game Over screen is visible by checking for specific BGR values."""
        img = self.get_screenshot()
        height, width = img.shape[:2]
        
        # Check coordinates matching debug_game_over.py
        check_y = int(height * 0.45)
        check_x = int(width * 0.5)
        pixel = img[check_y, check_x].astype(int) # Cast to int to prevent uint8 overflow
        
        # Target BGR: B:98 G:191 R:233
        target_bgr = np.array([98, 191, 233], dtype=int)
        
        # Calculate absolute difference
        diff = np.abs(pixel - target_bgr)
        
        # If all channels are within tolerance
        if np.all(diff < 15):
             return True
        return False

    def get_observation(self):
        """Narrow-Vision 3.1: Precision horizontal scan strips (8% width)."""
        img = self.get_screenshot()
        height, width = img.shape[:2]

        # Y-Levels
        upper_y = int(height * 0.45) # Look ahead (i+1)
        lower_y = int(height * 0.65) # Immediate danger (i)
        player_check_y = int(height * 0.76)

        # X-Ranges (8% width, tight to the trunk)
        # Trunk is approx 40%-60%
        l_x1, l_x2 = int(width * 0.32), int(width * 0.40)
        r_x1, r_x2 = int(width * 0.60), int(width * 0.68)

        def check_strip(x1, x2, y, thickness=10, threshold=40):
            """Scans a narrow horizontal strip for black outlines."""
            y1, y2 = max(0, y-thickness), min(height, y+thickness)
            roi = img[y1:y2, x1:x2]
            if roi.size == 0: return 0.0
            # If the darkest pixel is below 40, a foreground object (branch) is detected
            return 1.0 if np.min(roi) < threshold else 0.0

        def get_region_mean(x, y, size=15):
            y1, y2 = max(0, y-size), min(height, y+size)
            x1, x2 = max(0, x-size), min(width, x+size)
            return np.mean(img[y1:y2, x1:x2])

        # 1. Player Position (Relative check at ground level)
        left_player_val = get_region_mean(int(width * 0.34), player_check_y)
        right_player_val = get_region_mean(int(width * 0.66), player_check_y)
        player_pos = 0 if left_player_val < right_player_val else 1

        # 2. Dual-Level Branch Detection (The 5D Vector)
        # Order: [Upper_L, Upper_R, Lower_L, Lower_R, Player_Pos]
        return np.array([
            check_strip(l_x1, l_x2, upper_y), # obs[0]
            check_strip(r_x1, r_x2, upper_y), # obs[1]
            check_strip(l_x1, l_x2, lower_y), # obs[2]
            check_strip(r_x1, r_x2, lower_y), # obs[3]
            float(player_pos)                # obs[4]
        ], dtype=np.float32)

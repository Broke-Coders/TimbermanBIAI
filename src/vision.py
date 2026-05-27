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
        """Full-Height Vision 3.3: Optimized Ground-level to avoid horizon collision."""
        img = self.get_screenshot()
        height, width = img.shape[:2]

        # Y-Levels
        upper_y = int(height * 0.45) # Level i+2 (Red / Highest) - UNCHANGED
        mid_y = int(height * 0.65)   # Level i+1 (Orange / Middle) - UNCHANGED
        ground_y = int(height * 0.70) # Level i (Yellow / Ground) - Adjusted to avoid horizon

        # X-Ranges: Upper (Red) - 8% width
        red_l_x1, red_l_x2 = int(width * 0.32), int(width * 0.40)
        red_r_x1, red_r_x2 = int(width * 0.60), int(width * 0.68)
        
        # X-Ranges: Middle & Ground (Orange/Yellow) - 6.5% width
        ora_l_x1, ora_l_x2 = int(width * 0.335), int(width * 0.40)
        ora_r_x1, ora_r_x2 = int(width * 0.60), int(width * 0.665)

        def check_strip(x1, x2, y, thickness=10, threshold=40, min_density=0.02):
            """
            Scans a horizontal strip for black outlines using pixel density.
            Ignores small noise like sprinkles by requiring a minimum density.
            """
            y1, y2 = max(0, y-thickness), min(height, y+thickness)
            roi = img[y1:y2, x1:x2]
            if roi.size == 0: return 0.0

            # Convert to grayscale for faster thresholding
            gray_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)

            # Binary threshold: pixels darker than 'threshold' become 255 (white)
            _, binary = cv2.threshold(gray_roi, threshold, 255, cv2.THRESH_BINARY_INV)

            # Count pixels that match the "Black Outline" criteria
            dark_pixel_count = cv2.countNonZero(binary)

            # Calculate density (percentage of ROI covered by outline)
            total_pixels = roi.shape[0] * roi.shape[1]
            density = dark_pixel_count / total_pixels

            # Only return 1.0 if the black mass is significant enough to be a branch
            return 1.0 if density > min_density else 0.0


        def get_region_mean(x, y, size=15):
            y1, y2 = max(0, y-size), min(height, y+size)
            x1, x2 = max(0, x-size), min(width, x+size)
            return np.mean(img[y1:y2, x1:x2])

        # 1. Player Position (Relative check)
        left_player_val = get_region_mean(int(width * 0.34), int(height * 0.76))
        right_player_val = get_region_mean(int(width * 0.66), int(height * 0.76))
        player_pos = 0 if left_player_val < right_player_val else 1

        # 2. Triple-Level Branch Detection
        u_l, u_r = check_strip(red_l_x1, red_l_x2, upper_y), check_strip(red_r_x1, red_r_x2, upper_y)
        m_l, m_r = check_strip(ora_l_x1, ora_l_x2, mid_y), check_strip(ora_r_x1, ora_r_x2, mid_y)
        
        # Ground level thickness increased to 10 (matching Orange) for better density detection
        g_l = check_strip(ora_l_x1, ora_l_x2, ground_y, thickness=10)
        g_r = check_strip(ora_r_x1, ora_r_x2, ground_y, thickness=10)

        # 3. Logical Override (Masking):
        if player_pos == 0: # Player is LEFT
            g_l = 0.0
        else:               # Player is RIGHT
            g_r = 0.0

        return np.array([
            u_l, u_r,  # Upper / Red
            m_l, m_r,  # Middle / Orange
            g_l, g_r,  # Ground / Yellow
            float(player_pos)
        ], dtype=np.float32)

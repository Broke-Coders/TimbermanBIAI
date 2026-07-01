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
        # target_bgr = np.array([255, 255, 255], dtype=int)
        target_bgr = np.array([98, 191, 233], dtype=int)

        
        # Calculate absolute difference
        diff = np.abs(pixel - target_bgr)
        
        # If all channels are within tolerance
        if np.all(diff < 15):
             return True
        return False

    def get_observation(self):
        """Wersja Zoptymalizowana: Tylko poziom Czerwony (Upper) i Pomarańczowy (Mid)"""
        img = self.get_screenshot()
        height, width = img.shape[:2]

        # Y-Levels (Zostawiamy tylko dwa górne)
        upper_y = int(height * 0.45) # Level i+2 (Red / Highest)
        mid_y = int(height * 0.63)   # Level i+1 (Orange / Middle) //bylo 0.63
        # mid_y = int(height * 0.62)   # Level i+1 (Orange / Middle)

        # X-Ranges: Upper (Red) - 8% width
        red_l_x1, red_l_x2 = int(width * 0.32), int(width * 0.40)
        red_r_x1, red_r_x2 = int(width * 0.60), int(width * 0.68)
        
        # X-Ranges: Middle (Orange) - 6.5% width
        ora_l_x1, ora_l_x2 = int(width * 0.335), int(width * 0.40)
        ora_r_x1, ora_r_x2 = int(width * 0.60), int(width * 0.665)
        
        # def check_strip(x1, x2, y, thickness=25, threshold=40, min_density=0.02): #bylo potem 25
        # def check_strip(x1, x2, y, thickness=30, threshold=40, min_density=0.015):
        def check_strip(x1, x2, y, thickness=35, threshold=40, min_density=0.02): #bylo 35
            y1, y2 = max(0, y-thickness), min(height, y+thickness)
            roi = img[y1:y2, x1:x2]
            if roi.size == 0: return 0.0

            gray_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
            _, binary = cv2.threshold(gray_roi, threshold, 255, cv2.THRESH_BINARY_INV)
            
            dark_pixel_count = cv2.countNonZero(binary)
            total_pixels = roi.shape[0] * roi.shape[1]
            density = dark_pixel_count / total_pixels

            return 1.0 if density > min_density else 0.0

        # Detekcja gałęzi (Tylko Upper i Mid)
        u_l, u_r = check_strip(red_l_x1, red_l_x2, upper_y), check_strip(red_r_x1, red_r_x2, upper_y)
        m_l, m_r = check_strip(ora_l_x1, ora_l_x2, mid_y), check_strip(ora_r_x1, ora_r_x2, mid_y)

        # Zwracamy wektor 4-elementowy
        return np.array([
            u_l, u_r,  # Upper / Red
            m_l, m_r   # Middle / Orange
        ], dtype=np.float32)

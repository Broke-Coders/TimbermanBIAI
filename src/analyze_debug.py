import cv2
import numpy as np
import os

def analyze_sensors():
    img_path = "test_capture_debug.png"
    if not os.path.exists(img_path):
        print(f"File {img_path} not found")
        return

    img = cv2.imread(img_path)
    height, width = img.shape[:2]

    # These are the same coords as in vision.py (but calculated on the static image)
    left_x, right_x = int(width * 0.35), int(width * 0.65)
    y_level = int(height * 0.63)
    player_y = int(height * 0.74)
    player_x = int(width * 0.34)

    left_pixel = img[y_level, left_x]
    right_pixel = img[y_level, right_x]
    player_pixel = img[player_y, player_x]

    print(f"Image Size: {width}x{height}")
    print(f"Left Sensor ({left_x}, {y_level}): BGR={left_pixel}, Mean={np.mean(left_pixel)}")
    print(f"Right Sensor ({right_x}, {y_level}): BGR={right_pixel}, Mean={np.mean(right_pixel)}")
    print(f"Player Sensor ({player_x}, {player_y}): BGR={player_pixel}, Mean={np.mean(player_pixel)}")

if __name__ == "__main__":
    analyze_sensors()

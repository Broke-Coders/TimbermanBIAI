import cv2
import numpy as np
import pygetwindow as gw
from vision import TimbermanVision
import time

def debug_game_over():
    print("--- GAME OVER SENSOR DEBUGGER ---")
    title = "Timberman"
    windows = [w for w in gw.getWindowsWithTitle(title) if w.title == title]
    
    if not windows:
        print(f"ERROR: Window '{title}' not found.")
        return
    
    win = windows[0]
    region = {"top": win.top, "left": win.left, "width": win.width, "height": win.height}
    vision = TimbermanVision(region=region)
    
    print("Monitoring Game Over sensor... Press Ctrl+C to stop.")
    print("Please DIE in the game and watch the values below.")
    
    try:
        while True:
            img = vision.get_screenshot()
            height, width = img.shape[:2]
            
            # Match the coordinates from vision.py
            check_y = int(height * 0.45)
            check_x = int(width * 0.5)
            pixel = img[check_y, check_x]
            
            # Print BGR values
            print(f"Pixel at sensor (Center-ish): B:{pixel[0]} G:{pixel[1]} R:{pixel[2]} | Game Over: {vision.is_game_over()}", end='\r')
            
            # Small delay to reduce CPU usage
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\nDebug stopped.")

if __name__ == "__main__":
    debug_game_over()

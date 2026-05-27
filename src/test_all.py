import time
import cv2
import numpy as np
import pygetwindow as gw
import os
from controller import TimbermanController
from vision import TimbermanVision

def test_everything():
    print("--- TIMBERMAN AI INTEGRATION TEST ---")
    
    # Get project root to save images in the right place
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    print(f"Project root detected at: {project_root}")
    
    # 1. Window Detection
    title = "Timberman"
    windows = [w for w in gw.getWindowsWithTitle(title) if w.title == title]
    
    if not windows:
        print(f"ERROR: Game window '{title}' not found")
        return
    
    win = windows[0]
    print(f"Found window: '{win.title}'")
    
    # 2. Initialize Controller
    controller = TimbermanController(window_title=title)
    
    # 3. Focus Test
    print("Attempting to focus game window...")
    if controller.focus_window():
        print("Window focused successfully.")
    else:
        print("ERROR: Failed to focus window.")
    
    time.sleep(1)
    
    # Refresh window position after focus (in case of shifts)
    win = [w for w in gw.getWindowsWithTitle(title) if w.title == title][0]
    print(f"Position: ({win.left}, {win.top}), Size: {win.width}x{win.height}")
    
    region = {"top": win.top, "left": win.left, "width": win.width, "height": win.height}
    vision = TimbermanVision(region=region)
    
    # 4. Capture and Debug Visualization
    img = vision.get_screenshot()
    height, width = img.shape[:2]
    
    # Define Full-Height Vision 3.3 visualization
    upper_y = int(height * 0.45) # Red
    mid_y = int(height * 0.65)   # Orange
    ground_y = int(height * 0.70) # Yellow (Adjusted for horizon fix)
    player_check_y = int(height * 0.76) # Ground level for player check
    
    # RED (Highest) - 8% width strips
    red_l_x1, red_l_x2 = int(width * 0.32), int(width * 0.40)
    red_r_x1, red_r_x2 = int(width * 0.60), int(width * 0.68)

    # ORANGE & YELLOW - 6.5% width strips
    ora_l_x1, ora_l_x2 = int(width * 0.335), int(width * 0.40)
    ora_r_x1, ora_r_x2 = int(width * 0.60), int(width * 0.665)
    
    center_pt = (int(width * 0.5), int(height * 0.45))
    size = 10
    g_size = 10 # Ground thickness (increased to match Orange)

    # Draw strips (Upper/Red, Middle/Orange, Ground/Yellow)
    cv2.rectangle(img, (red_l_x1, upper_y-size), (red_l_x2, upper_y+size), (0, 0, 255), 2)
    cv2.rectangle(img, (red_r_x1, upper_y-size), (red_r_x2, upper_y+size), (0, 0, 255), 2)
    cv2.rectangle(img, (ora_l_x1, mid_y-size), (ora_l_x2, mid_y+size), (0, 165, 255), 2) 
    cv2.rectangle(img, (ora_r_x1, mid_y-size), (ora_r_x2, mid_y+size), (0, 165, 255), 2)
    cv2.rectangle(img, (ora_l_x1, ground_y-g_size), (ora_l_x2, ground_y+g_size), (0, 255, 255), 2) 
    cv2.rectangle(img, (ora_r_x1, ground_y-g_size), (ora_r_x2, ground_y+g_size), (0, 255, 255), 2)
    
    cv2.circle(img, center_pt, 5, (255, 0, 0), -1)
    
    # Player check regions
    cv2.rectangle(img, (int(width * 0.34)-15, player_check_y-15), (int(width * 0.34)+15, player_check_y+15), (0, 255, 0), 1)
    cv2.rectangle(img, (int(width * 0.66)-15, player_check_y-15), (int(width * 0.66)+15, player_check_y+15), (0, 255, 0), 1)

    debug_path = os.path.join(project_root, "test_capture_debug.png")
    cv2.imwrite(debug_path, img)
    print(f"Saved debug capture to '{debug_path}'")
    
    # 5. Get Observation Test
    obs = vision.get_observation()
    print(f"Observation (7D):")
    print(f" - Upper [L:{obs[0]}, R:{obs[1]}]")
    print(f" - Middle [L:{obs[2]}, R:{obs[3]}]")
    print(f" - Ground [L:{obs[4]}, R:{obs[5]}]")
    print(f" - Player Pos: {'LEFT' if obs[6]==0 else 'RIGHT'} ({obs[6]})")
    print(f"Game Over Detected: {vision.is_game_over()}")
    print("WARNING: Performing LEFT and RIGHT moves in 2 seconds...")
    time.sleep(2)
    
    print("Action: MOVE LEFT")
    controller.move_left()
    time.sleep(0.5)
    
    print("Action: MOVE RIGHT")
    controller.move_right()
    
    print("\n--- TEST COMPLETE ---")
    print("If the character moved in-game, the pipeline is functional!")

if __name__ == "__main__":
    test_everything()
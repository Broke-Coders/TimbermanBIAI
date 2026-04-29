import time
import cv2
import pygetwindow as gw
from controller import TimbermanController
from vision import TimbermanVision

def test_everything():
    print("--- TIMBERMAN AI INTEGRATION TEST ---")
    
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
    
    # Define points to visualize (matching vision.py adjusted logic)
    left_x, right_x = int(width * 0.375), int(width * 0.625)
    y_level = int(height * 0.55)
    center_pt = (int(width * 0.5), int(height * 0.45))
    player_check_pt = (int(width * 0.30), int(height * 0.85))
    
    # Get pixel values for debugging
    left_pixel = img[y_level, left_x]
    right_pixel = img[y_level, right_x]
    game_over_pixel = img[center_pt[1], center_pt[0]]
    player_pixel = img[player_check_pt[1], player_check_pt[0]]

    # Draw sensors
    cv2.circle(img, (left_x, y_level), 5, (0, 0, 255), -1)   # Red: Left branch
    cv2.circle(img, (right_x, y_level), 5, (0, 0, 255), -1)  # Red: Right branch
    cv2.circle(img, center_pt, 5, (255, 0, 0), -1)          # Blue: Game over
    cv2.circle(img, player_check_pt, 5, (0, 255, 0), -1)    # Green: Player pos
    
    cv2.imwrite("test_capture_debug.png", img)
    print(f"Saved debug capture to 'test_capture_debug.png'")
    print(f"SENSOR DATA (BGR):")
    print(f" - Left Branch Pixel: {left_pixel}")
    print(f" - Right Branch Pixel: {right_pixel}")
    print(f" - Player Pos Pixel: {player_pixel}")
    print(f" - Game Over Pixel: {game_over_pixel}")

    # 5. Get Observation Test
    obs = vision.get_observation()
    print(f"Observation: [Left: {obs[0]}, Right: {obs[1]}, Pos: {obs[2]}]")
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

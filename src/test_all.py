import time
import cv2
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
    
    # Define points to visualize (matching vision.py adjusted logic)
    left_x, right_x = int(width * 0.35), int(width * 0.65)
    y_level = int(height * 0.50)  # Raised back to 50%
    center_pt = (int(width * 0.5), int(height * 0.45))
    player_check_pt = (int(width * 0.34), int(height * 0.74))

    # Define region drawing for debug
    size = 10
    
    # Get values for debugging (using mean of region)
    def get_mean(x, y):
        return np.mean(img[y-size:y+size, x-size:x+size])

    left_val = get_mean(left_x, y_level)
    right_val = get_mean(right_x, y_level)
    player_val = get_mean(player_check_pt[0], player_check_pt[1])
    game_over_pixel = img[center_pt[1], center_pt[0]]

    # Draw sensors (rectangles for regions)
    cv2.rectangle(img, (left_x-size, y_level-size), (left_x+size, y_level+size), (0, 0, 255), 2)
    cv2.rectangle(img, (right_x-size, y_level-size), (right_x+size, y_level+size), (0, 0, 255), 2)
    cv2.circle(img, center_pt, 5, (255, 0, 0), -1)
    cv2.rectangle(img, (player_check_pt[0]-size, player_check_pt[1]-size), (player_check_pt[0]+size, player_check_pt[1]+size), (0, 255, 0), 2)
    
    debug_path = os.path.join(project_root, "test_capture_debug.png")
    cv2.imwrite(debug_path, img)
    print(f"Saved debug capture to '{debug_path}'")
    print(f"SENSOR DATA (Region Mean):")
    print(f" - Left Branch Val: {left_val:.2f} (Branch if < 100)")
    print(f" - Right Branch Val: {right_val:.2f} (Branch if < 100)")
    print(f" - Player Val: {player_val:.2f} (Left if < 160)")
    print(f" - Game Over Pixel BGR: {game_over_pixel}")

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
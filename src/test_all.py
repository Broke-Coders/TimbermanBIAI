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
    
    # 4. Capture Test
    img = vision.get_screenshot()
    cv2.imwrite("test_capture.png", img)
    print(f"Saved test capture to 'test_capture.png' ({img.shape[1]}x{img.shape[0]})")

    # 5. Control Test (Will perform actions in game)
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

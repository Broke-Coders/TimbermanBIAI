import time
import pygetwindow as gw
from vision import TimbermanVision
import numpy as np

def live_test():
    title = "Timberman"
    windows = [w for w in gw.getWindowsWithTitle(title) if w.title == title]
    if not windows:
        print("Nie znaleziono okna gry!")
        return
    
    win = windows[0]
    region = {"top": win.top, "left": win.left, "width": win.width, "height": win.height}
    vision = TimbermanVision(region=region)
    
    print("--- LIVE SENSOR TEST ---")
    print("Graj normalnie strzałkami. Obserwuj konsolę.")
    print("Gdy gałąź wpadnie w sensor, zobaczysz powiadomienie.")
    print("Wciśnij Ctrl+C, aby zakończyć.\n")
    
    try:
        while True:
            img = vision.get_screenshot()
            height, width = img.shape[:2]
            
            upper_y = int(height * 0.45)
            lower_y = int(height * 0.65)
            l_x1, l_x2 = int(width * 0.32), int(width * 0.40)
            r_x1, r_x2 = int(width * 0.60), int(width * 0.68)
            size = 10
            
            def check_strip(x1, x2, y):
                roi = img[y-size:y+size, x1:x2]
                if roi.size == 0: return False
                return np.min(roi) < 40
                
            u_l = "[!] " if check_strip(l_x1, l_x2, upper_y) else "    "
            u_r = " [!]" if check_strip(r_x1, r_x2, upper_y) else "    "
            l_l = "[X] " if check_strip(l_x1, l_x2, lower_y) else "    "
            l_r = " [X]" if check_strip(r_x1, r_x2, lower_y) else "    "
            
            print(f"Upper: {u_l}   {u_r} | Lower: {l_l}   {l_r}", end='\r')
            time.sleep(0.05)
            
    except KeyboardInterrupt:
        print("\nKoniec testu.")

if __name__ == "__main__":
    live_test()

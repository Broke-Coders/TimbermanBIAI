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
            obs = vision.get_observation()
            
            # Mapping from vision.py: 
            # [Upper_L, Upper_R, Mid_L, Mid_R, Ground_L, Ground_R, Player_Pos]
            u_l = "[!] " if obs[0] == 1.0 else "    "
            u_r = " [!]" if obs[1] == 1.0 else "    "
            m_l = "[X] " if obs[2] == 1.0 else "    "
            m_r = " [X]" if obs[3] == 1.0 else "    "
            g_l = "[#] " if obs[4] == 1.0 else "    "
            g_r = " [#]" if obs[5] == 1.0 else "    "
            p_pos = "LEFT " if obs[6] == 0.0 else "RIGHT"
            
            print(f"Upper: {u_l}{u_r} | Mid: {m_l}{m_r} | Ground: {g_l}{g_r} | Player: {p_pos}", end='\r')
            time.sleep(0.05)
            
    except KeyboardInterrupt:
        print("\nKoniec testu.")

if __name__ == "__main__":
    live_test()

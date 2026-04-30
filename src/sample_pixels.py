import cv2
import numpy as np

def sample_grid():
    img = cv2.imread("test_capture.png")
    if img is None: return
    
    # Sample a column on the left where branches appear
    x = int(img.shape[1] * 0.35)
    for y in range(200, 500, 20):
        pixel = img[y, x]
        print(f"y={y}, BGR={pixel}, Mean={np.mean(pixel)}")

if __name__ == "__main__":
    sample_grid()

import os
import math
from PIL import Image

def find_circles_original():
    # Use the original background copied from Sanctuary-Watchface
    path = r"c:\programming\Sanctuary-Watchface\resources-round-454x454\drawables\diablo_background.png"
    if not os.path.exists(path):
        print("Error: original background image not found")
        return
        
    img = Image.open(path).convert("L")
    w, h = img.size
    print(f"Original image size: {w}x{h}")
    
    # Let's search for circles of radius r in [50..100]
    best_left = None
    best_right = None
    max_score_left = -1e9
    max_score_right = -1e9
    
    for r in range(50, 80, 2):
        for cx in range(int(w * 0.20), int(w * 0.32), 2):
            for cy in range(int(h * 0.60), int(h * 0.72), 2):
                score = measure_circle_score(img, cx, cy, r)
                if score > max_score_left:
                    max_score_left = score
                    best_left = (cx, cy, r)
                    
        for cx in range(int(w * 0.68), int(w * 0.80), 2):
            for cy in range(int(h * 0.60), int(h * 0.72), 2):
                score = measure_circle_score(img, cx, cy, r)
                if score > max_score_right:
                    max_score_right = score
                    best_right = (cx, cy, r)
                    
    print(f"Left circle: Center=({best_left[0]/w:.3f}, {best_left[1]/h:.3f}), Radius={best_left[2]/w:.3f}")
    print(f"Right circle: Center=({best_right[0]/w:.3f}, {best_right[1]/h:.3f}), Radius={best_right[2]/w:.3f}")

def measure_circle_score(img, cx, cy, r):
    bezel_sum = 0
    bezel_count = 0
    inner_sum = 0
    inner_count = 0
    
    for x in range(cx - r - 5, cx + r + 5, 2):
        for y in range(cy - r - 5, cy + r + 5, 2):
            dx = x - cx
            dy = y - cy
            dist = math.sqrt(dx*dx + dy*dy)
            
            if dist < r - 8:
                inner_sum += img.getpixel((x, y))
                inner_count += 1
            elif dist >= r - 4 and dist <= r + 4:
                bezel_sum += img.getpixel((x, y))
                bezel_count += 1
                
    if bezel_count == 0 or inner_count == 0:
        return -1e9
        
    bezel_avg = bezel_sum / bezel_count
    inner_avg = inner_sum / inner_count
    
    return bezel_avg - inner_avg

if __name__ == "__main__":
    find_circles_original()

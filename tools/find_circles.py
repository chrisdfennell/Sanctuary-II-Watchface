import os
import math
from PIL import Image

def find_circles():
    path = r"C:\Users\christopher.fennell\.gemini\antigravity-ide\brain\5fb381a4-8f04-41da-862f-ce94c4fb6769\diablo_background_exact_1781405207326.png"
    if not os.path.exists(path):
        print("Error: image not found")
        return
        
    img = Image.open(path).convert("L") # convert to grayscale
    w, h = img.size
    
    # We want to find:
    # 1. Left dial: centered around y = 0.50, x = 0.30 - 0.40
    # 2. Right dial: centered around y = 0.50, x = 0.60 - 0.70
    # 3. Bottom-left globe: centered around y = 0.65 - 0.75, x = 0.35 - 0.48
    # 4. Bottom-right globe: centered around y = 0.65 - 0.75, x = 0.52 - 0.65
    
    # Let's define the radius of the dials.
    # From the watch face layout, the radius is about 12% - 15% of the width (approx 120 - 150 pixels on 1024x1024 canvas).
    # Let's search for circles of radius r in [110, 120, 130, 140, 150].
    # A circle bezel has bright pixels at radius r, and dark pixels inside (radius < r - 10) and outside.
    
    best_left = None
    best_right = None
    best_botleft = None
    best_botright = None
    
    max_score_left = -1e9
    max_score_right = -1e9
    max_score_botleft = -1e9
    max_score_botright = -1e9
    
    # To be fast, we sample pixels or scan with a step of 2
    for r in [110, 120, 130, 140]:
        # Left dial search space
        for cx in range(int(w * 0.30), int(w * 0.42), 4):
            for cy in range(int(h * 0.44), int(h * 0.56), 4):
                score = measure_circle_score(img, cx, cy, r)
                if score > max_score_left:
                    max_score_left = score
                    best_left = (cx, cy, r)
                    
        # Right dial search space
        for cx in range(int(w * 0.58), int(w * 0.70), 4):
            for cy in range(int(h * 0.44), int(h * 0.56), 4):
                score = measure_circle_score(img, cx, cy, r)
                if score > max_score_right:
                    max_score_right = score
                    best_right = (cx, cy, r)
                    
        # Bottom-left search space
        for cx in range(int(w * 0.38), int(w * 0.48), 4):
            for cy in range(int(h * 0.62), int(h * 0.74), 4):
                score = measure_circle_score(img, cx, cy, r)
                if score > max_score_botleft:
                    max_score_botleft = score
                    best_botleft = (cx, cy, r)
                    
        # Bottom-right search space
        for cx in range(int(w * 0.52), int(w * 0.62), 4):
            for cy in range(int(h * 0.62), int(h * 0.74), 4):
                score = measure_circle_score(img, cx, cy, r)
                if score > max_score_botright:
                    max_score_botright = score
                    best_botright = (cx, cy, r)
                    
    print(f"Left Dial: Center=({best_left[0]/w:.3f}, {best_left[1]/h:.3f}), Radius={best_left[2]/w:.3f}")
    print(f"Right Dial: Center=({best_right[0]/w:.3f}, {best_right[1]/h:.3f}), Radius={best_right[2]/w:.3f}")
    print(f"Bottom-Left Globe: Center=({best_botleft[0]/w:.3f}, {best_botleft[1]/h:.3f}), Radius={best_botleft[2]/w:.3f}")
    print(f"Bottom-Right Globe: Center=({best_botright[0]/w:.3f}, {best_botright[1]/h:.3f}), Radius={best_botright[2]/w:.3f}")

def measure_circle_score(img, cx, cy, r):
    # Score a circle at cx, cy with radius r.
    # We want high brightness at radius r (bezel) and low brightness inside (fluid/black).
    # Inner region: radius < r - 15
    # Outer bezel region: r - 5 <= radius <= r + 5
    # Score = (average brightness of bezel) - (average brightness of inner region)
    
    bezel_sum = 0
    bezel_count = 0
    inner_sum = 0
    inner_count = 0
    
    # We check a bounding box around the circle
    for x in range(cx - r - 10, cx + r + 10, 4):
        for y in range(cy - r - 10, cy + r + 10, 4):
            dx = x - cx
            dy = y - cy
            dist = math.sqrt(dx*dx + dy*dy)
            
            if dist < r - 15:
                inner_sum += img.getpixel((x, y))
                inner_count += 1
            elif dist >= r - 8 and dist <= r + 8:
                bezel_sum += img.getpixel((x, y))
                bezel_count += 1
                
    if bezel_count == 0 or inner_count == 0:
        return -1e9
        
    bezel_avg = bezel_sum / bezel_count
    inner_avg = inner_sum / inner_count
    
    return bezel_avg - inner_avg

if __name__ == "__main__":
    find_circles()

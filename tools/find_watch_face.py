import os
import math
from PIL import Image

def find_watch_face():
    path = r"C:\Users\christopher.fennell\.gemini\antigravity-ide\brain\5fb381a4-8f04-41da-862f-ce94c4fb6769\media__1781404447735.png"
    if not os.path.exists(path):
        print("Error: media image not found")
        return
        
    img = Image.open(path).convert("L")
    w, h = img.size
    print(f"Uploaded photo size: {w}x{h}")
    
    # We expect the watch face to be roughly in the center, radius around 20% to 40% of the image size
    # Let's search for center (cx, cy) and radius r
    best_circle = None
    max_score = -1e9
    
    # Let's search with a step of 4 for speed
    for r in range(int(w * 0.20), int(w * 0.40), 8):
        for cx in range(int(w * 0.40), int(w * 0.60), 8):
            for cy in range(int(h * 0.40), int(h * 0.60), 8):
                score = measure_watch_circle(img, cx, cy, r)
                if score > max_score:
                    max_score = score
                    best_circle = (cx, cy, r)
                    
    print(f"Detected watch face: Center=({best_circle[0]}, {best_circle[1]}), Radius={best_circle[2]}")
    
    # Let's crop the watch face to a square and save it
    # We will expand the crop slightly to include the bezel if needed, but exactly at best_circle is the screen
    cx, cy, r = best_circle
    original_rgb = Image.open(path).convert("RGB")
    cropped = original_rgb.crop((cx - r, cy - r, cx + r, cy + r))
    cropped_resized = cropped.resize((1024, 1024), Image.Resampling.LANCZOS)
    
    out_path = r"C:\Users\christopher.fennell\.gemini\antigravity-ide\brain\5fb381a4-8f04-41da-862f-ce94c4fb6769\cropped_watch_face.png"
    cropped_resized.save(out_path)
    print(f"Saved cropped watch face to {out_path}")

def measure_watch_circle(img, cx, cy, r):
    # The watch screen is dark, the metal inner bezel is bright, the glass screen boundary has high gradient
    # Score based on: bezel average brightness - screen edge average brightness
    # Screen inner region (radius < r - 15) should be dark
    # Screen outer bezel (r <= radius <= r + 10) should be bright
    
    bezel_sum = 0
    bezel_count = 0
    inner_sum = 0
    inner_count = 0
    
    for x in range(cx - r - 10, cx + r + 10, 8):
        for y in range(cy - r - 10, cy + r + 10, 8):
            dx = x - cx
            dy = y - cy
            dist = math.sqrt(dx*dx + dy*dy)
            
            if dist < r - 15:
                inner_sum += img.getpixel((x, y))
                inner_count += 1
            elif dist >= r and dist <= r + 10:
                bezel_sum += img.getpixel((x, y))
                bezel_count += 1
                
    if bezel_count == 0 or inner_count == 0:
        return -1e9
        
    return (bezel_sum / bezel_count) - (inner_sum / inner_count)

if __name__ == "__main__":
    find_watch_face()

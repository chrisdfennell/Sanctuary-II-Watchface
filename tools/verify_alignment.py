import os
from PIL import Image, ImageDraw

def verify():
    path = r"c:\programming\Sanctuary-II-Watchface\resources-round-454x454\drawables\diablo_background.png"
    if not os.path.exists(path):
        print("Error: background image not found")
        return
        
    img = Image.open(path).convert("RGBA")
    w, h = img.size
    print(f"Background size: {w}x{h}")
    
    draw = ImageDraw.Draw(img)
    
    # Coordinates from our code:
    # globeR = 0.100 * w
    # leftDialX = 0.315 * w, dialY = 0.500 * h
    # rightDialX = 0.685 * w, dialY = 0.500 * h
    # leftOrbX = 0.405 * w, orbY = 0.666 * h
    # rightOrbX = 0.595 * w, orbY = 0.666 * h
    
    globeR = int(w * 0.100)
    leftDialX = int(w * 0.315)
    rightDialX = int(w * 0.685)
    dialY = int(h * 0.500)
    
    leftOrbX = int(w * 0.405)
    rightOrbX = int(w * 0.595)
    orbY = int(h * 0.666)
    
    # Draw green outlines for the code circles
    for cx, cy, r in [
        (leftDialX, dialY, globeR),
        (rightDialX, dialY, globeR),
        (leftOrbX, orbY, globeR),
        (rightOrbX, orbY, globeR)
    ]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(0, 255, 0, 255), width=2)
        
    out_path = r"C:\Users\christopher.fennell\.gemini\antigravity-ide\brain\5fb381a4-8f04-41da-862f-ce94c4fb6769\verify_alignment.png"
    img.save(out_path)
    print(f"Saved alignment check to {out_path}")

if __name__ == "__main__":
    verify()

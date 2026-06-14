import os
from PIL import Image, ImageDraw

def draw_grid():
    src_path = r"C:\Users\christopher.fennell\.gemini\antigravity-ide\brain\5fb381a4-8f04-41da-862f-ce94c4fb6769\diablo_background_exact_1781405207326.png"
    
    if not os.path.exists(src_path):
        print(f"Error: Source image not found at {src_path}")
        return
        
    img = Image.open(src_path).convert("RGB")
    w, h = img.size
    
    draw = ImageDraw.Draw(img)
    
    # Draw horizontal grid lines every 5%
    for y_pct in range(5, 100, 5):
        y = int(h * y_pct / 100)
        draw.line([(0, y), (w, y)], fill=(0, 255, 0), width=1)
        draw.text((5, y + 2), f"{y_pct}%", fill=(0, 255, 0))
        
    # Draw vertical grid lines every 5%
    for x_pct in range(5, 100, 5):
        x = int(w * x_pct / 100)
        draw.line([(x, 0), (x, h)], fill=(0, 255, 0), width=1)
        draw.text((x + 2, 5), f"{x_pct}%", fill=(0, 255, 0))
        
    # Draw center lines in red
    draw.line([(w // 2, 0), (w // 2, h)], fill=(255, 0, 0), width=2)
    draw.line([(0, h // 2), (w, h // 2)], fill=(255, 0, 0), width=2)
    
    out_path = r"C:\Users\christopher.fennell\.gemini\antigravity-ide\brain\5fb381a4-8f04-41da-862f-ce94c4fb6769\grid_overlay.png"
    img.save(out_path)
    print(f"Saved grid overlay to {out_path}")

if __name__ == "__main__":
    draw_grid()

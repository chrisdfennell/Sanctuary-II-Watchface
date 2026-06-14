import os
import sys
import math
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

def generate_all_backgrounds():
    src_path = r"C:\Users\christopher.fennell\.gemini\antigravity-ide\brain\5fb381a4-8f04-41da-862f-ce94c4fb6769\gothic_stone_clean_1781405603734.png"
    
    if not os.path.exists(src_path):
        print(f"Error: Source image not found at {src_path}", file=sys.stderr)
        sys.exit(1)
        
    print(f"Loading source image from {src_path}...")
    src_img = Image.open(src_path).convert("RGB")
    
    # We will do all high-res drawing on a 1024x1024 canvas, then scale down
    canvas_size = 1024
    base_img = src_img.resize((canvas_size, canvas_size), Image.Resampling.LANCZOS)
    draw = ImageDraw.Draw(base_img)
    
    cx, cy = canvas_size / 2, canvas_size / 2
    R = canvas_size / 2
    
    # 1. Draw 3D recessed circular pockets in the background image
    globeR = int(canvas_size * 0.100) # 10% radius
    leftDialX = int(canvas_size * 0.315)
    rightDialX = int(canvas_size * 0.685)
    dialY = int(canvas_size * 0.500)
    
    leftOrbX = int(canvas_size * 0.405)
    rightOrbX = int(canvas_size * 0.595)
    orbY = int(canvas_size * 0.666)
    
    for dcx, dcy in [(leftDialX, dialY), (rightDialX, dialY), (leftOrbX, orbY), (rightOrbX, orbY)]:
        # Draw black circular pocket
        draw.ellipse([dcx - globeR, dcy - globeR, dcx + globeR, dcy + globeR], fill=(10, 10, 10))
        # Draw a subtle dark outline for depth shadow
        draw.ellipse([dcx - globeR, dcy - globeR, dcx + globeR, dcy + globeR], outline=(5, 5, 5), width=2)
        
    # 2. Draw outer tick marks (60 minute ticks)
    for i in range(60):
        angle = i * (2 * math.pi / 60)
        sin_a = math.sin(angle)
        cos_a = math.cos(angle)
        
        # Every 5th tick is longer and thicker
        if i % 5 == 0:
            r1 = R * 0.94
            r2 = R * 0.98
            color = (160, 140, 140)
            width = 3
        else:
            r1 = R * 0.96
            r2 = R * 0.98
            color = (80, 80, 80)
            width = 1
            
        x1 = cx + r1 * sin_a
        y1 = cy - r1 * cos_a
        x2 = cx + r2 * sin_a
        y2 = cy - r2 * cos_a
        draw.line([(x1, y1), (x2, y2)], fill=color, width=width)
        
    # 3. Draw outer minute labels (05, 10, ..., 60) next to the ticks
    try:
        font = ImageFont.truetype("arial.ttf", 18)
    except Exception:
        font = ImageFont.load_default()
        
    for h_idx in range(1, 13):
        angle = h_idx * (2 * math.pi / 12)
        sin_a = math.sin(angle)
        cos_a = math.cos(angle)
        
        # Draw text centered at radius 0.91 * R
        tx = cx + R * 0.91 * sin_a
        ty = cy - R * 0.91 * cos_a
        
        label = f"{h_idx * 5:02d}"
        if label == "65": label = "05"
        
        # Get text bounding box for proper centering
        bbox = draw.textbbox((0, 0), label, font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        
        draw.text((tx - tw / 2, ty - th / 2), label, fill=(120, 100, 100), font=font)
        
    # 4. Draw inward-pointing hour points (sword points)
    # Style: red fill with silver outline
    for h_idx in range(12):
        angle = h_idx * (2 * math.pi / 12)
        sin_a = math.sin(angle)
        cos_a = math.cos(angle)
        
        # Direction and orthogonal vectors
        dx, dy = sin_a, -cos_a
        ox, oy = -dy, dx
        
        # Tip and base positions
        if h_idx == 0:
            # 12 o'clock is a large double point
            tip_r = R * 0.77
            base_r = R * 0.93
            width_px = 24
            
            p_tip = (cx + tip_r * dx, cy + tip_r * dy)
            p_base_l = (cx + base_r * dx - width_px * ox, cy + base_r * dy - width_px * oy)
            p_base_r = (cx + base_r * dx + width_px * ox, cy + base_r * dy + width_px * oy)
            
            # Draw double points
            draw.polygon([p_tip, p_base_l, p_base_r], fill=(138, 8, 8), outline=(220, 220, 220))
            # Inner details
            p_inner_tip = (cx + (tip_r + 15) * dx, cy + (tip_r + 15) * dy)
            draw.line([p_tip, (cx + base_r * dx, cy + base_r * dy)], fill=(255, 255, 255), width=2)
        else:
            # Other hours
            is_main = h_idx in [3, 6, 9]
            tip_r = R * 0.81 if is_main else R * 0.84
            base_r = R * 0.93
            width_px = 14 if is_main else 10
            
            p_tip = (cx + tip_r * dx, cy + tip_r * dy)
            p_base_l = (cx + base_r * dx - width_px * ox, cy + base_r * dy - width_px * oy)
            p_base_r = (cx + base_r * dx + width_px * ox, cy + base_r * dy + width_px * oy)
            
            draw.polygon([p_tip, p_base_l, p_base_r], fill=(138, 8, 8), outline=(200, 200, 200))
            # Inner highlight spine
            draw.line([p_tip, (cx + (base_r - 10) * dx, cy + (base_r - 10) * dy)], fill=(255, 100, 100), width=1)
            
    # Define the Garmin 64-color palette
    palette_img = Image.new("P", (1, 1))
    palette_data = []
    for r in [0, 85, 170, 255]:
        for g in [0, 85, 170, 255]:
            for b in [0, 85, 170, 255]:
                palette_data.extend([r, g, b])
    palette_data.extend([0, 0, 0] * (256 - 64))
    palette_img.putpalette(palette_data)
    
    targets = [
        {"name": "260x260_MIP", "size": 260, "dest_dir": r"c:\programming\Sanctuary-II-Watchface\resources-round-260x260\drawables", "is_amoled": False},
        {"name": "280x280_MIP", "size": 280, "dest_dir": r"c:\programming\Sanctuary-II-Watchface\resources-round-280x280\drawables", "is_amoled": False},
        {"name": "416x416_AMOLED", "size": 416, "dest_dir": r"c:\programming\Sanctuary-II-Watchface\resources-round-416x416\drawables", "is_amoled": True},
        {"name": "454x454_AMOLED", "size": 454, "dest_dir": r"c:\programming\Sanctuary-II-Watchface\resources-round-454x454\drawables", "is_amoled": True}
    ]
    
    for target in targets:
        size = target["size"]
        dest_dir = target["dest_dir"]
        is_amoled = target["is_amoled"]
        os.makedirs(dest_dir, exist_ok=True)
        
        print(f"Downscaling and optimizing background for {target['name']}...")
        
        # Downscale from high-res 1024 canvas
        img = base_img.resize((size, size), Image.Resampling.LANCZOS)
        
        # Apply radial dark mask (vignette)
        mask = Image.new("L", (size, size), 0)
        mask_draw = ImageDraw.Draw(mask)
        mcx, mcy = size / 2, size / 2
        for r_offset in range(int(size / 2) + 1):
            val = int(255 * (r_offset / (size / 2)) ** 1.6)
            if val > 255: val = 255
            mask_draw.ellipse([mcx - r_offset, mcy - r_offset, mcx + r_offset, mcy + r_offset], outline=val)
            
        mask = mask.filter(ImageFilter.GaussianBlur(12))
        black_img = Image.new("RGB", (size, size), (0, 0, 0))
        processed = Image.composite(img, black_img, mask)
        
        if is_amoled:
            enhancer = ImageEnhance.Contrast(processed)
            processed = enhancer.enhance(1.15)
            
            out_path = os.path.join(dest_dir, "diablo_background.png")
            processed.save(out_path, format="PNG")
            print(f"Saved optimized AMOLED background to {out_path}")
        else:
            enhancer = ImageEnhance.Contrast(processed)
            processed = enhancer.enhance(1.4)
            enhancer = ImageEnhance.Brightness(processed)
            processed = enhancer.enhance(1.35)
            
            quantized = processed.quantize(palette=palette_img, dither=0)
            
            out_path = os.path.join(dest_dir, "diablo_background.png")
            quantized.save(out_path, format="PNG")
            print(f"Saved optimized MIP background to {out_path}")
            
if __name__ == "__main__":
    generate_all_backgrounds()

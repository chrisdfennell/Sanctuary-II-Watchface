import os
import sys
from PIL import Image

def generate_store_assets():
    hero_src = r"C:\Users\christopher.fennell\.gemini\antigravity-ide\brain\5fb381a4-8f04-41da-862f-ce94c4fb6769\sanctuary_hero_ii_new_1781405463863.png"
    cover_src = r"C:\Users\christopher.fennell\.gemini\antigravity-ide\brain\5fb381a4-8f04-41da-862f-ce94c4fb6769\sanctuary_cover_ii_new_1781405474981.png"
    screen_454_src = r"C:\Users\christopher.fennell\.gemini\antigravity-ide\brain\5fb381a4-8f04-41da-862f-ce94c4fb6769\screen_active_454.png"
    screen_260_src = r"C:\Users\christopher.fennell\.gemini\antigravity-ide\brain\5fb381a4-8f04-41da-862f-ce94c4fb6769\screen_active_260.png"
    
    assets_dir = r"c:\programming\Sanctuary-II-Watchface\assets"
    os.makedirs(assets_dir, exist_ok=True)
    
    # 1. Hero Image (1440x720 JPEG)
    if os.path.exists(hero_src):
        print(f"Resizing Hero image to 1440x720...")
        img = Image.open(hero_src).convert("RGB")
        img_resized = img.resize((1440, 720), Image.Resampling.LANCZOS)
        out_path = os.path.join(assets_dir, "sanctuary_hero_1440x720.jpg")
        img_resized.save(out_path, format="JPEG", quality=90)
        # Also save as sanctuary_hero.png
        img_resized.save(os.path.join(assets_dir, "sanctuary_hero.png"), format="PNG")
        print(f"Saved Hero image to {out_path}")
        
    # 2. Cover Image (500x500 JPEG)
    if os.path.exists(cover_src):
        print(f"Resizing Cover image to 500x500...")
        img = Image.open(cover_src).convert("RGB")
        img_resized = img.resize((500, 500), Image.Resampling.LANCZOS)
        out_path = os.path.join(assets_dir, "sanctuary_cover_500x500.jpg")
        img_resized.save(out_path, format="JPEG", quality=90)
        # Also save as sanctuary_cover.png
        img_resized.save(os.path.join(assets_dir, "sanctuary_cover.png"), format="PNG")
        print(f"Saved Cover image to {out_path}")
        
    # 3. Device 24-bit Icon (128x128 PNG)
    if os.path.exists(screen_454_src):
        print(f"Generating 24-bit device icon...")
        img = Image.open(screen_454_src).convert("RGBA")
        img_resized = img.resize((128, 128), Image.Resampling.LANCZOS)
        out_path = os.path.join(assets_dir, "device_24bit_128x128.png")
        img_resized.save(out_path, format="PNG")
        print(f"Saved 24-bit device icon to {out_path}")
        
    # 4. Device 64-color Icon (128x128 PNG)
    if os.path.exists(screen_260_src):
        print(f"Generating 64-color device icon...")
        img = Image.open(screen_260_src).convert("RGBA")
        img_resized = img.resize((128, 128), Image.Resampling.LANCZOS)
        out_path = os.path.join(assets_dir, "device_64color_128x128.png")
        img_resized.save(out_path, format="PNG")
        print(f"Saved 64-color device icon to {out_path}")

if __name__ == "__main__":
    generate_store_assets()

import os
from PIL import Image

def check():
    path = r"C:\Users\christopher.fennell\.gemini\antigravity-ide\brain\5fb381a4-8f04-41da-862f-ce94c4fb6769\diablo_background_exact_1781405207326.png"
    if os.path.exists(path):
        img = Image.open(path)
        print(f"Size: {img.size}")
    else:
        print("Not found")

if __name__ == "__main__":
    check()

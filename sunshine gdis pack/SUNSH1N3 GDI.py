import ctypes
import random
import time
import os
from PIL import Image, ImageWin

user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32

IMG_PATH = r"C:\Users\PC\Downloads\sunshine gdis pack\fibipazz.jpeg" 
PHRASES = ["ларп 333", "SUNSH1N3", "l0l g3t haxxed by SUNSH1N3", "ну тип ты взломан и тд"]


class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

def run_gdi():
    if not os.path.exists(IMG_PATH):
        print(f"лошок файл не найдепн: {IMG_PATH}")
        return

    
    sw = user32.GetSystemMetrics(0)
    sh = user32.GetSystemMetrics(1)

    
    img = Image.open(IMG_PATH).convert("RGB")
    
    img.thumbnail((150, 150), Image.Resampling.LANCZOS)
    img_w, img_h = img.size

    print("выаиьтьвыатьвыатьы")

    try:
        while True:
            hdc = user32.GetDC(0)
            
            
            text = random.choice(PHRASES)
            gdi32.SetBkMode(hdc, 1)
            gdi32.SetTextColor(hdc, random.randint(0, 0xFFFFFF))
            gdi32.TextOutA(hdc, random.randint(0, sw-100), random.randint(0, sh-20), text.encode('ansi'), len(text))

            
            pt = POINT()
            user32.GetCursorPos(ctypes.byref(pt))
            
            dib = ImageWin.Dib(img)
            
            x = pt.x - (img_w // 2)
            y = pt.y - (img_h // 2)
            dib.draw(hdc, (x, y, x + img_w, y + img_h))

            user32.ReleaseDC(0, hdc)
            
            time.sleep(0.01)

    except KeyboardInterrupt:
        print("рорывпрыфврофроф")

if __name__ == "__main__":
    run_gdi()
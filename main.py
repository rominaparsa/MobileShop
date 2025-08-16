import os
import tkinter.font as tkFont
from customtkinter import *
from PL.AppShop import *

def load_font_from_file(root, font_path):
    try:
        tkFont.Font(root=root, file=font_path)
        font_name = tkFont.Font(root=root, file=font_path).actual("family")
        print(f"فونت بارگذاری شد: {font_name}")
        return font_name
    except Exception as e:
        print("خطا در بارگذاری فونت:", e)
        return None

if __name__ == "__main__":
    screen = CTk()
    screen.geometry("1200x700+100+10")
    screen.title("فروشگاه موبایل")
    screen.configure(fg_color="#e5c3f7")

    base_path = os.path.dirname(os.path.abspath(__file__))

    vazir_path = os.path.join(base_path, "fonts", "Vazir.ttf")
    tanha_path = os.path.join(base_path, "fonts", "Tanha.ttf")

    vazir_font_name = load_font_from_file(screen, vazir_path)
    tanha_font_name = load_font_from_file(screen, tanha_path)

    # ذخیره فونت‌ها در خود صفحه برای دسترسی بعدی
    screen.vazir_font_name = vazir_font_name if vazir_font_name else "Vazir"
    screen.tanha_font_name = tanha_font_name if tanha_font_name else "Tanha"
    print("مسیر فونت وزیر:", vazir_path)
    print("مسیر فونت تنها:", tanha_path)

    base_path = os.path.dirname(os.path.abspath(__file__))
    icon_filename = "icon1.ico"  # اگر اسم آیکونت icon1.ico هست اینجا بزار

    icon_path = os.path.join(base_path, icon_filename)

    print("مسیر آیکون:", icon_path)
    if os.path.exists(icon_path):
        screen.iconbitmap(icon_path)
        print("آیکون با موفقیت بارگذاری شد.")
    else:
        print("فایل آیکون یافت نشد:", icon_path)

    app = App(screen)
    screen.mainloop()

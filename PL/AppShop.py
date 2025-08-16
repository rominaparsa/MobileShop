from customtkinter import *
from tkinter import ttk
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# --- Utility: resolve asset paths relative to the project root (parent of PL) ---
def asset_path(name: str) -> str:
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, name)

# --- Utility: load private TTF fonts on Windows so Tk/CTk can find them ---
def _load_private_fonts():
    try:
        if sys.platform.startswith("win"):
            import ctypes
            FR_PRIVATE = 0x10
            font_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts")
            for fname in ["Vazir.ttf", "vazir.ttf", "Tanha.ttf", "tanha.ttf"]:
                fpath = os.path.join(font_dir, fname)
                if os.path.exists(fpath):
                    ctypes.windll.gdi32.AddFontResourceExW(fpath, FR_PRIVATE, 0)
    except Exception as e:
        # Fail silently; system will fall back to default fonts
        pass

_load_private_fonts()

#import های اضافی که فعلاً کامنت کردی
from BE.beShop import *
from BLL.blShop import BLShop
from DAL.Repository import Repository



import time
import threading
from datetime import datetime
import jdatetime


class App(CTkFrame):
    def __init__(self, screen):
        super().__init__(screen)
        self.master = screen
        # گرفتن نام فونت‌ها از صفحه اصلی
        self.font_vazir = getattr(screen, "vazir_font_name", "Vazir")
        self.font_tanha = getattr(screen, "tanha_font_name", "Tanha")

        # تعریف فونت‌ها با سایزهای مختلف
        self.font_vazir_big = CTkFont(family=self.font_vazir, size=70)
        self.font_vazir_mid = CTkFont(family=self.font_vazir, size=20)
        self.font_vazir_small = CTkFont(family=self.font_vazir, size=14)

        self.font_tanha_mid = CTkFont(family=self.font_tanha, size=18)
        self.font_tanha_small = CTkFont(family=self.font_tanha, size=12)
        self.CreateWidget()
        self.master.bind("<Configure>", self.OnResize)  # اضافه کردن باندینگ رویداد تغییر اندازه


    def CreateWidget(self):
        style = ttk.Style()
        style.theme_use("clam")

        # بارگذاری و تغییر اندازه تصویر بک‌گراند
        img_bg = Image.open(asset_path("smartphone.png")).resize((200, 200))
        self.photobg = CTkImage(light_image=img_bg, size=(200, 200))
        self.lbl_bg = CTkLabel(self.master, text="", image=self.photobg)
        self.lbl_bg.place(x=100, y=200)

        self.lbl_wellcome = CTkLabel(self.master, text="به فروشگاه خوش آمدید", font=self.font_vazir_big)
        self.lbl_wellcome.place(x=300, y=300)

        # ---------------------------------------MenueFrame--------------------------------------
        self.MenueFrame = CTkFrame(self.master, width=220, height=700, fg_color="#faf684")
        self.MenueFrame.place_forget()

        # دکمه منو و آیکون آن
        img_menu1 = Image.open(asset_path("menu1.png")).resize((45, 45))
        self.Menu1Photo = CTkImage(light_image=img_menu1, size=(40, 40))
        self.btnMenu1 = CTkButton(self.master, text="", image=self.Menu1Photo, fg_color="pink",
                                  command=self.ToggleMenuFrame, hover=False, width=45, height=45)
        self.btnMenu1.place(x=20, y=20)
        self.master.after(100, self.PlaceMenuButton)

        self.lblMenuText = CTkLabel(self.MenueFrame, text="منوی کاربری", fg_color="#faf684", text_color="blue",
                                    font=("Vazir", 20))
        self.lblMenuText.place(x=30, y=10)

        btn_text_color = "#222222"  # رنگ متن تیره و خوانا

        # منوی مشتریان و آیکون آن
        img_customer = Image.open(asset_path("customer.png")).resize((40, 40))
        self.CustomerPhoto = CTkImage(light_image=img_customer, size=(50, 50))
        self.btnCustomers = CTkButton(self.MenueFrame, text="  پنل مشتریان   ", image=self.CustomerPhoto, compound="right",
                                      fg_color="#faf684", command=self.ShowFrameCustomer, hover=False, width=160,
                                      height=50,
                                      font=("Vazir", 14), text_color=btn_text_color)
        self.btnCustomers.place(x=20, y=60)

        # منوی مدیریت کالا و آیکون آن
        img_mobile = Image.open(asset_path("mobile.png")).resize((40, 40))
        self.MobilePhoto = CTkImage(light_image=img_mobile, size=(50, 50))
        self.btnMobailes = CTkButton(self.MenueFrame, text=" مدیریت کالا   ", image=self.MobilePhoto, compound="right",
                                     fg_color="#faf684", command=self.ShowMenuFrameProduct, hover=False, width=160,
                                     height=50,
                                     font=("Vazir", 14), text_color=btn_text_color)
        self.btnMobailes.place(x=20, y=120)

        # منوی فاکتورها و آیکون آن
        img_invoice = Image.open(asset_path("invoice2.png")).resize((40, 40))
        self.InvoicePhoto = CTkImage(light_image=img_invoice, size=(50, 50))
        self.btnInvoice1 = CTkButton(self.MenueFrame, text=" فاکتورها   ", image=self.InvoicePhoto, compound="right",
                                     fg_color="#faf684", command=self.ShowMenuFrameInvoice, hover=False, width=160,
                                     height=50,
                                     font=("Vazir", 14), text_color=btn_text_color)
        self.btnInvoice1.place(x=30, y=180)

        # منوی هشدار و آیکون آن
        img_alarm = Image.open(asset_path("alarmclock.png")).resize((40, 40))
        self.AlarmPhoto = CTkImage(light_image=img_alarm, size=(50, 50))
        self.btnAlarm = CTkButton(self.MenueFrame, text=" تنظیم هشدار   ", image=self.AlarmPhoto, compound="right",
                                  fg_color="#faf684", command=self.ShowMenuFrameReminder, hover=False, width=160,
                                  height=50,
                                  font=("Vazir", 14), text_color=btn_text_color)
        self.btnAlarm.place(x=20, y=240)

        # دکمه تنظیمات و آیکون آن (مخفی شده)
        img_setting = Image.open(asset_path("setting.png")).resize((40, 40))
        self.SettingPhoto = CTkImage(light_image=img_setting, size=(50, 50))
        self.btnSetting = CTkButton(self.MenueFrame, text=" تنظیمات   ", image=self.SettingPhoto, compound="right",
                                    fg_color="#faf684", command=self.ShowFrameReg, hover=False, width=160, height=50,
                                    font=("Vazir", 14), text_color=btn_text_color)
        self.btnSetting.place_forget()
        self.CustomerFrame = CTkFrame(self.master, width=800, height=600, fg_color="purple")
        self.CustomerFrame.place_forget()

        # Labels
        self.lblFirstName = CTkLabel(self.CustomerFrame, text="نام", fg_color="purple", text_color="white",
                                     font=("Vazir", 16))
        self.lblFirstName.place(x=710, y=42)

        self.lblLastName = CTkLabel(self.CustomerFrame, text="نام خانوادگی", fg_color="purple", text_color="white",
                                    font=("Vazir", 16))
        self.lblLastName.place(x=710, y=72)

        self.lblEmail = CTkLabel(self.CustomerFrame, text="ایمیل", fg_color="purple", text_color="white",
                                 font=("Vazir", 16))
        self.lblEmail.place(x=710, y=102)

        self.lblPhone_Number = CTkLabel(self.CustomerFrame, text="شماره موبایل", fg_color="purple", text_color="white",
                                        font=("Vazir", 16))
        self.lblPhone_Number.place(x=710, y=132)

        self.lblAddress = CTkLabel(self.CustomerFrame, text="آدرس", fg_color="purple", text_color="white",
                                   font=("Vazir", 16))
        self.lblAddress.place(x=710, y=162)

        self.lblRegDate = CTkLabel(self.CustomerFrame, text="تاریخ ثبت نام", fg_color="purple", text_color="white",
                                   font=("Vazir", 16))
        self.lblRegDate.place(x=710, y=192)

        self.label = CTkLabel(self.CustomerFrame, text="", font=("Vazir", 16), text_color="white")
        self.label.place(x=310, y=160)

        # Variables
        self.varCustomer_Id = IntVar()
        self.varFirst_Name = StringVar()
        self.varLast_Name = StringVar()
        self.varEmail = StringVar()
        self.varPhoneNumber = StringVar()
        self.varAddress = StringVar()
        self.varRegDate = StringVar()
        self.varSearchCustomer = StringVar()

        # Entry-textbox
        self.txtFirst_Name = CTkEntry(self.CustomerFrame, textvariable=self.varFirst_Name)
        self.txtFirst_Name.configure(fg_color="purple", justify=RIGHT, text_color="#faf684", font=("Vazir", 16))
        self.txtFirst_Name.place(x=550, y=40)

        self.txtLast_Name = CTkEntry(self.CustomerFrame, textvariable=self.varLast_Name)
        self.txtLast_Name.configure(fg_color="purple", justify=RIGHT, text_color="#faf684", font=("Vazir", 16))
        self.txtLast_Name.place(x=550, y=70)

        self.txtEmail = CTkEntry(self.CustomerFrame, textvariable=self.varEmail)
        self.txtEmail.configure(fg_color="purple", justify=RIGHT, text_color="#faf684", font=("Vazir", 16))
        self.txtEmail.place(x=550, y=100)

        self.txtPhoneNumber = CTkEntry(self.CustomerFrame, textvariable=self.varPhoneNumber)
        self.txtPhoneNumber.configure(fg_color="purple", justify=RIGHT, text_color="#faf684", font=("Vazir", 16))
        self.txtPhoneNumber.place(x=550, y=130)

        self.txtAddress = CTkEntry(self.CustomerFrame, textvariable=self.varAddress)
        self.txtAddress.configure(fg_color="purple", justify=RIGHT, text_color="#faf684", font=("Vazir", 16))
        self.txtAddress.place(x=550, y=160)

        self.txtRegDate = CTkEntry(self.CustomerFrame, textvariable=self.varRegDate)
        self.txtRegDate.configure(fg_color="purple", justify=RIGHT, text_color="#faf684", font=("Vazir", 16))
        self.txtRegDate.place(x=550, y=190)

        self.PhotoClose = CTkImage(light_image=Image.open(asset_path("close.png")), size=(32, 32))
        self.PhotoReg = CTkImage(light_image=Image.open(asset_path("Reg.png")), size=(40, 40))
        self.PhotoEdit = CTkImage(light_image=Image.open(asset_path("Edit.png")), size=(40, 40))
        self.PhotoDelete = CTkImage(light_image=Image.open(asset_path("Delete.png")), size=(40, 40))
        self.PhotoSearch = CTkImage(light_image=Image.open(asset_path("search.png")), size=(32, 32))
        self.PhotoReport = CTkImage(light_image=Image.open(asset_path("report.png")), size=(40, 40))

        # دکمه بستن
        self.btnClose = CTkButton(self.CustomerFrame, text="", image=self.PhotoClose, fg_color="purple",
                                  command=self.CloseFrameCustomer, hover=False, width=40, height=40, corner_radius=8)
        self.btnClose.place(x=750, y=10)

        # دکمه ثبت نام
        self.btnReg = CTkButton(self.CustomerFrame, text="", image=self.PhotoReg, fg_color="purple", text_color="black",
                                hover_color="purple", command=self.RegistrationCustomer, width=100, height=60,
                                corner_radius=10,
                                compound="top")
        self.btnReg.place(x=410, y=30)
        self.btnReg.bind("<Enter>", lambda event: self.show_text_customer("ثبت نام"))
        self.btnReg.bind("<Leave>", lambda event: self.hide_text())

        # دکمه ویرایش
        self.btnEdit = CTkButton(self.CustomerFrame, text="", image=self.PhotoEdit, fg_color="purple",
                                 text_color="black",
                                 hover_color="purple", command=self.EditCustomer, width=100, height=60,
                                 corner_radius=10,
                                 compound="top")
        self.btnEdit.place(x=410, y=80)
        self.btnEdit.bind("<Enter>", lambda event: self.show_text_customer("ویرایش"))
        self.btnEdit.bind("<Leave>", lambda event: self.hide_text())

        # دکمه حذف
        self.btnDelete = CTkButton(self.CustomerFrame, text="", image=self.PhotoDelete, fg_color="purple",
                                   text_color="black",
                                   hover_color="purple", command=self.DeleteCustomer, width=110, height=60,
                                   corner_radius=10,
                                   compound="top")
        self.btnDelete.place(x=410, y=142)
        self.btnDelete.bind("<Enter>", lambda event: self.show_text_customer("حذف"))
        self.btnDelete.bind("<Leave>", lambda event: self.hide_text())

        # دکمه افزودن به فاکتور
        self.btnAddtoInvoice = CTkButton(
            self.CustomerFrame,
            text="افزودن به فاکتور",
            width=80,  # خیلی کوچکتر
            height=30,  # خیلی کوچکتر
            fg_color="#faf684",  # زرد
            text_color="purple",
            font=("Vazir", 10),  # فونت کوچک‌تر
            command=self.AddCustomertoInvoice
        )

        # قرار گرفتن کاملاً کنار دکمه حذف و پایین آن
        self.btnAddtoInvoice.place(x=420, y=200)  # x و y را تنظیم کن تا روی فیلدها نیافتد

        # -----------------------------ReportFrame-------------------------------------------------------
        self.ReportCustomerFrame = CTkFrame(self.CustomerFrame, width=200, height=150, fg_color="#faf684")
        self.ReportCustomerFrame.place_forget()  # اصلاح place.forget به place_forget

        self.btnReportCustomer = CTkButton(self.ReportCustomerFrame, text="گزارش گیری", fg_color="purple",
                                           text_color="#faf684",
                                           command=self.report, hover=False, font=("Vazir", 14), width=5)
        self.btnReportCustomer.place(x=30, y=110)

        self.vardate1 = StringVar()
        self.vardate2 = StringVar()

        self.txtdate1 = CTkEntry(self.ReportCustomerFrame, textvariable=self.vardate1)
        self.txtdate1.configure(fg_color="purple", text_color="#faf684")
        self.txtdate1.place(x=30, y=30)

        self.txtdate2 = CTkEntry(self.ReportCustomerFrame, textvariable=self.vardate2)
        self.txtdate2.configure(fg_color="purple", text_color="#faf684")
        self.txtdate2.place(x=30, y=70)

        self.btnshowReport = CTkButton(self.CustomerFrame, text="", image=self.PhotoReport, fg_color="purple",
                                       text_color="purple",
                                       command=self.ShowHideReportCustomer, hover=False, font=("Vazir", 14), width=5)
        self.btnshowReport.place(x=5, y=80)

        # ---------------------------------------------------------SearchCustomer-----------------------------------------
        self.SearchCustomerFrame = CTkFrame(self.CustomerFrame, width=230, height=50, fg_color="#faf684")
        self.SearchCustomerFrame.place_forget()  # اصلاح place.forget() به place_forget()

        self.btnSearchCustomer = CTkButton(self.SearchCustomerFrame, text="جستجو", fg_color="purple",
                                           text_color="#faf684",
                                           command=self.SearchCustomer, hover=False, font=("Vazir", 14),
                                           width=5)  # اصلاح فونت به جدا بودن رشته و عدد
        self.btnSearchCustomer.place(x=10, y=10)

        self.txtSearchCustomer = CTkEntry(self.SearchCustomerFrame, textvariable=self.varSearchCustomer)
        self.txtSearchCustomer.configure(fg_color="purple", justify=RIGHT, text_color="#faf684", font=(
        "Vazir", 16))  # اصلاح نام از self.SearchCustomer به self.txtSearchCustomer
        self.txtSearchCustomer.place(x=80, y=10)

        self.btnShowSearch = CTkButton(self.CustomerFrame, text="", image=self.PhotoSearch, fg_color="purple",
                                       command=self.ShowHideSearchCustomer, hover=False, font=("Vazir", 14), width=5)
        self.btnShowSearch.place(x=5, y=20)

        # Tabel
        self.tblCustomer = ttk.Treeview(self.CustomerFrame, columns=("c1", "c2", "c3", "c4", "c5", "c6", "c7"),
                                        show="headings", height=15)
        self.tblCustomer.heading("#7", text="کد مشتری")
        self.tblCustomer.column("#7", width=60, anchor=E)
        self.tblCustomer.heading("#6", text="نام")
        self.tblCustomer.column("#6", width=60, anchor=E)
        self.tblCustomer.heading("#5", text="نام خانوادگی")
        self.tblCustomer.column("#5", width=75, anchor=E)
        self.tblCustomer.heading("#4", text="ایمیل")
        self.tblCustomer.column("#4", width=60, anchor=E)
        self.tblCustomer.heading("#3", text="شماره تماس")
        self.tblCustomer.column("#3", width=80, anchor=E)
        self.tblCustomer.heading("#2", text="آدرس")
        self.tblCustomer.column("#2", width=60, anchor=E)
        self.tblCustomer.heading("#1", text="تاریخ ثبت نام")
        self.tblCustomer.column("#1", width=80, anchor=E)

        self.tblCustomer.place(x=310, y=250)
        self.tblCustomer.bind("<<TreeviewSelect>>", self.GetSelectionCustomer)

        # ------------------------------------------------------------------------------------------------

        # ------------------------------------------ProductFrame------------------------------------------
        self.ProductFrame = CTkFrame(self.master, width=800, height=650, fg_color="#faf684")
        self.SearchCustomerFrame.place_forget()  # اصلاح place.forget() به place_forget()

        # Label
        self.lblProductBrand = CTkLabel(self.ProductFrame, text="برند", fg_color="#faf684", text_color="purple",
                                        font=("Vazir", 16))  # اصلاح فونت
        self.lblProductBrand.place(x=710, y=60)

        self.lblProductModel = CTkLabel(self.ProductFrame, text="مدل", fg_color="#faf684", text_color="purple",
                                        font=("Vazir", 16))
        self.lblProductModel.place(x=710, y=90)

        self.lblProductSize = CTkLabel(self.ProductFrame, text="ابعاد", fg_color="#faf684", text_color="purple",
                                       font=("Vazir", 16))
        self.lblProductSize.place(x=710, y=120)

        self.lblProductWeight = CTkLabel(self.ProductFrame, text="وزن", fg_color="#faf684", text_color="purple",
                                         font=("Vazir", 16))
        self.lblProductWeight.place(x=710, y=150)

        self.lblProductPrice = CTkLabel(self.ProductFrame, text="قیمت", fg_color="#faf684", text_color="purple",
                                        font=("Vazir", 16))
        self.lblProductPrice.place(x=710, y=180)

        self.lblProductBattry = CTkLabel(self.ProductFrame, text="باتری", fg_color="#faf684", text_color="purple",
                                         font=("Vazir", 16))
        self.lblProductBattry.place(x=710, y=210)

        self.lblProductInternal = CTkLabel(self.ProductFrame, text="حافظه داخلی", fg_color="#faf684",
                                           text_color="purple",
                                           font=("Vazir", 16))
        self.lblProductInternal.place(x=450, y=60)

        self.lblProductRAM = CTkLabel(self.ProductFrame, text="حافظه", fg_color="#faf684", text_color="purple",
                                      font=("Vazir", 16))
        self.lblProductRAM.place(x=450, y=90)

        self.lblProductCamera = CTkLabel(self.ProductFrame, text="دوربین اصلی", fg_color="#faf684", text_color="purple",
                                         font=("Vazir", 16))
        self.lblProductCamera.place(x=450, y=120)

        self.lblProductSelfie = CTkLabel(self.ProductFrame, text="دوربین سلفی", fg_color="#faf684", text_color="purple",
                                         font=("Vazir", 16))
        self.lblProductSelfie.place(x=450, y=150)

        self.lblProductOS = CTkLabel(self.ProductFrame, text="سیستم عامل", fg_color="#faf684", text_color="purple",
                                     font=("Vazir", 16))
        self.lblProductOS.place(x=450, y=180)

        self.lblProductNumber = CTkLabel(self.ProductFrame, text="موجودی", fg_color="#faf684", text_color="purple",
                                         font=("Vazir", 16))
        self.lblProductNumber.place(x=450, y=210)

        self.lblProduct = CTkLabel(self.ProductFrame, text="", font=("Vazir", 16), text_color="purple")
        self.lblProduct.place(x=10, y=160)

        # Button
        self.btnCloseProduct = CTkButton(self.ProductFrame, text="", image=self.PhotoClose, fg_color="#faf684",
                                         command=self.CloseFrameProduct, hover=False, width=5)
        self.btnCloseProduct.place(x=750, y=5)

        self.btnRegProduct = CTkButton(self.ProductFrame, text="", image=self.PhotoReg, fg_color="#faf684",
                                       command=self.RegistrationProduct, hover=False, font=("Vazir", 14), width=5)
        self.btnRegProduct.place(x=110, y=60)
        self.btnRegProduct.bind("<Enter>", lambda event: self.show_text_product("ثبت نام"))
        self.btnRegProduct.bind("<Leave>", lambda event: self.hide_text_product())

        self.btnEditProduct = CTkButton(self.ProductFrame, text="", image=self.PhotoEdit, fg_color="#faf684",
                                        command=self.EditProduct, hover=False, font=("Vazir", 14), width=5)
        self.btnEditProduct.place(x=110, y=120)
        self.btnEditProduct.bind("<Enter>", lambda event: self.show_text_product("ویرایش"))
        self.btnEditProduct.bind("<Leave>", lambda event: self.hide_text_product())

        self.btnDeleteProduct = CTkButton(self.ProductFrame, text="", image=self.PhotoDelete, fg_color="#faf684",
                                          command=self.DeleteProduct, hover=False, font=("Vazir", 14), width=5)
        self.btnDeleteProduct.place(x=110, y=180)
        self.btnDeleteProduct.bind("<Enter>", lambda event: self.show_text_product("حذف"))
        self.btnDeleteProduct.bind("<Leave>", lambda event: self.hide_text_product())

        self.btnAddtoInvoice2 = CTkButton(self.ProductFrame, text="افزودن به فاکتور", fg_color="#faf684",
                                          text_color="purple",
                                          command=self.AddProductInvoice, hover=False, font=("Vazir", 14), width=5)
        self.btnAddtoInvoice2.place(x=110, y=240)

        # Val
        self.varProductId = IntVar()
        self.varProductBrand = StringVar()
        self.varProductModel = StringVar()
        self.varProductSize = StringVar()
        self.varProductWeight = StringVar()
        self.varProductInternal = StringVar()
        self.varProductRAM = StringVar()
        self.varProductCamera = StringVar()
        self.varProductSelfie = StringVar()
        self.varProductOS = StringVar()
        self.varProductBattry = StringVar()
        self.varProductPrice = StringVar()
        self.varProductNumber = StringVar()

        # Entry
        self.txtProductBrand = CTkEntry(self.ProductFrame, textvariable=self.varProductBrand)
        self.txtProductBrand.configure(fg_color="purple", text_color="#faf684", justify=RIGHT)
        self.txtProductBrand.place(x=560, y=65)

        self.txtProductModel = CTkEntry(self.ProductFrame, textvariable=self.varProductModel)
        self.txtProductModel.configure(fg_color="purple", text_color="#faf684", justify=RIGHT)
        self.txtProductModel.place(x=560, y=95)  # اصلاح جایگاه y برای مدل (باید پایین‌تر از برند باشه)

        self.txtProductSize = CTkEntry(self.ProductFrame, textvariable=self.varProductSize)
        self.txtProductSize.configure(fg_color="purple", text_color="#faf684", justify=RIGHT)
        self.txtProductSize.place(x=560, y=125)

        self.txtProductWeight = CTkEntry(self.ProductFrame, textvariable=self.varProductWeight)
        self.txtProductWeight.configure(fg_color="purple", text_color="#faf684", justify=RIGHT)
        self.txtProductWeight.place(x=560, y=155)

        self.txtProductPrice = CTkEntry(self.ProductFrame, textvariable=self.varProductPrice)
        self.txtProductPrice.configure(fg_color="purple", text_color="#faf684", justify=RIGHT)
        self.txtProductPrice.place(x=560, y=185)

        self.txtProductBattry = CTkEntry(self.ProductFrame, textvariable=self.varProductBattry)
        self.txtProductBattry.configure(fg_color="purple", text_color="#faf684", justify=RIGHT)
        self.txtProductBattry.place(x=560, y=215)

        self.txtProductInternal = CTkEntry(self.ProductFrame, textvariable=self.varProductInternal)
        self.txtProductInternal.configure(fg_color="purple", text_color="#faf684", justify=RIGHT)
        self.txtProductInternal.place(x=300, y=62)

        self.txtProductRAM = CTkEntry(self.ProductFrame, textvariable=self.varProductRAM)
        self.txtProductRAM.configure(fg_color="purple", text_color="#faf684", justify=RIGHT)
        self.txtProductRAM.place(x=300, y=92)

        self.txtProductCamera = CTkEntry(self.ProductFrame, textvariable=self.varProductCamera)
        self.txtProductCamera.configure(fg_color="purple", text_color="#faf684", justify=RIGHT)
        self.txtProductCamera.place(x=300, y=122)

        self.txtProductSelfie = CTkEntry(self.ProductFrame, textvariable=self.varProductSelfie)
        self.txtProductSelfie.configure(fg_color="purple", text_color="#faf684", justify=RIGHT)
        self.txtProductSelfie.place(x=300, y=152)

        self.txtProductOS = CTkEntry(self.ProductFrame, textvariable=self.varProductOS)
        self.txtProductOS.configure(fg_color="purple", text_color="#faf684", justify=RIGHT)
        self.txtProductOS.place(x=300, y=182)

        self.txtProductNumber = CTkEntry(self.ProductFrame, textvariable=self.varProductNumber)
        self.txtProductNumber.configure(fg_color="purple", text_color="#faf684", justify=RIGHT)
        self.txtProductNumber.place(x=300, y=212)

        # Tables
        self.tblProduct = ttk.Treeview(self.ProductFrame, columns=(
            "c1", "c2", "c3", "c4", "c5", "c6", "c7",
            "c8", "c9", "c10", "c11", "c12", "c13"),
                                       show="headings", height=15)

        self.tblProduct.heading("#13", text="کد کالا")
        self.tblProduct.column("#13", width=40, anchor=E)

        self.tblProduct.heading("#12", text="برند")
        self.tblProduct.column("#12", width=60, anchor=E)

        self.tblProduct.heading("#11", text="مدل")
        self.tblProduct.column("#11", width=60, anchor=E)

        self.tblProduct.heading("#10", text="ابعاد")
        self.tblProduct.column("#10", width=50, anchor=E)

        self.tblProduct.heading("#9", text="وزن")
        self.tblProduct.column("#9", width=50, anchor=E)

        self.tblProduct.heading("#8", text="سیستم عامل")
        self.tblProduct.column("#8", width=70, anchor=E)

        self.tblProduct.heading("#7", text="باتری")
        self.tblProduct.column("#7", width=50, anchor=E)

        self.tblProduct.heading("#6", text="حافظه")
        self.tblProduct.column("#6", width=50, anchor=E)

        self.tblProduct.heading("#5", text="رم")
        self.tblProduct.column("#5", width=40, anchor=E)

        self.tblProduct.heading("#4", text="دوربین اصلی")
        self.tblProduct.column("#4", width=80, anchor=E)

        self.tblProduct.heading("#3", text="دوربین سلفی")
        self.tblProduct.column("#3", width=80, anchor=E)

        self.tblProduct.heading("#2", text="قیمت")
        self.tblProduct.column("#2", width=80, anchor=E)

        self.tblProduct.heading("#1", text="موجودی")
        self.tblProduct.column("#1", width=50, anchor=E)

        self.tblProduct.place(x=15, y=300)
        self.tblProduct.bind("<<TreeviewSelect>>", self.OnProductSelect)

        self.LoadCustomer()
        self.LoadProduct()
        #self.LoadInvoice()

        # ----------------------------------------------InvoiceFrame-----------------------------------------------------
        self.InvoiceFrame = CTkFrame(self.master, width=800, height=600, fg_color="#f7ef7e")
        self.InvoiceFrame.place_forget()

        self.lblInvoiceCode = CTkLabel(self.InvoiceFrame, text="فاکتور فروش", fg_color="pink", text_color="purple",
                                       font=("Vazir", 20))
        self.lblInvoiceCode.place(x=450, y=15)

        self.lblInvoiceCodeIn = CTkLabel(self.InvoiceFrame, text="کد فروش", fg_color="#f7ef7e", text_color="purple",
                                         font=("Vazir", 16))
        self.lblInvoiceCodeIn.place(x=650, y=50)

        self.lblCustomerCodeIn = CTkLabel(self.InvoiceFrame, text="کد مشتری", fg_color="#f7ef7e", text_color="purple",
                                          font=("Vazir", 16))
        self.lblCustomerCodeIn.place(x=650, y=80)

        self.lblProductCodeIn = CTkLabel(self.InvoiceFrame, text="کد کالا", fg_color="#f7ef7e", text_color="purple",
                                         font=("Vazir", 16))
        self.lblProductCodeIn.place(x=650, y=110)

        self.lblProductNumberIn = CTkLabel(self.InvoiceFrame, text="تعداد", fg_color="#f7ef7e", text_color="purple",
                                           font=("Vazir", 16))
        self.lblProductNumberIn.place(x=650, y=140)

        self.lblCustomerNameIn = CTkLabel(self.InvoiceFrame, text="نام مشتری", fg_color="#f7ef7e", text_color="purple",
                                          font=("Vazir", 16))
        self.lblCustomerNameIn.place(x=450, y=50)

        self.lblProductBrandIn = CTkLabel(self.InvoiceFrame, text="برند کالا", fg_color="#f7ef7e", text_color="purple",
                                          font=("Vazir", 16))
        self.lblProductBrandIn.place(x=450, y=80)

        self.lblProductModelIn = CTkLabel(self.InvoiceFrame, text="مدل کالا", fg_color="#f7ef7e", text_color="purple",
                                          font=("Vazir", 16))
        self.lblProductModelIn.place(x=450, y=110)

        self.lblProductPriceIn = CTkLabel(self.InvoiceFrame, text="قیمت واحد", fg_color="#f7ef7e", text_color="purple",
                                          font=("Vazir", 16))
        self.lblProductPriceIn.place(x=450, y=140)

        self.lblProductAllPriceIn = CTkLabel(self.InvoiceFrame, text="قیمت کل", fg_color="#f7ef7e", text_color="purple",
                                             font=("Vazir", 16))
        self.lblProductAllPriceIn.place(x=450, y=170)

        self.lblInvoiceDate = CTkLabel(self.InvoiceFrame, text="تاریخ", fg_color="#f7ef7e", text_color="purple",
                                       font=("Vazir", 16))
        self.lblInvoiceDate.place(x=450, y=200)

        self.labelInvoice = CTkLabel(self.InvoiceFrame, text="", font=("Vazir", 16), text_color="purple")
        self.labelInvoice.place(x=5, y=60)

        self.varInvoiceCodeIn = IntVar()
        self.varCustomerCodeIn = IntVar()
        self.varProductCodeIn = IntVar()
        self.varProductCodeIn.set(1)
        self.varProductNumberIn = StringVar()
        self.varCustomerNameIn = StringVar()
        self.varProductBrandIn = StringVar()
        self.varProductModelIn = StringVar()
        self.varProductPriceIn = StringVar()
        self.varProductAllPriceIn = StringVar()
        self.varInvoiceDate = StringVar()

        self.txtInvoiceCodeIn = CTkEntry(self.InvoiceFrame, width=35, textvariable=self.varInvoiceCodeIn)
        self.txtInvoiceCodeIn.configure(fg_color="purple", justify=RIGHT, font=("Vazir", 16), text_color="#f7ef7e",
                                        state=DISABLED)
        self.txtInvoiceCodeIn.place(x=600, y=50)

        self.txtCustomerCodeIn = CTkEntry(self.InvoiceFrame, width=35, textvariable=self.varCustomerCodeIn)
        self.txtCustomerCodeIn.configure(fg_color="purple", justify=RIGHT, font=("Vazir", 16), text_color="#f7ef7e")
        self.txtCustomerCodeIn.place(x=600, y=80)

        self.txtProductCodeIn = CTkEntry(self.InvoiceFrame, width=35, textvariable=self.varProductCodeIn)
        self.txtProductCodeIn.configure(fg_color="purple", justify=RIGHT, font=("Vazir", 16), text_color="#f7ef7e")
        self.txtProductCodeIn.place(x=600, y=110)



        self.ComboProductNumberIn = ttk.Combobox(
            self.InvoiceFrame,
            values=[str(i) for i in range(1, self.calculate_number() + 1)],
            width=2,
            font=("Vazir", 16),
            justify=RIGHT,
        )
        self.ComboProductNumberIn.configure(background="purple", foreground="#f7ef7e")
        self.ComboProductNumberIn.bind("<<ComboboxSelected>>", self.Calculate_Price)
        self.ComboProductNumberIn.place(x=600, y=140)

        self.txtCustomerNameIn = CTkEntry(self.InvoiceFrame, textvariable=self.varCustomerNameIn)
        self.txtCustomerNameIn.configure(fg_color="purple", justify=RIGHT, font=("Vazir", 16), text_color="#f7ef7e")
        self.txtCustomerNameIn.place(x=300, y=50)

        self.ComboProductBrandIn = CTkComboBox(self.InvoiceFrame, values=["iPhon", "Samsong", "Xiami"])
        self.ComboProductBrandIn.configure(fg_color="purple", justify=RIGHT, font=("Vazir", 16), text_color="#f7ef7e")
        self.ComboProductBrandIn.place(x=300, y=80)

        self.txtProductModelIn = CTkEntry(self.InvoiceFrame, textvariable=self.varProductModelIn)
        self.txtProductModelIn.configure(fg_color="purple", justify=RIGHT, font=("Vazir", 16), text_color="#f7ef7e")
        self.txtProductModelIn.place(x=300, y=110)

        self.txtProductPriceIn = CTkEntry(self.InvoiceFrame, textvariable=self.varProductPriceIn)
        self.txtProductPriceIn.configure(fg_color="purple", justify=RIGHT, font=("Vazir", 16), text_color="#f7ef7e")
        self.txtProductPriceIn.place(x=300, y=140)

        self.txtProductAllPriceIn = CTkEntry(self.InvoiceFrame, textvariable=self.varProductAllPriceIn)
        self.txtProductAllPriceIn.configure(fg_color="purple", justify=RIGHT, font=("Vazir", 16), text_color="#f7ef7e")
        self.txtProductAllPriceIn.place(x=300, y=170)

        self.txtInvoiceDate = CTkEntry(self.InvoiceFrame, textvariable=self.varInvoiceDate)
        self.txtInvoiceDate.configure(fg_color="purple", justify=RIGHT, font=("Vazir", 16), text_color="#f7ef7e")
        self.txtInvoiceDate.place(x=300, y=200)

        # Buttons
        # بارگذاری و تغییر اندازه عکس
        img = Image.open(asset_path("Reg.png"))
        img = img.resize((30, 30), Image.LANCZOS)
        self.PhotoReg = CTkImage(light_image=img, size=img.size)

        # تعریف دکمه با عکس کوچیک شده
        self.btnRegInvoice = CTkButton(self.InvoiceFrame, text="", image=self.PhotoReg, fg_color="#faf684",
                                       command=self.RegistrationInvoice, hover=False, font=("Vazir", 14), width=5)

        self.btnRegInvoice.place(x=150, y=50)
        self.btnRegInvoice.bind("<Enter>", lambda event: self.show_text_invoice("ثبت نام"))
        self.btnRegInvoice.bind("<Leave>", lambda event: self.hide_text_invoice())

        # Table
        self.tblInvoice = ttk.Treeview(self.InvoiceFrame, columns=(
            "c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8", "c9", "c10"),
                                       show="headings", height=15)

        self.tblInvoice.heading("#10", text="کد فاکتور")
        self.tblInvoice.column("#10", width=60, anchor=E)

        self.tblInvoice.heading("#9", text="کد مشتری")
        self.tblInvoice.column("#9", width=60, anchor=E)

        self.tblInvoice.heading("#8", text="کد کالا")
        self.tblInvoice.column("#8", width=50, anchor=E)

        self.tblInvoice.heading("#7", text="تعداد")
        self.tblInvoice.column("#7", width=40, anchor=E)

        self.tblInvoice.heading("#6", text="نام")
        self.tblInvoice.column("#6", width=70, anchor=E)

        self.tblInvoice.heading("#5", text="برند")
        self.tblInvoice.column("#5", width=60, anchor=E)

        self.tblInvoice.heading("#4", text="مدل")
        self.tblInvoice.column("#4", width=60, anchor=E)

        self.tblInvoice.heading("#3", text="قیمت واحد")
        self.tblInvoice.column("#3", width=65, anchor=E)

        self.tblInvoice.heading("#2", text="قیمت کل")
        self.tblInvoice.column("#2", width=60, anchor=E)

        self.tblInvoice.heading("#1", text="تاریخ خرید")
        self.tblInvoice.column("#1", width=80, anchor=E)

        self.tblInvoice.place(x=90, y=280)

        # --------------------------------------ReminderFrame----------------------------------------------
        self.ReminderFrame = CTkFrame(self.master, width=800, height=500, fg_color="#faf684")
        self.ReminderFrame.place_forget()

        self.datetime_label = CTkLabel(self.ReminderFrame, text="تاریخ و ساعت", fg_color="#faf684", text_color="purple",
                                       font=("Vazir", 16))
        self.datetime_label.place(x=430, y=60)

        self.varReminderTime = StringVar()
        self.datetime_entry = CTkEntry(self.ReminderFrame, textvariable=self.varReminderTime)
        self.datetime_entry.configure(fg_color="purple", text_color="#faf684", width=200)
        self.datetime_entry.insert(0, "YYYY-MM-DD HH:MM")
        self.datetime_entry.bind("<FocusIn>", self.FocusInEntry)
        self.datetime_entry.bind("<FocusOut>", self.FocusOutEntry)
        self.datetime_entry.place(x=200, y=60)

        self.message_label = CTkLabel(self.ReminderFrame, text="پیام یادآوری", fg_color="#faf684", text_color="purple",
                                      font=("Vazir", 16))
        self.message_label.place(x=430, y=140)

        self.varMessage = StringVar()
        self.message_entry = CTkEntry(self.ReminderFrame, textvariable=self.varMessage)
        self.message_entry.configure(fg_color="purple", text_color="#faf684", width=200)
        self.message_entry.place(x=200, y=140)

        # دکمه تنظیم ریمایندر
        self.set_button = CTkButton(self.ReminderFrame, text="تنظیم یادآور", command=self.set_reminder,
                                    fg_color="purple", text_color="#faf684", font=("Vazir", 20))
        self.set_button.place(x=300, y=200)

        # --------------------------------------------LoginFrame----------------------------------------------------
        # FrameLogin/فریم لاگین برای اپراتورها
        self.frmLogin = CTkFrame(self.master, width=700, height=1200, fg_color="#e5c3f7")
        # self.frmLogin.place(x=0, y=0)

        self.User = StringVar()
        self.Pass = StringVar()

        self.lblwelcome = CTkLabel(self.frmLogin, text="فروشگاه موبایل", fg_color="#e5c3f7",
                                   font=('Tanha', 40))
        self.lblwelcome.place(x=430, y=50)

        self.lblUser = CTkLabel(self.frmLogin, text="نام کاربری", fg_color="#e5c3f7", font=('Tanha', 20))
        self.lblUser.place(x=720, y=200)

        self.lblPass = CTkLabel(self.frmLogin, text="رمز عبور", fg_color="#e5c3f7", font=('Tanha', 20))
        self.lblPass.place(x=720, y=250)

        self.txtUser = CTkEntry(self.frmLogin, textvariable=self.User, fg_color="#260447", text_color="white",
                                width=240)
        self.txtUser.place(x=450, y=210)

        self.txtPass = CTkEntry(self.frmLogin, textvariable=self.Pass, fg_color="#260447", text_color="white",
                                width=240)
        self.txtPass.configure(show="*")
        self.txtPass.place(x=450, y=260)

        # دکمه مخفی سازی و نمایش زودهنگام ورود
        self.btnShowPass = CTkButton(self.frmLogin, text="نمایش/پنهان رمز", command=self.ShowPass,
                                     font=('Tanha', 12), fg_color="#faf684", text_color="#260447", width=80)
        self.btnShowPass.place(x=594, y=300)

        self.btnLogin = CTkButton(self.frmLogin, text="ورود", fg_color="#faf684", text_color="#260447",
                                  command=self.Login, font=('Tanha', 12), width=80)
        self.btnLogin.place(x=450, y=300)

        # قراردادن تصویر
        self.iPhonePhoto = PhotoImage(file="iphone.png")
        self.lblPhone = CTkLabel(self.frmLogin, text="", image=self.iPhonePhoto)
        self.lblPhone.place(x=150, y=200)

        # -------------------------------------Frame NewUser/فرم ثبت نام اپراتور جدید-----------------------
        self.frmReg = CTkFrame(self.master, width=500, height=800, fg_color="#ebd9fc")
        self.frmReg.place_forget()

        self.FullName = StringVar()
        self.UserReg = StringVar()
        self.PassReg = StringVar()

        self.lblUserReg = CTkLabel(self.frmReg, text="نام کاربری", fg_color="#e5c3f7", font=('Tanha', 18))
        self.lblUserReg.place(x=550, y=200)

        self.lblPassReg = CTkLabel(self.frmReg, text="رمز عبور", fg_color="#e5c3f7", font=('Tanha', 18))
        self.lblPassReg.place(x=550, y=220)

        self.lblFullNameReg = CTkLabel(self.frmReg, text="نام", font=('Tanha', 18), fg_color="#faf684")
        self.lblFullNameReg.place(x=550, y=250)

        self.lblRole = CTkLabel(self.frmReg, text="سمت", font=('Tanha', 18), fg_color="#faf684")
        self.lblRole.place(x=550, y=300)

        self.txtFullName = CTkEntry(self.frmReg, textvariable=self.FullName)
        self.txtFullName.configure(text_color="white", fg_color="#a80284", justify=RIGHT)
        self.txtFullName.place(x=450, y=260)

        self.txtUserReg = CTkEntry(self.frmReg, textvariable=self.UserReg)
        self.txtUserReg.configure(text_color="white", fg_color="#a80284", justify=RIGHT)
        self.txtUserReg.place(x=320, y=210)

        self.txtPassReg = CTkEntry(self.frmReg, textvariable=self.PassReg)
        self.txtPassReg.configure(text_color="white", fg_color="#a80284", justify=RIGHT)
        self.txtPassReg.place(x=320, y=260)

        self.varRole = StringVar()
        self.RadioRoleAdmin = CTkRadioButton(self.frmReg, text="مدیر", variable=self.varRole, value="مدیر",
                                             font=('Tanha', 18))
        self.RadioRoleAdmin.place(x=320, y=310)

        self.RadioRoleStaff = CTkRadioButton(self.frmReg, text="پرسنل", variable=self.varRole, value="پرسنل",
                                             font=('Tanha', 18))
        self.RadioRoleStaff.place(x=400, y=310)

        self.btnRegister = CTkButton(self.frmReg, text="ثبت نام", command=self.OnClickRegisterNewUser,
                                     fg_color="#a80284", text_color="white", font=('Tanha', 12))
        self.btnRegister.bind("<Enter>", self.ChangeShape)
        self.btnRegister.bind("<Leave>", self.ResetShape)
        self.btnRegister.place(x=370, y=350)

        self.btnBack = CTkButton(self.frmReg, text="بازگشت", command=self.forgetReg,
                                 fg_color="#a80284", font=('Tanha', 12), text_color="white")
        self.btnBack.bind("<Enter>", self.ChangeShape)
        self.btnBack.bind("<Leave>", self.ResetShape)
        self.btnBack.place(x=1100, y=30)

    def report(self):
        d1 = self.vardate1.get()
        d2 = self.vardate2.get()
        try:
            sd = datetime.datetime.strptime(d1, '%Y-%m-%d').strftime('%Y-%m-%d')
            ed = datetime.datetime.strptime(d2, '%Y-%m-%d').strftime('%Y-%m-%d')
        except ValueError:
            messagebox.showerror("خطا", "فرمت تاریخ نامعتبر است.")
            return

        objbl = blshop()
        r = objbl.blreport(Customer, sd, ed)
        print(r)
        self.CleanCustomer()
        for item in r:
            self.tblCustomer.insert('', "end", values=[
                item.registration_date,
                item.address,
                item.phone_number,
                item.email,
                item.last_name,
                item.first_name,
                item.customer_id
            ])

    def calculate_number(self):
        print("calculate_number start")
        objbl = BLShop()
        r = objbl.blRead(Product)
        if r:
            obj = objbl.blReadByIdProduct(Product, self.varProductCodeIn.get())
            if obj:
                num = int(obj.number)
                print(num)
                print("calculate_number end")
                return num
            else:
                return 0
        else:
            return 0

    def Calculate_Price(self, event):
        try:
            result = int(self.ComboProductNumberIn.get()) * int(self.varProductPriceIn.get())
            print(result)
            self.varProductAllPriceIn.set(str(result))
        except ValueError:
            # اگر مقدار ورودی ها عدد نبودند
            self.varProductAllPriceIn.set("0")

    def OnClickRegisterNewUser(self):
        if self.FullName.get() == "":
            self.txtFullName.focus_set()
            messagebox.showwarning("توجه", "لطفا نام را وارد کنید")
        elif self.UserReg.get() == "":
            self.txtUserReg.focus_set()
            messagebox.showwarning("توجه", "لطفا نام کاربری را وارد کنید")
        elif self.PassReg.get() == "":
            self.txtPassReg.focus_set()
            messagebox.showwarning("توجه", "لطفا رمز عبور را وارد کنید")
        elif self.varRole.get() == "":
            messagebox.showwarning("توجه", "لطفا سمت را انتخاب کنید")
        else:
            # اینجا میتونی کد ثبت نام رو صدا بزنی یا هر کار دیگه
            print("اطلاعات ثبت نام کامل است")

    def show_text_invoice(self, text):
        # فرض می‌کنیم labelInvoice یک CTkLabel تعریف‌شده در InvoiceFrame است
        try:
            self.labelInvoice.configure(text=text)
            self.labelInvoice.place(x=150, y=5)  # موقعیت ویرایش‌پذیر است
        except AttributeError:
            # اگر labelInvoice تعریف نشده بود، تعریفش می‌کنیم
            self.labelInvoice = CTkLabel(self.InvoiceFrame, text=text, text_color="purple", font=("Vazir", 14))
            self.labelInvoice.place(x=150, y=5)

    def hide_text_invoice(self):
        if hasattr(self, 'labelInvoice'):
            self.labelInvoice.configure(text="")
            self.labelInvoice.place_forget()

    def show_text_customer(self, text):
        if text == "ثبت نام":
            self.label.place(x=362, y=50)
            self.label.configure(text=text)
        elif text == "حذف":
            self.label.place(x=365, y=150)
            self.label.configure(text=text)
        elif text == "ویرایش":
            self.label.place(x=362, y=90)
            self.label.configure(text=text)

    def show_text_product(self, text):
        if text == "ثبت نام":
            self.lblProduct.place(x=40, y=70)
            self.lblProduct.configure(text=text, text_color="purple")
        elif text == "حذف":
            self.lblProduct.place(x=60, y=200)
            self.lblProduct.configure(text=text, text_color="purple")
        elif text == "ویرایش":
            self.lblProduct.place(x=40, y=130)
            self.lblProduct.configure(text=text, text_color="purple")

    def hide_text_product(self):
        self.lblProduct.configure(text="")

    def hide_text(self):
        self.label.configure(text="")


    def CloseFrameProduct(self):
        self.ProductFrame.place_forget()
        self.lbl_wellcome.place(x=300, y=300)

    def ShowFrameInvoice(self):
        self.ProductFrame.place_forget()
        self.CustomerFrame.place_forget()
        self.ReminderFrame.place_forget()
        self.InvoiceFrame.place(x=20, y=20)
        self.frmReg.place_forget()
        self.txtInvoicedate.delete(0, "end")
        self.txtInvoicedate.insert(0, self.get_shamsidate())
        self.lbl_wellcome.place_forget()

    def ShowFrameCustomer(self):
        self.ProductFrame.place_forget()
        self.InvoiceFrame.place_forget()
        self.CustomerFrame.place(x=20, y=20)
        self.ReminderFrame.place_forget()
        self.frmReg.place_forget()
        self.txtRegDate.delete(0, "end")
        self.txtRegDate.insert(0, self.get_shamsidate())
        self.lbl_wellcome.place_forget()

    def ShowFrameProduct(self):
        self.InvoiceFrame.place_forget()
        self.CustomerFrame.place_forget()
        self.ReminderFrame.place_forget()
        self.frmReg.place_forget()
        self.lbl_wellcome.place_forget()

        self.ProductFrame.place(x=20, y=20)
        self.txtRegDate.delete(0, "end")
        self.txtRegDate.insert(0, self.get_shamsidate())

    def ShowFrameReg(self):
        self.ProductFrame.place_forget()
        self.CustomerFrame.place_forget()
        self.InvoiceFrame.place_forget()
        self.MenuInvoiceFrame.place_forget()
        self.ReminderFrame.place_forget()
        self.frmReg.place(x=20, y=20)
        print("نمایش فرم ثبت‌نام")

    def Login(self):
        objl = Login("", self.User.get(), self.Pass.get(), "")
        objbl = BLShop()
        result = objbl.bllogin(Login, objl)
        print(result)
        if result != False:
            if result[0].role == "مدیر":
                self.frmLogin.place_forget()
                # فقط یک بار place کافیست، این دو خط را اصلاح کردم:
                self.btnSetting.place(x=20, y=410)
            elif result[0].role == "پرسنل":
                self.frmLogin.place_forget()
        else:
            messagebox.showerror("خطا", "!نام کاربری یا رمز عبور اشتباه است")

    def AddCustomertoInvoice(self):
        self.varCustomerNameIn.set(self.varFirst_Name.get() + " " + self.varLast_Name.get())
        self.varCustomerCodeIn.set(self.varCustomer_Id.get())

    def FocusInEntry(self, e):
        if self.datetime_entry.get() == "YYYY-MM-DD HH:MM":
            print("FocusInEntry")
            self.datetime_entry.delete(0, "end")
            self.datetime_entry.configure(text_color="white")

    def FocusOutEntry(self, e):
        if self.datetime_entry.get() == "":
            self.datetime_entry.insert(0, "YYYY-MM-DD HH:MM")
            self.datetime_entry.configure(text_color="#b8b8b8")

    def RegistrationInvoice(self):
        try:
            objp = Invoice(
                # اگر invoice_id اتوماتیک است، این خط را حذف کن
                # invoice_id=self.varInvoiceCodeIn.get(),

                customer_id=self.varCustomerCodeIn.get(),
                product_id=self.varProductCodeIn.get(),
                product_brand=self.varProductBrandIn.get(),
                product_model=self.varProductModelIn.get(),
                one_price=self.varProductPriceIn.get(),
                date=self.varInvoiceDate.get()
            )
            objbl = BLShop()
            result = objbl.blAdd(objp)
            if result:
                self.LoadInvoice()  # این تابع باید تعریف شده باشه
                messagebox.showinfo("ثبت فاکتور", "فاکتور با موفقیت ثبت شد")
            else:
                messagebox.showerror("خطا", "ثبت فاکتور انجام نشد")
        except Exception as e:
            messagebox.showerror("خطا", f"خطا در ثبت فاکتور: {str(e)}")

    def CleanInvoice(self):
        for item in self.tblInvoice.get_children():
            self.tblInvoice.delete(item)

    def ShowMenuFrame(self):
        self.btnMenu1.place_forget()  # مخفی کردن دکمه منو وقتی منو باز است
        self.MenueFrame.place(x=1100, y=0)

    def HideMenuFrame(self):
        self.MenueFrame.place_forget()
        self.btnMenu1.place(x=1100, y=20)  # نمایش دوباره دکمه منو

    def ShowMenuFrameInvoice(self):
        self.ProductFrame.place_forget()
        self.CustomerFrame.place_forget()
        self.ReminderFrame.place_forget()
        self.InvoiceFrame.place(x=20, y=20)  # اصلاح این خط
        self.frmReg.place_forget()
        print("نمایش فریم منوی فاکتور")

    def ShowMenuFrameProduct(self):
        self.CustomerFrame.place_forget()
        self.ReminderFrame.place_forget()
        self.InvoiceFrame.place_forget()
        # حذف یا اصلاح self.MenuInvoiceFrame.place_forget()
        self.frmReg.place_forget()
        self.ProductFrame.place(x=20, y=20)
        print("نمایش فریم محصولات")

    def ShowMenuFrameReminder(self):
        self.ProductFrame.place_forget()
        self.CustomerFrame.place_forget()
        self.InvoiceFrame.place_forget()
        # حذف یا اصلاح self.MenuInvoiceFrame.place_forget()
        self.frmReg.place_forget()
        self.ReminderFrame.place(x=20, y=20)
        print("نمایش فریم یادآوری")

    def ChangeShape(self, e):
        e.widget.config(relief=SUNKEN)

    def ResetShape(self, e):
        e.widget.config(relief=RAISED)

    def forgetReg(self):
        self.frmReg.place_forget()

    def set_reminder(self):
        reminder_datetime_str = self.datetime_entry.get()
        message = self.message_entry.get()
        try:
            year, month, day_time = reminder_datetime_str.split("-")
            day, time_str = day_time.split(" ")
            hour, minute = map(int, time_str.split(":"))
            reminder_datetime = jdatetime.datetime(int(year), int(month), int(day), hour, minute).togregorian()

            current_datetime = datetime.now()
            print("hiiiii")
            print(reminder_datetime)
            print(current_datetime)
            if reminder_datetime > current_datetime and message:
                time_to_wait = (reminder_datetime - current_datetime).total_seconds()
                threading.Thread(target=self.remind, args=(time_to_wait, message)).start()
                self.datetime_entry.delete(0, END)
                self.message_entry.delete(0, END)
                messagebox.showinfo("یادآور تنظیم شد",
                                    f"یادآور برای {reminder_datetime} تنظیم شد.")
            else:
                messagebox.showerror("خطا", "لطفا یک تاریخ و پیام معتبر وارد کنید.")
        except ValueError:
            messagebox.showerror("خطا",
                                 "(YYYY-MM-DD HH:MM) لطفا فرمت تاریخ و زمان را به درستی وارد کنید")

    def remind(self, seconds, message):
        time.sleep(seconds)
        messagebox.showinfo("یادآور", message)

    def get_shamsidate(self):
        now = jdatetime.datetime.now()
        return now.strftime('%Y-%m-%d')

    def CloseFrameCustomer(self):
        self.CustomerFrame.place_forget()
        self.lbl_wellcome.place(x=300, y=300)

    def CloseFrameProduct(self):
        self.ProductFrame.place_forget()
        self.lbl_wellcome.place(x=300, y=300)

    def ShowHideSearchCustomer(self):
        if self.SearchCustomerFrame.winfo_ismapped():
            self.SearchCustomerFrame.place_forget()
        else:
            self.SearchCustomerFrame.place(x=90, y=38)

    def ShowHideReportCustomer(self):
        if self.ReportCustomerFrame.winfo_ismapped():
            self.ReportCustomerFrame.place_forget()
        else:
            self.ReportCustomerFrame.place(x=80, y=85)

    def SearchCustomer(self):
        srch = self.varSearchCustomer.get()
        if srch == "":
            self.LoadCustomer()
        else:
            objbl = BLShop()
            result = objbl.blSearch(Customer, srch)
            if result != []:
                self.CleanCustomer()
                for item in result:
                    self.tblCustomer.insert('', "end", values=[item.registration_date, item.address,
                                                               item.phone_number, item.email, item.last_name,
                                                               item.first_name, item.customer_id])

    def ShowPass(self):
        if self.txtPass.cget('show') == '*':
            self.txtPass.configure(show='')
        else:
            self.txtPass.configure(show='*')

    # --------------------------------------- CRUD-Customer ----------------------------------------------------

    def RegistrationCustomer(self):
        if not self.isExistCustomerByEmailOrPhone():
            objcs = Customer(
                first_name=self.varFirst_Name.get(),
                last_name=self.varLast_Name.get(),
                email=self.varEmail.get(),
                phone_number=self.varPhoneNumber.get(),
                address=self.varAddress.get(),
                registration_date=self.varRegDate.get()
            )
            objbl = BLShop()
            result = objbl.blAdd(objcs)
            if result:
                self.LoadCustomer()
                messagebox.showinfo("ثبت نام", "ثبت نام با موفقیت انجام شد")
            else:
                messagebox.showwarning("خطا", "ثبت نام انجام نشد")
        else:
            messagebox.showwarning("تکراری", "فرد قبلا ثبت نام شده")

    def RegistrationProduct(self):
        # ابتدا یک شی Product جدید با مقادیر ورودی می‌سازیم
        new_product = Product(
            product_brand=self.varProductBrand.get(),
            model=self.varProductModel.get(),
            size=self.varProductSize.get(),
            weigth=self.varProductWeight.get(),
            price=self.varProductPrice.get(),
            battry=self.varProductBattry.get(),
            internal=self.varProductInternal.get(),
            ram=self.varProductRAM.get(),
            camera=self.varProductCamera.get(),
            selfie=self.varProductSelfie.get(),
            os=self.varProductOS.get(),
            number=self.varProductNumber.get()
        )

        try:
            objbl = BLShop()  # فرض کردم blshop کلاس لایه تجاری شماست که session رو مدیریت می‌کنه
            result = objbl.blAdd(new_product)  # تابع blAdd برای افزودن شی جدید به دیتابیس
            if result:
                self.LoadProduct()  # فرض بر اینه که تابعی داری برای بارگذاری محصولات و نمایش توی جدول
                messagebox.showinfo("ثبت محصول", "محصول با موفقیت ثبت شد")
            else:
                messagebox.showerror("خطا", "ثبت محصول انجام نشد")
        except Exception as e:
            messagebox.showerror("خطا", f"خطا در ثبت محصول: {str(e)}")

    def RegistrationInvoice(self):
        try:
            customer_id = self.varCustomerCodeIn.get()
            product_id = self.varProductCodeIn.get()

            # چک کردن وجود شناسه‌ها
            objbl = BLShop()
            if not objbl.blReadById(Customer, customer_id):
                messagebox.showerror("خطا", "مشتری انتخاب شده در دیتابیس وجود ندارد.")
                return
            if not objbl.blReadByIdProduct(Product, product_id):
                messagebox.showerror("خطا", "کالا انتخاب شده در دیتابیس وجود ندارد.")
                return

            invoice_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            number = int(self.ComboProductNumberIn.get() or 1)
            on_price = float(self.varProductPriceIn.get() or 0.0)

            new_invoice = Invoice(
                customer_id=customer_id,
                product_id=product_id,
                number=str(number),
                on_price=str(on_price),
                customer_name=self.varCustomerNameIn.get() or "",
                product_brand=self.varProductBrandIn.get() or "",
                product_model=self.varProductModelIn.get() or "",
                date=invoice_date
            )

            result = objbl.blAdd(new_invoice)
            if result:
                self.LoadInvoice()
                messagebox.showinfo("ثبت فاکتور", "فاکتور با موفقیت ثبت شد")
            else:
                messagebox.showerror("خطا", "ثبت فاکتور انجام نشد")

        except Exception as e:
            messagebox.showerror("خطا", f"خطا در ثبت فاکتور: {str(e)}")

    def CleanCustomer(self):
        for item in self.tblCustomer.get_children():
            self.tblCustomer.delete(item)

    def LoadCustomer(self):
        self.CleanCustomer()
        objbl = BLShop()
        lstCustomer = objbl.blRead(Customer)
        if lstCustomer:
            for item in lstCustomer:
                self.tblCustomer.insert('', "end", values=[
                    item.registration_date,
                    item.address,
                    item.phone_number,
                    item.email,
                    item.last_name,
                    item.first_name,
                    item.customer_id
                ])

    def LoadInvoice(self):
        self.CleanInvoice()  # پاک کردن جدول فاکتورها

        objbl = BLShop()
        lstInvoice = objbl.blRead(Invoice)  # خواندن همه فاکتورها

        if lstInvoice:
            for item in lstInvoice:
                # مقداردهی امن برای هر فیلد با پیش‌فرض
                invoice_id = getattr(item, 'invoice_id', "")
                customer_id = getattr(item, 'customer_id', "")
                date = getattr(item, 'date', "")
                number = 0
                on_price = 0.0

                try:
                    number = int(getattr(item, 'number', 0))
                except ValueError:
                    number = 0

                try:
                    on_price = float(getattr(item, 'on_price', 0.0))
                except ValueError:
                    on_price = 0.0

                total_price = number * on_price

                customer_name = getattr(item, 'customer_name', "")
                product_brand = getattr(item, 'product_brand', "")
                product_model = getattr(item, 'product_model', "")
                product_code = getattr(item, 'product_id', "")

                # اضافه کردن ردیف به جدول با ترتیب درست ستون‌ها
                self.tblInvoice.insert('', "end", values=[
                    date,  # #1: تاریخ خرید
                    total_price,  # #2: قیمت کل
                    on_price,  # #3: قیمت واحد
                    product_model,  # #4: مدل
                    product_brand,  # #5: برند
                    customer_name,  # #6: نام مشتری
                    number,  # #7: تعداد
                    product_code,  # #8: کد کالا
                    customer_id,  # #9: کد مشتری
                    invoice_id  # #10: کد فاکتور
                ])

    def GetSelectionProduct(self, event):
        selected = self.tblProduct.selection()
        if selected:
            SelectRow = selected[0]
            values = self.tblProduct.item(SelectRow)['values']
            self.varProductNumberIn.set(values[0])  # موجودی
            self.varProductPriceIn.set(values[1])  # قیمت
            self.varProductSelfieIn.set(values[2])  # دوربین سلفی
            self.varProductCameraIn.set(values[3])  # دوربین اصلی
            self.varProductRamIn.set(values[4])  # رم
            self.varProductInternalIn.set(values[5])  # حافظه داخلی
            self.varProductBatteryIn.set(values[6])  # باتری
            self.varProductOsIn.set(values[7])  # سیستم عامل
            self.varProductWeightIn.set(values[8])  # وزن
            self.varProductSizeIn.set(values[9])  # ابعاد
            self.varProductModelIn.set(values[10])  # مدل
            self.varProductBrandIn.set(values[11])  # برند
            self.varProductCodeIn.set(values[12])  # کد کالا

    def GetSelectionCustomer(self, e):
        selected = self.tblCustomer.selection()
        if selected:
            SelectRow = selected[0]
            values = self.tblCustomer.item(SelectRow)['values']
            self.varCustomer_Id.set(values[6])
            self.varFirst_Name.set(values[5])
            self.varLast_Name.set(values[4])
            self.varEmail.set(values[3])
            self.varPhoneNumber.set(values[2])
            self.varAddress.set(values[1])
            self.varRegDate.set(values[0])

    def DeleteCustomer(self):
        ask = messagebox.askyesno("توجه", f"آیا از حذف این داده {self.varCustomer_Id.get()} مطمئن هستید؟")
        if ask:
            objbl = BLShop()
            result = objbl.blDelete(Customer, self.varCustomer_Id.get())
            if result == True:
                self.LoadCustomer()
                messagebox.showinfo("عملیات موفق", "عملیات حذف با موفقیت انجام شد")
            else:
                messagebox.showerror("خطا", "حذف انجام نشد")

    def EditCustomer(self):
        if self.isExistCustomer():
            objbl = BLShop()
            result = objbl.UpdateDynamic(
                Customer,
                self.varCustomer_Id.get(),
                first_name=self.varFirst_Name.get(),
                last_name=self.varLast_Name.get(),
                email=self.varEmail.get(),
                phone_number=self.varPhoneNumber.get(),
                address=self.varAddress.get(),
                registration_date=self.varRegDate.get()
            )
            if result == True:
                self.LoadCustomer()
                messagebox.showinfo("عملیات موفق", "ویرایش با موفقیت انجام شد")
            else:
                messagebox.showerror("خطا", "ویرایش انجام نشد. مشتری یافت نشد.")
        else:
            messagebox.showerror("خطا", "کاربر یافت نشد")

    def isExistCustomer(self):
        """
        بررسی می‌کند آیا مشتری با شناسه وارد شده وجود دارد یا خیر.
        """
        try:
            # تبدیل شناسه مشتری به عدد
            customer_id_int = int(self.varCustomer_Id.get())
        except ValueError:
            # اگر شناسه معتبر نباشد، False برگردان
            return False

        # ایجاد شیء BLShop و خواندن مشتری بر اساس شناسه
        objbl = BLShop()
        obj = objbl.blReadById(Customer, customer_id_int)

        # اگر مشتری یافت شد True، در غیر اینصورت False
        return obj is not None

    def DeleteProduct(self):
        try:
            product_id = self.varProductId.get()
            print(f"کد محصول برای حذف: {product_id} (نوع: {type(product_id)})")

            ask = messagebox.askyesno("توجه", f"آیا از حذف محصول با کد {product_id} مطمئن هستید؟")
            print(f"پاسخ کاربر به سوال حذف: {ask}")

            if not ask:
                print("حذف توسط کاربر لغو شد")
                return

            objbl = BLShop()
            result = objbl.blDelete(Product, product_id)

            print(f"نتیجه حذف: {result}")

            if result:
                self.LoadProduct()  # بارگذاری دوباره محصولات
                messagebox.showinfo("موفق", "محصول با موفقیت حذف شد")
            else:
                messagebox.showerror("خطا", "حذف محصول انجام نشد")

        except Exception as e:
            print(f"خطا در DeleteProduct: {e}")

    def LoadProduct(self):
        for item in self.tblProduct.get_children():
            self.tblProduct.delete(item)

        objbl = BLShop()
        lstProduct = objbl.blRead(Product)
        if lstProduct:
            for item in lstProduct:
                self.tblProduct.insert('', "end", values=[
                    item.number,  # موجودی (#1)
                    item.price,  # قیمت (#2)
                    item.selfie,  # دوربین سلفی (#3)
                    item.camera,  # دوربین اصلی (#4)
                    item.ram,  # رم (#5)
                    item.internal,  # حافظه (#6)
                    item.battry,  # باتری (#7)
                    item.os,  # سیستم عامل (#8)
                    item.weigth,  # وزن (#9)
                    item.size,  # ابعاد (#10)
                    item.model,  # مدل (#11)
                    item.product_brand,  # برند (#12)
                    item.product_id  # کد کالا (#13)
                ])

    def EditProduct(self):
        try:
            product_id = self.varProductCodeIn.get()
            if not product_id:
                messagebox.showwarning("خطا", "ابتدا یک محصول را از جدول انتخاب کنید")
                return

            try:
                product_id = int(product_id)
            except ValueError:
                messagebox.showerror("خطا", "شناسه محصول نامعتبر است")
                return

            # گرفتن داده‌های فرم (دقت کن متغیرها در کلاس تعریف شده باشند)
            updated_data = {
                "product_brand": self.varProductBrandIn.get(),
                "model": self.varProductModelIn.get(),
                "size": self.varProductSizeIn.get(),
                "weigth": self.varProductWeightIn.get(),
                "price": self.varProductPriceIn.get(),
                "battry": self.varProductBatteryIn.get(),
                "internal": self.varProductInternalIn.get(),
                "ram": self.varProductRamIn.get(),
                "camera": self.varProductCameraIn.get(),
                "selfie": self.varProductSelfieIn.get(),
                "os": self.varProductOsIn.get(),
                "number": self.varProductNumberIn.get()
            }

            print("در حال فراخوانی blUpdateDynamic با داده‌ها:", updated_data)

            objbl = BLShop()
            result = objbl.blUpdateDynamic(Product, product_id, **updated_data)

            print("نتیجه ویرایش:", result)

            if result:
                self.LoadProduct()
                messagebox.showinfo("ویرایش محصول", "اطلاعات محصول با موفقیت بروزرسانی شد")
            else:
                messagebox.showerror("خطا", "ویرایش محصول انجام نشد")

        except Exception as e:
            messagebox.showerror("خطا", f"خطا در ویرایش محصول: {str(e)}")

    def CleanProduct(self):
        for item in self.tblProduct.get_children():
            self.tblProduct.delete(item)

    def AddProductInvoice(self):
        # خواندن اطلاعات محصول از فیلدهای فرم
        product_id = self.varProductCodeIn.get()
        product_brand = self.varProductBrandIn.get()
        product_model = self.varProductModelIn.get()
        one_price = self.varProductPriceIn.get()
        number = self.ComboProductNumberIn.get()
        customer_name = self.varCustomerNameIn.get()
        invoice_id = self.varInvoiceCodeIn.get()
        date = self.varInvoiceDate.get()

        # بررسی کامل بودن فیلدها
        if not product_id or not number or not customer_name:
            messagebox.showwarning("هشدار", "لطفاً تمامی فیلدها را کامل کنید.")
            return

        # اضافه‌کردن به جدول گرافیکی (مثلاً tblInvoice)
        self.tblInvoice.insert("", "end", values=[
            invoice_id,
            customer_name,
            product_id,
            product_brand,
            product_model,
            one_price,
            number,
            date
        ])

        # پاک کردن فیلدهای ورودی پس از اضافه‌کردن
        self.varProductCodeIn.set("")
        self.varProductBrandIn.set("")
        self.varProductModelIn.set("")
        self.varProductPriceIn.set("")
        self.ComboProductNumberIn.set("1")

    def GetSelectionProduct(self, event):
        selected = self.tblProduct.selection()
        if selected:
            SelectRow = selected[0]
            values = self.tblProduct.item(SelectRow)['values']
            self.varProductNumber.set(values[0])  # موجودی
            self.varProductPrice.set(values[1])  # قیمت
            self.varProductSelfie.set(values[2])  # دوربین سلفی
            self.varProductCamera.set(values[3])  # دوربین اصلی
            self.varProductRAM.set(values[4])  # رم
            self.varProductInternal.set(values[5])  # حافظه داخلی
            self.varProductBattry.set(values[6])  # باتری
            self.varProductOS.set(values[7])  # سیستم عامل
            self.varProductWeight.set(values[8])  # وزن
            self.varProductSize.set(values[9])  # ابعاد
            self.varProductModel.set(values[10])  # مدل
            self.varProductBrand.set(values[11])  # برند
            self.varProductId.set(values[12])  # کد کالا

    def ToggleMenuFrame(self):
        if self.MenueFrame.winfo_ismapped():
            self.MenueFrame.place_forget()
            self.PlaceMenuButton()
        else:
            width = self.master.winfo_width()
            self.MenueFrame.place(x=width - 220, y=0)
            self.PlaceMenuButton()

    def ShowRightMenu(self):
        width = self.master.winfo_width()
        self.MenueFrame.place(x=width - 220, y=0)

    def PlaceMenuButton(self):
        width = self.master.winfo_width()
        # If menu is visible, keep the button to the left of it; else stick to the right edge
        if hasattr(self, 'MenueFrame') and self.MenueFrame.winfo_ismapped():
            self.btnMenu1.place(x=max(10, width - 220 - 65), y=20)
        else:
            self.btnMenu1.place(x=width - 55, y=20)

    def OnResize(self, event):
        width = self.master.winfo_width()

        if hasattr(self, 'btnMenu1') and self.btnMenu1.winfo_exists():
            # Follow same positioning as PlaceMenuButton
            if hasattr(self, 'MenueFrame') and self.MenueFrame.winfo_ismapped():
                self.btnMenu1.place(x=max(10, width - 220 - 65), y=20)
            else:
                self.btnMenu1.place(x=width - 55, y=20)

        if hasattr(self, 'MenueFrame') and self.MenueFrame.winfo_exists():
            if self.MenueFrame.winfo_ismapped():
                self.MenueFrame.place(x=width - 220, y=0)

    def test_find_product(self, product_id):
        repos = Repository()
        p = repos.ReadByIdProduct(Product, product_id)
        if p:
            try:
                print(f"محصول پیدا شد: id={p.product_id}, brand={p.product_brand}, model={p.model}")
            except Exception:
                print("محصول پیدا شد (جزئیات قابل چاپ نبود).", p)
        else:
            print("محصول با این id یافت نشد.")

    def OnProductSelect(self, event):
        selected_item = self.tblProduct.focus()
        if not selected_item:
            return
        values = self.tblProduct.item(selected_item, "values")
        if not values:
            return
        try:
            product_id = int(values[12])  # ستون ۱۳ (index 12) باید کد محصول باشه
            self.varProductId.set(product_id)
            print(f"کد محصول انتخاب شده: {product_id}")
        except Exception as e:
            print("خطا در خواندن کد محصول:", e)

    def isExistCustomerByEmailOrPhone(self):
        email = self.varEmail.get()
        phone = self.varPhoneNumber.get()
        objbl = BLShop()
        exists = objbl.blCheckCustomerExistByEmailOrPhone(email, phone)
        return exists

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from DAL.Repository import Repository
from BE.beShop import *

class BLShop:  # اصلاح: blshop → BLShop برای رعایت نام‌گذاری کلاس‌ها

    def blAdd(self, obj):
        repos = Repository()
        result = repos.Add(obj)
        return result

    def blRead(self, TableName):
        repos = Repository()
        result = repos.Read(TableName)
        return result

    def blReadById(self, TableName, id):  # اصلاح: ورودی id رو اضافه کردم
        repos = Repository()
        result = repos.ReadByIdCustomer(TableName, id)  # فرض بر اینکه نوع ID مربوط به مشتری است
        return result

    def blDelete(self, TableName, id):
        repos = Repository()
        if TableName == Product:
            obj = repos.ReadByIdProduct(TableName, id)
        else:
            obj = repos.ReadByIdCustomer(TableName, id)

        if not obj:
            print("هیچ رکوردی با این شناسه پیدا نشد!")
            return False

        result = repos.Delete(obj)
        return result

    def blReadByIdProduct(self, TableName, id):
        repos = Repository()
        return repos.ReadByIdProduct(TableName, id)

    def blUpdatePersonal(self, TableName, id, datenew):
        repos = Repository()
        obj = repos.ReadByIdCustomer(TableName, id)
        return repos.UpdatePersonal(obj, datenew)

    def UpdateDynamic(self, table_class, record_id, **kwargs):
        """
        آپدیت یک رکورد از جدول مشخص

        پارامترها:
        table_class : کلاس مدل (مثلاً Customer)
        record_id   : شناسه رکورد (customer_id)
        kwargs      : ستون‌ها و مقادیر جدید به صورت key=value
        """

        # پیدا کردن شیء قدیمی با نام ستون واقعی
        oldobj = session.query(table_class).filter_by(customer_id=record_id).first()
        if oldobj is None:
            print("خطا: شیء قدیمی برای آپدیت پیدا نشد!")
            return False

        # بروزرسانی فیلدها
        for key, val in kwargs.items():
            if hasattr(oldobj, key):
                setattr(oldobj, key, val)
            else:
                print(f"ویژگی {key} در مدل وجود ندارد!")

        # ذخیره تغییرات
        try:
            session.commit()
            print("بروزرسانی موفق بود.")
            return True
        except Exception as e:
            print("خطا هنگام بروزرسانی:", e)
            session.rollback()
            return False

    def blSearch(self, TableName, search):
        repos = Repository()
        lstobj = repos.Search(TableName, search)  # اصلاح: lstobj رو جایگزین `obj` کردم و برگردوندم
        return lstobj


    def blExist(self, TableName, newobj):
        repos = Repository()
        result = repos.Exist(TableName, newobj)
        return result

    def blLogin(self, TableName, newobj):
        repos = Repository()
        result = repos.Login(TableName, newobj)
        return result

    def blReport(self, TableName, D1, D2):  # اصلاح: تابع اشتباهی `Login` صدا زده بود!
        repos = Repository()
        result = repos.report(TableName, D1, D2)
        return result

    def blCheckCustomerExistByEmailOrPhone(self, email, phone):
        # نیازی به ساختن Repository نیست
        # مستقیم از session استفاده کن
        exists_email = session.query(Customer).filter(Customer.email == email).first()
        exists_phone = session.query(Customer).filter(Customer.phone_number == phone).first()
        return exists_email is not None or exists_phone is not None
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker  # اصلاح: sessionmaker از orm باید بیاد
from sqlalchemy import and_


# اتصال به پایگاه داده
engine = create_engine('mssql+pyodbc://@./Mobileshop?driver=ODBC+Driver+17+for+SQL+Server')
Sessions = sessionmaker(bind=engine)
session = Sessions()  # اصلاح: اسم درست شده بود sesssions

# CRUD
class Repository:
    # اضافه کردن داده
    def Add(self, obj):
        session.add(obj)
        session.commit()
        return True

    # خواندن همه داده‌ها
    def Read(self, TableName):
        return session.query(TableName).all()

    # خواندن با شناسه مشتری
    def ReadByIdCustomer(self, TableName, id):
        return session.query(TableName).filter(TableName.customer_id == id).first()

    # خواندن با شناسه محصول
    def ReadByIdProduct(self, TableName, id):
        return session.query(TableName).filter(TableName.product_id == id).first()


    # حذف داده
    def Delete(self, obj):
        try:
            session.delete(obj)
            session.commit()
            print("حذف موفقیت‌آمیز بود (Repository).")
            return True
        except Exception as e:
            print(f"خطا در حذف از دیتابیس (Repository): {e}")
            session.rollback()
            return False


    # آپدیت اطلاعات شخصی
    def UpdatePersonal(self, objold, objnew):
        objold.prs_name = objnew.prs_name
        objold.prs_family = objnew.prs_family
        objold.prs_age = objnew.prs_age
        objold.prs_date = objnew.prs_date
        objold.prs_ghodrati = objnew.prs_ghodrati
        objold.prs_havazi = objnew.prs_havazi
        session.commit()
        return True

    # آپدیت پویا
    def UpdateDynamic(self, oldobj, **kwargs):
        if oldobj is None:
            print("خطا: شیء قدیمی برای آپدیت پیدا نشد!")
            return False  # یا هر کاری که مناسب پروژه‌ت هست
        print(kwargs)
        for key, val in kwargs.items():
            setattr(oldobj, key, val)
        session.commit()
        return True

    # جستجو
    def Search(self, TableName, search):
        result = session.query(TableName).filter(
            (TableName.customer_id.like(f"%{search}%")) |
            (TableName.first_name.like(f"%{search}%")) |
            (TableName.last_name.like(f"%{search}%")) |
            (TableName.email.like(f"%{search}%")) |
            (TableName.phone_number.like(f"%{search}%")) |
            (TableName.address.like(f"%{search}%")) |
            (TableName.registration_date.like(f"%{search}%"))
        ).all()
        return result



    def Exist(self, TableName, newobj):
        result = session.query(TableName).filter(
            and_(
                TableName.first_name == newobj.first_name,
                TableName.last_name == newobj.last_name,
                TableName.phone_number == newobj.phone_number
            )
        ).first()
        return result is not None

    # ورود با نام کاربری و رمز عبور
    def Login(self, TableName, newobj):
        result = session.query(TableName).filter(
            (TableName.username == newobj.first_username) &
            (TableName.password == newobj.password)
        ).all()
        return result != []

    # گزارش بین دو تاریخ
    def report(self, TableName, D1, D2):
        return session.query(TableName).filter(
            TableName.registration_date.between(D1, D2)
        ).all()

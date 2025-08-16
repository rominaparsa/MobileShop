import jdatetime
from sqlalchemy import create_engine, Column, Integer, NVARCHAR, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

engine = create_engine('mssql+pyodbc://@./Mobileshop?driver=ODBC+Driver+17+for+SQL+Server')

# Base ایجاد یک شی
Base = declarative_base()

# تابع گرفتن تاریخ شمسی
def get_shamsidate():
    now = jdatetime.datetime.now()
    return now.strftime('%Y-%m-%d')

# مدل مشتری
class Customer(Base):
    __tablename__ = 'Customer'  # اصلاح اشتباه تایپی: __tablname__ → __tablename__
    customer_id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(NVARCHAR)
    last_name = Column(NVARCHAR)
    email = Column(NVARCHAR)
    phone_number = Column(NVARCHAR)
    address = Column(NVARCHAR)
    registration_date = Column(NVARCHAR, default=get_shamsidate)  # اصلاح: defult → default
    Invoice = relationship("Invoice", back_populates="Customer")

# بک‌آپ مشتری
class BackupCustomer(Base):
    __tablename__ = 'BackupCustomer'
    customer_id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(NVARCHAR)
    last_name = Column(NVARCHAR)
    email = Column(NVARCHAR)
    phone_number = Column(NVARCHAR)
    address = Column(NVARCHAR)

# مدل محصول
class Product(Base):
    __tablename__ = 'Product'
    product_id = Column(Integer, primary_key=True, autoincrement=True)
    product_brand = Column(NVARCHAR)
    model = Column(NVARCHAR)
    size = Column(NVARCHAR)
    weigth = Column(NVARCHAR)
    price = Column(NVARCHAR)
    battry = Column(NVARCHAR)
    internal = Column(NVARCHAR)
    ram = Column(NVARCHAR)
    camera = Column(NVARCHAR)
    selfie = Column(NVARCHAR)
    os = Column(NVARCHAR)
    number = Column(NVARCHAR)
    Invoice = relationship("Invoice", back_populates="Product")

# مدل فاکتور
class Invoice(Base):
    __tablename__ = 'Invoice'
    invoice_id = Column(Integer, primary_key=True, autoincrement=True)
    customer_id = Column(Integer, ForeignKey('Customer.customer_id'))
    Customer = relationship("Customer", back_populates="Invoice")

    product_id = Column(Integer, ForeignKey('Product.product_id'))
    Product = relationship("Product", back_populates="Invoice")

    number = Column(NVARCHAR)
    customer_name = Column(NVARCHAR)
    product_brand = Column(NVARCHAR)
    product_model = Column(NVARCHAR)
    on_price = Column(NVARCHAR)
    date = Column(NVARCHAR, default=get_shamsidate)  # اصلاح: get_shmsidate → get_shamsidate

# جدول ورود
class Login(Base):
    __tablename__ = 'Login'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(NVARCHAR)      # نام اپراتور
    username = Column(NVARCHAR)  # نام کاربری
    password = Column(NVARCHAR)  # رمز عبور
    role = Column(NVARCHAR)      # سطح دسترسی

    def __init__(self, Name, UserName, Password, Role):
        self.name = Name
        self.username = UserName
        self.password = Password
        self.role = Role



# ساخت جداول
Base.metadata.create_all(engine)  # اصلاح: creat_all → create_all

# ساخت سشن و ورود اولیه
Sessions = sessionmaker(bind=engine)
session = Sessions()

user_exist = session.query(Login).count() > 0
if not user_exist:  # اصلاح: user_eexist → user_exist
    firstlogin = Login("Default", "User1", "1234", "مدیر")
    session.add(firstlogin)
    session.commit()

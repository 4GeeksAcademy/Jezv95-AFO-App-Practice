from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean,Date
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, timezone, date

db = SQLAlchemy()

#-------- Usuario --------------------------------------------------------------------------------------------------------------------------

class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    


    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            # do not serialize the password, its a security breach
        }

#-------- Cliente --------------------------------------------------------------------------------------------------------------------------

class Client(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=False, nullable=False)
    phone:  Mapped[int] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=False, nullable=False)
    rutid: Mapped[int] = mapped_column(nullable=False)
    bill_name: Mapped[str] = mapped_column(String(120), unique=False, nullable=False)
    bill_area: Mapped[str] = mapped_column(String(120), unique=False, nullable=False)
    bill_direction: Mapped[str] = mapped_column(String(120), unique=False, nullable=False)
    
    


    def serialize(self):
        return {
            "id": self.id,
            "nombre": self.name,
            "phone": self.phone,
            "email": self.email,
            "rutid":self.rutid,
            "bill_name": self.bill_name,
            "bill_area": self.bill_area,
            "bill_direction":self.bill_direction
            # do not serialize the password, its a security breach
        }
    
#-------- Orden --------------------------------------------------------------------------------------------------------------------------
    
class Order(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    order_date: Mapped[date] = mapped_column(db.Date, default=date.today , nullable=False)
    description: Mapped[str] = mapped_column(String, unique=False, nullable=False)
    price: Mapped[int] = mapped_column(nullable=False)
    tax: Mapped[int] = mapped_column(nullable=False)
    amount_paid:  Mapped[int] = mapped_column(nullable=False)
    amount_debt:  Mapped[int] = mapped_column(nullable=False)
    finish_date: Mapped[date] = mapped_column(db.Date, nullable=True)
    
	# Cliente_ID		Pay_method_id	
    
    def serialize(self):

        formatted_paid = f"${self.amount_paid:,.0f}".replace(",", ".")
        formatted_price = f"${self.price:,.0f}".replace(",", ".")
        formatted_debt = f"${self.amount_debt:,.0f}".replace(",", ".")


        return {
           "id": self.id,
            "order_date": self.order_date.isoformat() if self.order_date else None,
            "description": self.description,
            "price": formatted_price,
            "tax": self.tax,
            "amount_paid": formatted_paid,
            "amount_debt": formatted_debt,
            "finish_date": self.finish_date.isoformat() if self.finish_date else None
        }
    
#-------- Metodo de pago --------------------------------------------------------------------------------------------------------------------------
    
class Pay_method(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    pay_method: Mapped[str] = mapped_column(String(120), unique=False, nullable=False)

    def serialize(self):
        return {
            "id": self.id,
            "pay_method":self.pay_method
            # do not serialize the password, its a security breach
        }
#-------- Task --------------------------------------------------------------------------------------------------------------------------

class Task(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    task_state: Mapped[str] = mapped_column(String(120), unique=False, nullable=False)
    tax_state: Mapped[str] = mapped_column(String(120), unique=False, nullable=False)

    #id	Order_ID

    def serialize(self):
        return {
            "id": self.id,
            "task_state":self.task_state,
            "tax_state":self.tax_state

            # do not serialize the password, its a security breach
        }
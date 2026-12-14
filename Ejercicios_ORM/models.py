from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from Ejercicios_ORM.database import Base

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(120), unique=True, nullable=False)

    address = relationship("Address", back_populates="user", cascade= "all, delete-orphan")
    cars = relationship("Car", back_populates="user", cascade= "all, delete-orphan")

class Car(Base):

    __tablename__ = "cars"

    id = Column(Integer, primary_key=True)
    make = Column(String(100), nullable=False)
    model = Column(String(100), nullable=False)
    year = Column(Integer, nullable=False)

    user_id = Column(Integer, ForeignKey("users.id", nullable=False))

    user = relationship("User", back_populates="cars")

class Address(Base):

    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True)
    street = Column(String(200), nullable=False)
    city = Column(String(100), nullable=False)
    state = Column(String(100), nullable=False)
    zip_code = Column(String(20), nullable=False)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    user = relationship("User", back_populates="address")

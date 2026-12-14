from sqlalchemy.orm import sessionmaker
from Ejercicios_ORM.database import engine
from Ejercicios_ORM.models import User, Car, Address

Session = sessionmaker(bind=engine)

class UserService:
    def __init__(self):
        self.session = Session()

    def create_user(self, name, email):
        new_user = User(name=name, email=email)
        self.session.add(new_user)
        self.session.commit()
        return new_user

    def get_user(self, user_id):
        return self.session.query(User).filter_by(id=user_id).first()

    def update_user(self, user_id, name=None, email=None):
        user = self.get_user(user_id)
        if user:
            if name:
                user.name = name
            if email:
                user.email = email
            self.session.commit()
        return user

    def delete_user(self, user_id):
        user = self.get_user(user_id)
        if user:
            self.session.delete(user)
            self.session.commit()

class CarService:
    def __init__(self):
        self.session = Session()

    def create_car(self, make, model, year, user_id):
        new_car = Car(make=make, model=model, year=year, user_id=user_id)
        self.session.add(new_car)
        self.session.commit()
        return new_car

    def get_car(self, car_id):
        return self.session.query(Car).filter_by(id=car_id).first()

    def update_car(self, car_id, make=None, model=None, year=None):
        car = self.get_car(car_id)
        if car:
            if make:
                car.make = make
            if model:
                car.model = model
            if year:
                car.year = year
            self.session.commit()
        return car

    def delete_car(self, car_id):
        car = self.get_car(car_id)
        if car:
            self.session.delete(car)
            self.session.commit()

    def associate_car_with_user(self, car_id, user_id):
        car = self.get_car(car_id)
        if car:
            car.user_id = user_id
            self.session.commit()
        return car

class AddressService:
    def __init__(self):
        self.session = Session()

    def create_address(self, street, city, state, zip_code, user_id):
        new_address = Address(street=street, city=city, state=state, zip_code=zip_code, user_id=user_id)
        self.session.add(new_address)
        self.session.commit()
        return new_address

    def get_address(self, address_id):
        return self.session.query(Address).filter_by(id=address_id).first()

    def update_address(self, address_id, street=None, city=None, state=None, zip_code=None):
        address = self.get_address(address_id)
        if address:
            if street:
                address.street = street
            if city:
                address.city = city
            if state:
                address.state = state
            if zip_code:
                address.zip_code = zip_code
            self.session.commit()
        return address

    def delete_address(self, address_id):
        address = self.get_address(address_id)
        if address:
            self.session.delete(address)
            self.session.commit()
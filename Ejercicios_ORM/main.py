from services import (UserService, CarService, AddressService)

users = UserService()
cars = CarService()
addresses = AddressService()

# Create a new user
new_user = users.create_user(name="John Doe", email="john.doe@example.com")
print(f"Created User: {new_user.name}, Email: {new_user.email}")

# Create a new car for the user
new_car = cars.create_car(make="Toyota", model="Camry", year=2020, user_id=new_user.id)
print(f"Created Car: {new_car.make} {new_car.model}, Year: {new_car.year}")

# Create a new address for the user
new_address = addresses.create_address(street="123 Main St", city="Anytown", state="CA", zip_code="12345", user_id=new_user.id)
print(f"Created Address: {new_address.street}, {new_address.city}, {new_address.state}, {new_address.zip_code}")

# Search users
searched_users = users.search_users(name="John Doe")
for user in searched_users:
    print(f"Searched User: {user.name}, Email: {user.email}, ID: {user.id}")

# search cars
searched_cars = cars.search_cars(make="Toyota")
for car in searched_cars:
    print(f"Searched Car: {car.make} {car.model}, Year: {car.year}, User ID: {car.user_id}")

# search addresses
searched_addresses = addresses.search_addresses(city="Anytown")
for address in searched_addresses:
    print(f"Searched Address: {address.street}, {address.city}, {address.state}, {address.zip_code}, User ID: {address.user_id}")



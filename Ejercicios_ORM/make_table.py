from database import engine
from models import Base

Base.metadata.create_all(engine)

print("Tables created successfully.")
print("The tables were created if they did not exist.")
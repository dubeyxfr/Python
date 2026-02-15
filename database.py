from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Create engine
engine = create_engine(DATABASE_URL)

# Create session
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()


# Function to test connection
def connect_db():
    try:
        with engine.connect() as connection:
            print("✅ Database Connected Successfully!")
    except Exception as e:
        print("❌ Database Connection Failed:", e)


def disconnect_db():
    engine.dispose()
    print("🔌 Database Disconnected Successfully!")

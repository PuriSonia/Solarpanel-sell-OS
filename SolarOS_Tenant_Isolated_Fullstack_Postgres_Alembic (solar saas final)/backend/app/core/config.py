import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./solaros.db")
    JWT_SECRET = os.getenv("JWT_SECRET", "change_me")

settings = Settings()

import os
from dotenv import load_dotenv


load_dotenv()

class Settings:
    PROJECT_NAME: str = "InheritAI"
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY")
    MODEL_NAME: str = "llama-3.3-70b-versatile"
    DATABASE_PATH: str = "./chroma_db"

settings = Settings()

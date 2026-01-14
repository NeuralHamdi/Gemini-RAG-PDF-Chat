import os
from dotenv import load_dotenv,find_dotenv

# Tes configurations exactes
chemine_env = find_dotenv()
if not chemine_env:
    print("⚠️  ATTENTION : Je ne trouve pas le fichier .env !")
else:
    load_dotenv(chemine_env)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
MODEL_NAME = "gemini-2.5-flash"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHROMA_PATH = "./chroma_db"
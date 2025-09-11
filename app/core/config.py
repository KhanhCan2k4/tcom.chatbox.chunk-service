from dotenv import load_dotenv
import os
import urllib.parse


load_dotenv()

RABBITMQ_URL = os.getenv("RABBITMQ_URL")
QUEUE_NAME = os.getenv("QUEUE_NAME")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_EMBDEDDING_MODEL = os.getenv("GEMINI_EMBDEDDING_MODEL")

# Retrieve environment variables
db_host = os.getenv("DB_HOST", "localhost")
db_port = os.getenv("DB_PORT", "5432")
db_user = os.getenv("DB_USER", "postgres")
db_pass = os.getenv("DB_PASSWORD", "")
db_name = os.getenv("DB_NAME", "mydb")

db_pass_encoded = urllib.parse.quote_plus(db_pass)


DATABASE_URL = f"postgresql://{db_user}:{db_pass_encoded}@{db_host}:{db_port}/{db_name}"

EMBEDDING_FACTORY = os.getenv("EMBEDDING_FACTORY","gemini")

FILE_SECURITY_KEY=os.getenv("FILE_SECURITY_KEY")

BASE_FILE_URL=os.getenv("BASE_FILE_URL")



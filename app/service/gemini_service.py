from google import genai
from app.core.config import GEMINI_API_KEY,GEMINI_EMBDEDDING_MODEL
client = genai.Client(api_key=GEMINI_API_KEY)
def generate_emdeddings(contents):
    result = client.models.embed_content(
        model=GEMINI_EMBDEDDING_MODEL,
        contents=contents)
    return [embedding.values for embedding in result.embeddings]

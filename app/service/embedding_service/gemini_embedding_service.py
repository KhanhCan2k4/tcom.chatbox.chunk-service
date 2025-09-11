from google import genai
from app.core.config import GEMINI_API_KEY,GEMINI_EMBDEDDING_MODEL
from app.service.embedding_service.embedding_service import EmbeddingService

class GeminiEmbeddingService(EmbeddingService):
    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        super().__init__()
    def generate_emdeddings(self,contents):
        result = self.client.models.embed_content(
        model=GEMINI_EMBDEDDING_MODEL,
        contents=contents)
        return [embedding.values for embedding in result.embeddings]

from app.service.embedding_service.embedding_service import EmbeddingService
from app.service.embedding_service.gemini_embedding_service import GeminiEmbeddingService
from app.service.embedding_service.openai_embedding_service import OpenAIEmbeddingService
from app.core import EmbeddingFactoryConstraint
class EmbeddingFactory:
    @staticmethod
    def create(model: EmbeddingFactoryConstraint) -> EmbeddingService:
        if model == EmbeddingFactoryConstraint.GEMINI:
            return GeminiEmbeddingService()
        elif model == EmbeddingFactoryConstraint.OPENAI:
            return OpenAIEmbeddingService()
        else:
           raise ValueError(f"Model '{model}' is not supported.")
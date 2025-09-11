from app.models import DocumentChunksModel
from typing import List, Optional
# from pgvector.sqlalchemy import L2Distance
from typing import List, Optional, Tuple
from app.repository.base_repository import BaseRepository


class DocumentChunksRepository(BaseRepository):
    def __init__(self):
        # self.db: Session = _database.SessionLocal()
        super().__init__()

    def store(self, document_id: str, content: str, embedding: List[float]) -> DocumentChunksModel:
        chunk = DocumentChunksModel(
            document_id=document_id,  # gán document_id
            content=content,
            embedding=embedding
        )
        self.db.add(chunk)
        self.db.commit()
        self.db.refresh(chunk)
        return chunk

    def store_all(self, document_id: str, chunks: List[Tuple[str, List[float]]]) -> List[DocumentChunksModel]:
        """
        chunks: list các tuple (content, embedding)
        """
        objs = [
            DocumentChunksModel(
                document_id=document_id,  # gán document_id
                content=c,
                embedding=e
            )
            for c, e in chunks
        ]
        self.db.add_all(objs)
        self.db.commit()
        for obj in objs:
            self.db.refresh(obj)
        return objs

    # def find_by_id(self, chunk_id) -> Optional[DocumentChunks]:
    #     return self.db.query(DocumentChunks).filter(DocumentChunks.id == chunk_id).first()

    # def find_all(self, limit: int = 100) -> List[DocumentChunks]:
    #     return self.db.query(DocumentChunks).limit(limit).all()

    # def delete(self, chunk_id) -> bool:
        chunk = self.find_by_id(chunk_id)
        if not chunk:
            return False
        self.db.delete(chunk)
        self.db.commit()
        return True

    # def search_by_embedding(self, embedding: List[float], limit: int = 5) -> List[DocumentChunks]:
    #     return (
    #         self.db.query(DocumentChunks)
    #         .order_by(DocumentChunks.embedding.l2_distance(embedding))  # hoặc .cosine_distance
    #         .limit(limit)
    #         .all()
    #     )

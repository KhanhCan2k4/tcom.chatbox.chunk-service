from app.repository import DocumentChunksRepository
from typing import List, Tuple
from app.models import DocumentChunksModel
class DocumentChunksService:
    def __init__(self):
        self.document_chunks_repository = DocumentChunksRepository()

    def store_all_chunks(self,document_id,chunks: List[Tuple[str, List[float]]]) -> List[DocumentChunksModel]:
        """
        Lưu nhiều document chunks cùng lúc.
        :param chunks: List các tuple (content, embedding)
        :return: List DocumentChunks đã được lưu trong DB
        """
        return self.document_chunks_repository.store_all(document_id=document_id,chunks=chunks)
from app.models import DocumentModel
from app.repository.base_repository import BaseRepository


class DocumentRepository(BaseRepository):
    def __init__(self):
        # self.db = _database.SessionLocal()
        super().__init__()

    def find_one(self, document_id: str):
        return self.db.query(DocumentModel).filter(DocumentModel.id == document_id).first()

    def update_status(self, document_id: str, status: int):
        doc = self.find_one(document_id)
        if doc:
            doc.status = status
            self.db.commit()
            self.db.refresh(doc)
        return doc
    
    def update_progress(self, document_id: str, progress: int):
        doc = self.find_one(document_id)
        if doc:
            doc.progress = progress
            self.db.commit()
            self.db.refresh(doc)
        return doc

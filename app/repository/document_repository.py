import app.core.database as _database
from app.models import Document


class DocumentRepository:
    def __init__(self):
        self.db = _database.SessionLocal()

    def find_one(self, document_id: str):
        return self.db.query(Document).filter(Document.id == document_id).first()

    # def find_all(self, skip: int = 0, limit: int = 100):
    #     return self.db.query(Document).offset(skip).limit(limit).all()

    # def create(self, document: Document):
    #     self.db.add(document)
    #     self.db.commit()
    #     self.db.refresh(document)
    #     return document

    # def delete(self, document_id: int):
    #     doc = self.find_one(document_id)
    #     if doc:
    #         self.db.delete(doc)
    #         self.db.commit()
    #     return doc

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

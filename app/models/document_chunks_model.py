import datetime as _dt
import sqlalchemy as _sql
import sqlalchemy.orm as _orm
import app.core.database as _database
from sqlalchemy.dialects.postgresql import UUID
from pgvector.sqlalchemy import Vector 
from app.models import BaseModel

class DocumentChunksModel(_database.Base,BaseModel):
    __tablename__ = "document_chunks"
    content = _sql.Column(_sql.String, nullable=False)
    embedding =  _sql.Column(Vector(3072))
    document_id = _sql.Column(UUID(as_uuid=True), _sql.ForeignKey("documents.id"), nullable=False)
    document = _orm.relationship("DocumentModel", back_populates="chunks")

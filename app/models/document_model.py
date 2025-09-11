
import datetime as _dt
import sqlalchemy as _sql
import sqlalchemy.orm as _orm
import app.core.database as _database
from app.models import BaseModel

class DocumentModel(_database.Base,BaseModel):
    __tablename__ = "documents"
    title = _sql.Column(_sql.String, nullable=False)
    description = _sql.Column(_sql.String, nullable=True)
    file_path = _sql.Column(_sql.String, nullable=False)
    status = _sql.Column(_sql.Integer, default=1)
    progress = _sql.Column(_sql.Integer, default=0) 
    size = _sql.Column(_sql.Integer, default=0) 
    chunks = _orm.relationship("DocumentChunksModel", back_populates="document", cascade="all, delete-orphan")

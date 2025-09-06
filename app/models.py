import datetime as _dt
import sqlalchemy as _sql
import sqlalchemy.orm as _orm
from app.core.database import Base , engine
import app.core.database as _database
import uuid
from sqlalchemy.dialects.postgresql import UUID
from pgvector.sqlalchemy import Vector 


# Base.metadata.create_all(engine)

# models
class Document(_database.Base):
    __tablename__ = "documents"

    id = _sql.Column(
        UUID(as_uuid=True), 
        primary_key=True,
        default=uuid.uuid4,
        index=True
    )
    title = _sql.Column(_sql.String, nullable=False)
    description = _sql.Column(_sql.String, nullable=True)
    file_path = _sql.Column(_sql.String, nullable=False)
    status = _sql.Column(_sql.Integer, default=1)  # giả sử 1 = ACTIVED
    progress = _sql.Column(_sql.Integer, default=0) 
    # date_created = _sql.Column(_sql.DateTime, default=_dt.datetime.utcnow)
    chunks = _orm.relationship("DocumentChunks", back_populates="document", cascade="all, delete-orphan")

class DocumentChunks(_database.Base):
    __tablename__ = "document_chunks"
    id = _sql.Column(
        _sql.Integer,
        # UUID(as_uuid=True), 
        primary_key=True,
        # default=uuid.uuid4,
        index=True
    )
    content = _sql.Column(_sql.String, nullable=False)
    embedding =  _sql.Column(Vector(3072))
    document_id = _sql.Column(UUID(as_uuid=True), _sql.ForeignKey("documents.id"), nullable=False)
    document = _orm.relationship("Document", back_populates="chunks")


if engine is not None:
    try:
        Base.metadata.create_all(engine)
        print("Tables created successfully")
    except Exception as e:
        print(f"Failed to create tables")
else:
    print("Skipping table creation, engine not available")
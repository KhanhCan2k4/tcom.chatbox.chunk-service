from pydantic import BaseModel
from typing import Optional

class PayloadDocumentChunksCreatedSchema(BaseModel):
    document_id: str
    file_path:str

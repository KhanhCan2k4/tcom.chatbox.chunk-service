from app.service import (ChunkService,DoclingService)

docling_service = DoclingService()
chunk_service = ChunkService()
source = "https://pdfobject.com/pdf/sample.pdf"
texts = docling_service.convert_document_to_texts(source=source)
chunks = chunk_service.split_text_to_chunks(text=texts)
print(chunks)
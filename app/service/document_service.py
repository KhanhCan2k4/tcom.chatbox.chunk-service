from app.repository import DocumentRepository
class DocumentService:
    def __init__(self):
        self.document_repository = DocumentRepository()
    
    def update_status_document(self,document_id,status):
        # find document
        document_found = self.document_repository.find_one(document_id=document_id)


        if not document_found:
            return None
        updated_doc = self.document_repository.update_status(document_id, status)
    
        return updated_doc

    def update_progress_document(self,document_id,progress):
        document_found = self.document_repository.find_one(document_id=document_id)


        if not document_found:
            return None
        updated_doc = self.document_repository.update_progress(document_id=document_id,progress=progress)
    
        return updated_doc
    
    
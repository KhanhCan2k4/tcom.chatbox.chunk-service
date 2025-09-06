from docling.document_converter import DocumentConverter
import logging

# logging.basicConfig(level=logging.DEBUG)
# log = logging.getLogger(__name__)

class DoclingService:
    def __init__(self):
        self.converter = DocumentConverter()
    def convert_document_to_texts(self,source:str):
        doc = self.converter.convert(source).document
        return doc.export_to_markdown()
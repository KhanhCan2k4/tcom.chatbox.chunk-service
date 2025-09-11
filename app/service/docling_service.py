from docling.document_converter import DocumentConverter
import logging

# # logging.basicConfig(level=logging.DEBUG)
# # log = logging.getLogger(__name__)

# class DoclingService:
#     def __init__(self):
#         self.converter = DocumentConverter()
#     def convert_document_to_texts(self,source:str):
#         doc = self.converter.convert(source).document
#         return doc.export_to_markdown()

from typing import Any
from docling_core.transforms.serializer.base import BaseDocSerializer, SerializationResult
from docling_core.transforms.serializer.common import create_ser_result
from docling_core.transforms.serializer.markdown import MarkdownDocSerializer, MarkdownTextSerializer
from docling_core.types.doc.document import DoclingDocument, SectionHeaderItem, TitleItem, TextItem
import requests
import os
from tempfile import NamedTemporaryFile
from app.core.config import FILE_SECURITY_KEY
from app.core.constraint import HeadersConstraint


# Serializer custom để loại bỏ ký hiệu '#' khi xuất heading/title
class CustomTextSerializer(MarkdownTextSerializer):
    def serialize(
        self,
        *,
        item: TextItem,
        doc_serializer: BaseDocSerializer,
        doc: DoclingDocument,
        **kwargs: Any,
    ) -> SerializationResult:
        text_parts: list[str] = []

        if isinstance(item, (TitleItem, SectionHeaderItem)):
            text_parts.append(item.text)  # chỉ lấy text, bỏ dấu #
        else:
            parent_res = super().serialize(
                item=item,
                doc_serializer=doc_serializer,
                doc=doc,
                **kwargs,
            )
            text_parts.append(parent_res.text)

        text_res = "\n\n".join(text_parts)
        return create_ser_result(text=text_res, span_source=item)

class DoclingService:
    def __init__(self):
        self.converter = DocumentConverter()

    def convert_document_to_texts(self, source: str) -> str:
        doc = self.converter.convert(source).document
        ser = MarkdownDocSerializer(
            doc=doc,
            text_serializer=CustomTextSerializer()
        )
        ser_out = ser.serialize()
        return ser_out.text
    
    def convert_document_to_texts_v2(self,url:str)->str:
        temp_file_path = None
        try:
            response = requests.get(url,
            headers={HeadersConstraint.FILE_SECURITY_KEY: FILE_SECURITY_KEY},
            stream=True)
            response.raise_for_status()
            _, ext = os.path.splitext(url)
            with NamedTemporaryFile(delete=False, suffix=ext) as tmp:
                for chunk in response.iter_content(chunk_size=8192):
                    tmp.write(chunk)
                temp_file_path = tmp.name
            print(temp_file_path)
            doc = self.converter.convert(temp_file_path).document
            ser = MarkdownDocSerializer(
            doc=doc,
            text_serializer=CustomTextSerializer()
            )
            ser_out = ser.serialize()
            return ser_out.text
        finally:
            if temp_file_path and os.path.exists(temp_file_path):
                 os.remove(temp_file_path)


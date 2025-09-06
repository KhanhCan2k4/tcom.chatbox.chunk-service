import json
import pika
from app.core.config import RABBITMQ_URL, QUEUE_NAME
from app.service import (
    DoclingService,
    generate_emdeddings,
    ChunkService,
    DocumentService,
    DocumentChunksService
)
from app.core import DocumentStatus
from app.schemas import PayloadDocumentChunksCreatedSchema


class RabbitConsumer:
    def __init__(self):
        self.connection = pika.BlockingConnection(pika.URLParameters(RABBITMQ_URL))
        self.channel = self.connection.channel()
        self.channel.queue_declare(queue=QUEUE_NAME, durable=False)

        # Services
        self.document_service = DocumentService()
        self.docling_service = DoclingService()
        self.chunk_service = ChunkService()
        self.document_chunks_service = DocumentChunksService()

    def on_request(self, ch, method, props, body):
        try:
            data = json.loads(body.decode("utf-8"))
            doc = PayloadDocumentChunksCreatedSchema(**data.get("data"))

            # Update document status/progress
            self.document_service.update_progress_document(document_id=doc.document_id, progress=0)
            self.document_service.update_status_document(document_id=doc.document_id, status=DocumentStatus.PROCESSING.value)

            texts = self.docling_service.convert_document_to_texts(source=doc.file_path)
            self.document_service.update_progress_document(document_id=doc.document_id, progress=50)

            text_chunks = self.chunk_service.split_text_to_chunks(texts)
            self.document_service.update_progress_document(document_id=doc.document_id, progress=55)

            embeddings = generate_emdeddings(text_chunks)
            self.document_service.update_progress_document(document_id=doc.document_id, progress=85)

            chunks = list(zip(text_chunks, embeddings))
            self.document_chunks_service.store_all_chunks(document_id=doc.document_id, chunks=chunks)
            self.document_service.update_progress_document(document_id=doc.document_id, progress=95)

            self.document_service.update_status_document(document_id=doc.document_id, status=DocumentStatus.SUCCESS.value)
            self.document_service.update_progress_document(document_id=doc.document_id, progress=100)

            ch.basic_ack(delivery_tag=method.delivery_tag)
        except Exception as e:
            print("Error processing message:", e)

    def start_consuming(self):
        self.channel.basic_consume(queue=QUEUE_NAME, on_message_callback=self.on_request)
        print(" [x] Awaiting requests")
        self.channel.start_consuming()

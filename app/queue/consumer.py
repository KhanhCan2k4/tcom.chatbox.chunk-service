import json
import pika
from app.core.config import RABBITMQ_URL, QUEUE_NAME,EMBEDDING_FACTORY,BASE_FILE_URL
from app.service import (
    DoclingService,
    ChunkService,
    DocumentService,
    DocumentChunksService,
)
from app.service.embedding_service.embedding_fatory import EmbeddingFactory
from app.core import DocumentStatus
from app.schemas import PayloadDocumentChunksCreatedSchema


class RabbitConsumer:
    def __init__(self):
        self.PIPELINE_WEIGHTS = {
        "init": 5,
        "converting": 50,
        "chunking": 5,
        "embedding": 30,
        "storing": 5,
        "done": 5,
        }
        # self.connection = pika.BlockingConnection(pika.URLParameters(RABBITMQ_URL))
        params = pika.ConnectionParameters(heartbeat=600,
                                       blocked_connection_timeout=300)
        self.connection = pika.BlockingConnection(params)
        self.channel = self.connection.channel()
        self.channel.queue_declare(queue=QUEUE_NAME, durable=False)

        # Services
        self.document_service = DocumentService()
        self.docling_service = DoclingService()
        self.chunk_service = ChunkService()
        self.document_chunks_service = DocumentChunksService()
        self._progress_map = {}
        total = 0
        for step, weight in self.PIPELINE_WEIGHTS.items():
            total += weight
            self._progress_map[step] = total

        if total != 100:
            raise ValueError("PIPELINE_WEIGHTS must sum to 100")

    def _progress(self, step: str) -> int:
        return self._progress_map.get(step, 0)

    def on_request(self, ch, method, props, body):
        try:
            data = json.loads(body.decode("utf-8"))
            doc = PayloadDocumentChunksCreatedSchema(**data.get("data"))

            # Init
            self.document_service.update_progress_document(doc.document_id, self._progress("init"))
            self.document_service.update_status_document(doc.document_id, DocumentStatus.PROCESSING.value)

            # Convert PDF → text
            # texts = self.docling_service.convert_document_to_texts(source=doc.file_path)
            url = BASE_FILE_URL + "/" + doc.file_path
            texts = self.docling_service.convert_document_to_texts_v2(url=url)
            self.document_service.update_progress_document(doc.document_id, self._progress("converting"))

            # Chunking
            text_chunks = self.chunk_service.split_text_to_chunks(texts)
            self.document_service.update_progress_document(doc.document_id, self._progress("chunking"))

            # Embedding
            embedding_service = EmbeddingFactory.create(model=EMBEDDING_FACTORY)
            embeddings = embedding_service.generate_emdeddings(text_chunks)
            self.document_service.update_progress_document(doc.document_id, self._progress("embedding"))

            # Store chunks
            chunks = list(zip(text_chunks, embeddings))
            self.document_chunks_service.store_all_chunks(doc.document_id, chunks)
            self.document_service.update_progress_document(doc.document_id, self._progress("storing"))

            # Done
            self.document_service.update_status_document(doc.document_id, DocumentStatus.DONE.value)
            self.document_service.update_progress_document(doc.document_id, self._progress("done"))

            ch.basic_ack(delivery_tag=method.delivery_tag)
        except Exception as e:
            print("Error processing message:", e)
            
            headers = props.headers or {}
            retry_count = headers.get("x-retry", 0)

            if retry_count < 3:
                ch.basic_publish(
                exchange=method.exchange,
                routing_key=method.routing_key,
                body=body,
                properties=pika.BasicProperties(headers={"x-retry": retry_count + 1})
                )
                ch.basic_ack(delivery_tag=method.delivery_tag)
            else:
                ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)

    def start_consuming(self):
        self.channel.basic_consume(queue=QUEUE_NAME, on_message_callback=self.on_request)
        print(" [x] Awaiting requests")
        self.channel.start_consuming()

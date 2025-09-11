from app.queue.consumer import RabbitConsumer

if __name__ == "__main__":
    consumer = RabbitConsumer()
    consumer.start_consuming()
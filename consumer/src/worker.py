import pika
import json
import os
from services.activity_processor import process_activity

RABBITMQ_URL = os.getenv(
    "RABBITMQ_URL",
    "amqp://guest:guest@localhost:5672"
)

params = pika.URLParameters(RABBITMQ_URL)

connection = pika.BlockingConnection(params)

channel = connection.channel()

queue_name = "user_activities"

channel.queue_declare(queue=queue_name, durable=True)


def callback(ch, method, properties, body):

    try:
        activity = json.loads(body)

        process_activity(activity)

        ch.basic_ack(delivery_tag=method.delivery_tag)

    except Exception as e:

        print("Processing failed:", e)

        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)


channel.basic_consume(
    queue=queue_name,
    on_message_callback=callback
)

print("Waiting for messages...")

if __name__ == "__main__":
    print("Waiting for messages...")
    channel.start_consuming()
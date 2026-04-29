import pika
import json

def enviar_evento(data):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters('localhost')
    )
    channel = connection.channel()

    channel.queue_declare(queue='citas')

    channel.basic_publish(
        exchange='',
        routing_key='citas',
        body=json.dumps(data)
    )

    connection.close()
import pika
import json

def callback(ch, method, properties, body):
    data = json.loads(body)

    print(f"Evento recibido: {data}")
    print("Notificación enviada")
    print("Log registrado\n")

def consumir():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters('localhost')
    )
    channel = connection.channel()

    channel.queue_declare(queue='citas')

    channel.basic_consume(
        queue='citas',
        on_message_callback=callback,
        auto_ack=True
    )

    print("Worker escuchando eventos...")
    channel.start_consuming()

if __name__ == "__main__":
    consumir()
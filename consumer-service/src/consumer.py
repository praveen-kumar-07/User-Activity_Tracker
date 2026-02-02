import os, json, time, pika, mysql.connector

print("🚀 Consumer process started", flush=True)

RABBIT_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
QUEUE_NAME = "user_activity_events"

DB_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "mysql"),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD", "root_password"),
    "database": os.getenv("MYSQL_DB", "user_activity_db")
}

def save_to_db(event):
    conn = mysql.connector.connect(**DB_CONFIG)
    cur = conn.cursor()

    timestamp = event["timestamp"].replace("Z", "").replace("T", " ")

    cur.execute(
        """
        INSERT INTO user_activities (user_id, event_type, timestamp, metadata)
        VALUES (%s, %s, %s, %s)
        """,
        (
            event["user_id"],
            event["event_type"],
            timestamp,
            json.dumps(event["metadata"])
        )
    )

    conn.commit()
    cur.close()
    conn.close()

def callback(ch, method, properties, body):
    print("📩 Message received", flush=True)
    try:
        event = json.loads(body)
        print("✅ Parsed:", event, flush=True)

        save_to_db(event)
        print("💾 Saved to DB", flush=True)

        ch.basic_ack(delivery_tag=method.delivery_tag)
    except Exception as e:
        print("❌ Error:", e, flush=True)
        ch.basic_ack(delivery_tag=method.delivery_tag)

def start():
    print("⏳ Waiting for RabbitMQ...", flush=True)

    while True:
        try:
            credentials = pika.PlainCredentials("guest", "guest")

            connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host=RABBIT_HOST,
                    port=5672,
                    credentials=credentials,
                    heartbeat=600,
                    blocked_connection_timeout=300
                )
            )

            channel = connection.channel()
            channel.queue_declare(queue=QUEUE_NAME, durable=True)

            print("🎧 Connected to RabbitMQ. Waiting for messages...", flush=True)

            channel.basic_consume(
                queue=QUEUE_NAME,
                on_message_callback=callback
            )

            channel.start_consuming()

        except Exception as e:
            print("🔁 Retry error:", repr(e), flush=True)
            time.sleep(10)


start()

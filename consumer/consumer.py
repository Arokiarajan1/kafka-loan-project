import os
from dotenv import load_dotenv
from confluent_kafka import Consumer
import psycopg
import json

load_dotenv()

# Kafka
consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "loan-db-consumer",
    "auto.offset.reset": "earliest"
})

TOPIC = "loan-applications"

# PostgreSQL
connection = psycopg.connect(
    host="localhost",
    port=5433,
    dbname="postgres",
    user="postgres",
    password=os.getenv("POSTGRES_PASSWORD")
)

cursor = connection.cursor()

consumer.subscribe([TOPIC])

print("Consumer started...")
print("Connected to Kafka and PostgreSQL")

try:
    while True:
        message = consumer.poll(1.0)

        if message is None:
            continue

        if message.error():
            print("Kafka error:", message.error())
            continue

        try:
            # Read Kafka message
            loan = json.loads(
                message.value().decode("utf-8")
            )

            # Insert into PostgreSQL
            cursor.execute(
                """
                INSERT INTO loan_applications
                (loan_id, customer_name, loan_amount, loan_type, status)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (loan_id) DO NOTHING
                """,
                (
                    loan["loan_id"],
                    loan["customer_name"],
                    loan["loan_amount"],
                    loan["loan_type"],
                    loan["status"]
                )
            )

            connection.commit()

            print(f"Saved Loan ID {loan['loan_id']} to PostgreSQL")

        except json.JSONDecodeError:
            print("Invalid message - skipped")

except KeyboardInterrupt:
    print("Consumer stopped")

finally:
    cursor.close()
    connection.close()
    consumer.close()
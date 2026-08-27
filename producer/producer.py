from confluent_kafka import Producer
import json

# Connect to Kafka
producer = Producer({
    "bootstrap.servers": "localhost:9092"
})

# Kafka topic
TOPIC = "loan-applications"

# 5 loan application messages
loans = [
    {
        "loan_id": 1001,
        "customer_name": "Rajan",
        "loan_amount": 500000,
        "loan_type": "Home Loan",
        "status": "SUBMITTED"
    },
    {
        "loan_id": 1002,
        "customer_name": "Arun",
        "loan_amount": 750000,
        "loan_type": "Home Loan",
        "status": "APPROVED"
    },
    {
        "loan_id": 1003,
        "customer_name": "Priya",
        "loan_amount": 300000,
        "loan_type": "Personal Loan",
        "status": "SUBMITTED"
    },
    {
        "loan_id": 1004,
        "customer_name": "Kumar",
        "loan_amount": 1000000,
        "loan_type": "Home Loan",
        "status": "UNDER_REVIEW"
    },
    {
        "loan_id": 1005,
        "customer_name": "Divya",
        "loan_amount": 450000,
        "loan_type": "Car Loan",
        "status": "APPROVED"
    }
]

# Send all 5 messages
for loan in loans:
    message = json.dumps(loan)

    producer.produce(
        TOPIC,
        value=message
    )

    print(f"Sent: {loan}")

# Make sure all messages are delivered
producer.flush()

print("\nAll 5 messages sent successfully!")
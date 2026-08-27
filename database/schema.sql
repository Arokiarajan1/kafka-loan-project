CREATE TABLE IF NOT EXISTS loan_applications (
    loan_id INTEGER PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    loan_amount NUMERIC(12, 2) NOT NULL,
    loan_type VARCHAR(50) NOT NULL,
    status VARCHAR(30) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
# config/db_config.example.py
# Copy this file to db_config.py and fill in your credentials

DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'sales_db',
    'user': 'postgres',
    'password': 'your_password_here'  # Replace with actual password
}

DATABASE_URL = f"postgresql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
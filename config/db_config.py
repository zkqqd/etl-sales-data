DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'sales_db',
    'user': 'postgres',          
    'password': '11122006'  
}

# Connection string cho SQLAlchemy
DATABASE_URL = f"postgresql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
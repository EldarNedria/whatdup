from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import config

# 1. Retrieve the database URL(.db file) from our config file loader, imported right above 'from app.config import config'
DATABASE_URL = config['database']['path']

# 2. Create Database Engine
# (Note: connect_args={"check_same_thread": False} is required only for SQLite so multiple requests can talk to it safely)
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3. Create a Session Local factory
# (This is a factory that will generate database sessions for us later (SQLAlchemy))
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Create the Base class
# (All our future models will inherit from this class to map to SQLite tables)
Base = declarative_base()
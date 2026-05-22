from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    # This tells SQLAlchemy to name the table "users" in SQLite
    __tablename__ = "users"

    # Columns
    id = Column(Integer, primary_key=True, index=True)
    phone = Column(String, unique=True, index=True) # Each user needs a unique phone number
    username = Column(String) # Display name
    created_at = Column(DateTime(timezone=True), server_default=func.now()) # Automatically set current time

class Message(Base):
    # Table named "messages" in db
    __tablename__ = "messages"

    # Columns
    id = Column(Integer, primary_key=True, index=True) # id of message
    sender_id = Column(Integer, ForeignKey("users.id")) # id of sender, thru 'ForeignKey'
    receiver_id = Column(Integer, ForeignKey("users.id")) # id of receiver
    content = Column(String) # Content of message, text
    timestamp = Column(DateTime(timezone=True), server_default=func.now()) # Timestamp saved in UTC on/from server and then converted in localtime thru users browser Javascript
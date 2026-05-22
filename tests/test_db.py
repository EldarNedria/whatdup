from app.database import Base, engine, SessionLocal
from app.models import User, Message

# 1. Tell SQLAchemy to inspect our models and create their tables in SQLite
print("Creating tables...")
Base.metadata.create_all(bind=engine)
print("Tables created successfully!")

# 2. Open a database session (open the water tap)
db = SessionLocal()

try:
    # 3. Create a test user object
    print("Inserting test user...")
    # Instatiate the object (Only exists in Python's memory)
    test_user = User(phone="+1234567890", username="Sara")


    # 4. Add user to our session and save (commit) it to SQLite
    # tell the session to track it (Pending state)
    db.add(test_user)
    # save permanently (Committed)
    db.commit()
    print(f"User {test_user.username} saved with ID: {test_user.id}")

    # 5. Query the user back from the database to prove it worked
    print("Querying user...")
    retrieved_user = db.query(User).filter(User.phone == "+1234567890").first()
    print(f"Found user in DB: {retrieved_user.username} (Created at: {retrieved_user.created_at})")

finally:
    # 6. Close session (close the water tap)
    db.close()
    print("Database session closed")
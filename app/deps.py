from app.database import SessionLocal


def get_db():
    """To get a database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

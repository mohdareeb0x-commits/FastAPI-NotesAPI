import uvicorn
# from app.database import engine, Base
# from app import models


if __name__ == "__main__":
    # Base.metadata.create_all(bind=engine)
    uvicorn.run("app.app:app", host="0.0.0.0", port=8000, reload=True)
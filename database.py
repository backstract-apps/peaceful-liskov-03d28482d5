

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-3804e9d3c4ff4fc09e027e88aa2c312f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzA3MjExNDMsInAiOnsicm9hIjp7Im5zIjpbIjBmOTQwZDU0LWM5MzgtNGY1Zi05MmE1LTc3ZDE0YjBlM2RmYSJdfSwicnciOnsibnMiOlsiMGY5NDBkNTQtYzkzOC00ZjVmLTkyYTUtNzdkMTRiMGUzZGZhIl19fSwicmlkIjoiYzFkZmRlNDctYmU5MC00MmQ1LTg2Y2YtMTE4MzkyNmE5YjE0In0.Zfik42eEkfvuBlMzOyKOHKtUNR4rcCHpaIR5l7Evlg5mOJKE3RwQMGALkwZmQcUTW5XQsNMUg9fsJ-1xeDkKDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


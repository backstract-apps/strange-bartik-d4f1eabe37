

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-97a59f6cf6984f439fdcfa9338b1f1ef-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzg2Njc3NTYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUyMGRjLTBmMDEtN2VjYS05YTMzLWYxNDM2YmU4MDVhMSJdfSwicnciOnsibnMiOlsiMDE5ZTIwZGMtMGYwMS03ZWNhLTlhMzMtZjE0MzZiZTgwNWExIl19fSwicmlkIjoiMjg1NzcwNGMtMDdiOS00ODQxLTlkZTYtZjVlZmQ1NWQzZmVmIn0.0siU0PMPCVHvzxMaKvUZWre-BIpFA5UirwNByN-GYr_KQNQtpUEXuYHD9NkpRgm0SZavAjCzERc91iSubD-kCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


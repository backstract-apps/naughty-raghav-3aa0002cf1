

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-4d8505c9bcd84d58a209fc7ca571f37b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2Mzk4MTEsInAiOnsicm9hIjp7Im5zIjpbIjMwOWFlOTBhLTFmYTctNDhkNy05ZWU0LTJkMzkyZGExYWM3NiJdfSwicnciOnsibnMiOlsiMzA5YWU5MGEtMWZhNy00OGQ3LTllZTQtMmQzOTJkYTFhYzc2Il19fSwicmlkIjoiMzc0OGZmMjktZGE5Ni00NzEzLThmYWEtOGUxYTdiMzMyMjA2In0.zV_4tR_8qd6tCStufTMWnUZWS8jDkq-VDGyruDMOsApMU8vjm2jiMX5GZ04lR_b4Uot7vewLIhXBDJenXIUPCQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


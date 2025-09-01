from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://bot:bot@db:5432/bot")
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

user_phone = "5511976860267"

with SessionLocal() as session:
    session.execute(
        text("DELETE FROM user_memory WHERE user_phone = :p"),
        {"p": user_phone}
    )
    session.commit()
    print(f"Memória do usuário {user_phone} deletada com sucesso.")
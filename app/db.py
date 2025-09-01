# db.py
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from .config import DATABASE_URL

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

def init_db():
    with engine.begin() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS user_memory (
            id SERIAL PRIMARY KEY,
            user_phone VARCHAR(32) NOT NULL,
            role VARCHAR(16) NOT NULL,   -- 'user' | 'assistant' | 'system'
            content TEXT NOT NULL,
            ts TIMESTAMP DEFAULT NOW()
        );
        """))
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS conversation_log (
            id SERIAL PRIMARY KEY,
            user_phone VARCHAR(32) NOT NULL,
            question TEXT,
            answer TEXT,
            tool_calls JSONB,
            ts TIMESTAMP DEFAULT NOW()
        );
        """))

# flag de primeira interação do usuário
def is_first_interaction(user_phone:str) -> bool:
    with SessionLocal() as session:
        row = session.execute(
            text("SELECT 1 FROM user_memory WHERE user_phone=:p LIMIT 1"),
            {"p": user_phone}
        ).first()
        return row is None

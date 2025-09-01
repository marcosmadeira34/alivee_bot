# memory.py
from typing import List, Dict
from sqlalchemy import text
from .db import SessionLocal

MAX_MESSAGES = 14  # janela deslizante por usuário

def append_message(user_phone: str, role: str, content: str):
    with SessionLocal() as s:
        s.execute(
            text("INSERT INTO user_memory (user_phone, role, content) VALUES (:p,:r,:c)"),
            {"p": user_phone, "r": role, "c": content}
        )
        s.commit()

def get_recent_history(user_phone: str) -> List[Dict[str, str]]:
    with SessionLocal() as s:
        rows = s.execute(
            text("""
                SELECT role, content FROM user_memory
                 WHERE user_phone=:p
                 ORDER BY ts DESC
                 LIMIT :lim
            """), {"p": user_phone, "lim": MAX_MESSAGES}
        ).all()
    # retorna na ordem cronológica (antigo → novo)
    history = [{"role": r[0], "content": r[1]} for r in reversed(rows)]
    return history

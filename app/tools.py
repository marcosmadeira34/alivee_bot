# tools.py
import os, requests
from typing import Optional
from langchain_core.tools import tool
from .config import ALIVEE_API_URL, ALIVEE_API_TOKEN

HEADERS = {"Authorization": f"Bearer {ALIVEE_API_TOKEN}", "Content-Type": "application/json"}

@tool
def criar_ticket(resumo: str, severidade: str, usuario_whats: str) -> str:
    """Cria um ticket de suporte no Alivee. Severidade: baixa|media|alta|critica."""
    try:
        payload = {"summary": resumo, "severity": severidade, "origin": "whatsapp", "user_phone": usuario_whats}
        r = requests.post(f"{ALIVEE_API_URL}/tickets/", json=payload, headers=HEADERS, timeout=15)
        r.raise_for_status()
        data = r.json()
        return f"Ticket criado com ID {data.get('id')}."
    except Exception as e:
        return f"Falha ao criar ticket: {e}"

@tool
def status_ticket(ticket_id: str) -> str:
    """Consulta o status de um ticket pelo ID."""
    try:
        r = requests.get(f"{ALIVEE_API_URL}/tickets/{ticket_id}/", headers=HEADERS, timeout=15)
        r.raise_for_status()
        data = r.json()
        return f"Status do ticket {ticket_id}: {data.get('status')}."
    except Exception as e:
        return f"Falha ao consultar ticket: {e}"

@tool
def uso_conta(cpf_ou_id: str) -> str:
    """Retorna informações resumidas de uso/limites/consumo de features do Alivee para um usuário/conta."""
    try:
        r = requests.get(f"{ALIVEE_API_URL}/accounts/{cpf_ou_id}/usage/", headers=HEADERS, timeout=15)
        r.raise_for_status()
        data = r.json()
        return f"Uso atual: {data}"
    except Exception as e:
        return f"Falha ao consultar uso: {e}"

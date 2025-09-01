# whatsapp.py
import requests
from .config import WHATSAPP_TOKEN, PHONE_NUMBER_ID

def send_message(to_number: str, message: str):
    url = f"https://graph.facebook.com/v20.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": to_number,
        "type": "text",
        "text": {"body": message[:4000]}  # limite de segurança
    }
    r = requests.post(url, headers=headers, json=payload, timeout=15)
    r.raise_for_status()

def send_interactive(to_number: str, interactive_payload: dict):
    try:
        url = f"https://graph.facebook.com/v20.0/{PHONE_NUMBER_ID}/messages"
        headers = {
            "Authorization": f"Bearer {WHATSAPP_TOKEN}",
            "Content-Type": "application/json"
        }
        data = {
            "messaging_product": "whatsapp",
            "to": to_number,
            "type": "interactive",
            "interactive": interactive_payload["interactive"]
        }
        r = requests.post(url, headers=headers, json=data, timeout=15)
        r.raise_for_status()
    except Exception as e:
        print("Erro ao enviar mensagem interativa:", e)
# main.py
from fastapi import FastAPI, Request, Response
from .config import VERIFY_TOKEN
from .db import init_db, is_first_interaction
from .ai import get_ai_response
from .whatsapp import send_message, send_interactive
from .messages import WELCOME_MSG, ONBOARDING_MENU, FALLBACK_MSG, GOODBYE_MSG
from .memory import append_message

app = FastAPI()

@app.on_event("startup")
def _init():
    init_db()

@app.get("/webhook")
def verify_webhook(request: Request):
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")
    if mode == "subscribe" and token == VERIFY_TOKEN:
        return Response(content=challenge, media_type="text/plain")
    return Response(status_code=403)


@app.post("/webhook")
async def receive_message(request: Request):
    
    try:
        if request.headers.get("content-length") == "0":
            return {"status": "empty"}
        
        data = await request.json()
        print("Webhook recebeu:", data)  # <<< Aqui

    except Exception as e:
        print("Erro ao ler JSON:", e)
        return {"status": "invalid_json"}

    try:
        change = data["entry"][0]["changes"][0]["value"]
        if "messages" not in change:
            return {"status": "ignored"}
        message = change["messages"][0]
        print("Mensagem extraída:", message)  # <<< Aqui
        if message.get("type") != "text":
            return {"status": "ignored"}
        from_number = message["from"]
        text = message["text"]["body"]

        # 🔹 Se for a primeira vez → mensagem de boas-vindas
        if is_first_interaction(from_number):
            send_message(from_number, WELCOME_MSG)
            send_interactive(from_number, ONBOARDING_MENU)  # manda o menu com botões
            append_message(from_number, "assistant", WELCOME_MSG)
            return {"status": "welcome"}

        # 🔹 Fluxo normal
        reply = get_ai_response(from_number, text)
        send_message(from_number, reply)

    except Exception as e:
        print("Erro webhook:", e)
    return {"status": "ok"}

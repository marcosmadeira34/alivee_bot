# messages.py

# 🎉 Mensagem de boas-vindas (primeiro contato)
WELCOME_MSG = """🚀 Olá! Eu sou o assistente oficial da *Alivee*.
Nós ajudamos escritórios de contabilidade a automatizar processos bancários e ganhar tempo no fechamento mensal.

👉 Quer que eu te mostre em 1 minuto como o Alivee funciona?
"""

# 📌 Menu inicial com botões interativos (Quick Replies)
ONBOARDING_MENU = {
  "messaging_product": "whatsapp",
  "to": "5511999999999",
  "type": "interactive",
  "interactive": {
    "type": "button",
    "body": {
      "text": "Escolha uma opção para continuar 👇"
    },
    "action": {
      "buttons": [
        {"type": "reply", "reply": {"id": "conhecer_alivee", "title": "Quero conhecer 🚀"}},
        {"type": "reply", "reply": {"id": "precos", "title": "Preços 💲"}},
        {"type": "reply", "reply": {"id": "suporte", "title": "Suporte ⚙️"}}
      ]
    }
  }
}


# ℹ️ Resposta padrão quando não entende
FALLBACK_MSG = """🤔 Não entendi muito bem...  
Quer que eu abra um ticket de suporte para você?"""

# 🙏 Mensagem de despedida (opcional)
GOODBYE_MSG = """Obrigado por falar com a *Alivee*!  
Qualquer dúvida é só mandar mensagem por aqui. 🚀"""

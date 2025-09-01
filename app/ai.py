# ai.py
import os
from typing import List, Dict, Any
from langchain_xai import ChatXAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import FastEmbedEmbeddings
from langchain.schema import HumanMessage, AIMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import ToolMessage
from langchain.tools.render import format_tool_to_openai_function
from .config import XAI_API_KEY, MODEL_NAME, CHROMA_DIR
from .memory import get_recent_history, append_message
from .tools import criar_ticket, status_ticket, uso_conta
from .messages import WELCOME_MSG

# retriever
_vectordb = Chroma(collection_name="alivee_kb",
                   embedding_function=FastEmbedEmbeddings(),
                   persist_directory=CHROMA_DIR)
_retriever = _vectordb.as_retriever(search_kwargs={"k": 4})

SYSTEM = """Você é o assistente oficial do Alivee no WhatsApp.
- Seja conciso, direto e útil.
- Se não tiver certeza, diga que não tem certeza e proponha criar um ticket.
- Use as ferramentas quando o usuário solicitar ações (abrir ticket, ver status, consultar uso).
- Cite, quando útil, a fonte do conhecimento (ex.: 'base Alivee')."""

def _history_to_messages(hist: List[Dict[str, str]]) -> List[Any]:
    msgs = []
    for h in hist:
        if h["role"] == "user":
            msgs.append(HumanMessage(content=h["content"]))
        elif h["role"] == "assistant":
            msgs.append(AIMessage(content=h["content"]))
        else:
            msgs.append(SystemMessage(content=h["content"]))
    return msgs

# LLM xAI Grok
_llm = ChatXAI(api_key=XAI_API_KEY, model=MODEL_NAME, temperature=0.2)

# ferramentas disponíveis
TOOLS = [criar_ticket, status_ticket, uso_conta]
_llm_with_tools = _llm.bind_tools(TOOLS)

def get_ai_response(user_phone: str, user_text: str) -> str:
    # 1) Memória do usuário
    hist = get_recent_history(user_phone)
    if not hist:
        answer = WELCOME_MSG
        append_message(user_phone, "assistant", answer)
        return answer
    msgs = [SystemMessage(content=SYSTEM)]
    msgs += _history_to_messages(hist)

    # 2) Contexto RAG
    docs = _retriever.get_relevant_documents(user_text)

    context = "\n\n".join([d.page_content[:1200] for d in docs])
    if len(context) > 2000:
        context = context[:2000] + "...[resumindo]"

    # 3) Mensagem do usuário “enriquecida”
    user_msg = f"Pergunta do usuário:\n{user_text}\n\nContexto (base Alivee):\n{context}\n"
    msgs.append(HumanMessage(content=user_msg))

    # 4) Invocar LLM com suporte a ferramentas (function calling)
    result = _llm_with_tools.invoke(msgs)

    # Se houver tool_calls, executar e devolver loop uma vez
    tool_results_msgs = []
    tool_calls = getattr(result, "tool_calls", None) or result.additional_kwargs.get("tool_calls")
    if tool_calls:
        for call in result.tool_calls:
            name = call["name"]
            args = call["args"] or {}
            try:
                if name == "criar_ticket":
                    tool_output = criar_ticket.invoke(args)
                elif name == "status_ticket":
                    tool_output = status_ticket.invoke(args)
                elif name == "uso_conta":
                    tool_output = uso_conta.invoke(args)
                else:
                    tool_output = f"Ferramenta desconhecida: {name}"
            except Exception as e:
                tool_output = f"Erro ao executar {name}: {e}"
            tool_results_msgs.append(ToolMessage(tool_output, name=name, tool_call_id=call["id"]))

        # segunda chamada passando os ToolMessages para o LLM resumir para o usuário
        msgs2 = msgs + [result] + tool_results_msgs
        final = _llm.invoke(msgs2)
        answer = final.content
    else:
        answer = result.content

    # 5) Persistir memória
    append_message(user_phone, "user", user_text)
    append_message(user_phone, "assistant", answer)

    return answer

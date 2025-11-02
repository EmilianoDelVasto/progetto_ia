from fastapi import APIRouter
from pydantic import BaseModel
from travel_agent_api.services.agent_service import Agent


router = APIRouter()

class ChatComplentionRequest(BaseModel):
    messages: list


    model_config={
        "json_schema_extra": {
            "examples": [
                {
                    "messages": [
                        {
                            "role": "user",
                            "content": "Hello"
                        }
                    ]
                }
            ]
        }
    }

@router.post("/travel-agent") # Definizione dell'endpoint POST per il travel agent
def chat_completion(request: ChatComplentionRequest):
    """
    Endpoint per la gestione delle richieste di chat.
    Processa i messaggi ricevuti e restituisce una risposta dall'agente di viaggio.

    Args:
    request (ChatComplentionRequest): La richiesta contenente i messaggi della
    conversazione

    Returns:
    dict: La risposta elaborata dall'agente di viaggio

    Raises:
    HTTPException: In caso di errori durante l'elaborazione della richiesta
    """

    agent = Agent()

    response = agent.chat(request.messages)

    print("*" * 80)
    print("chat_completion")
    print("*" * 80)
    # print("request messages: ", request.messages)
    # print("response: ", response)
    # Restituzione della risposta
    return response

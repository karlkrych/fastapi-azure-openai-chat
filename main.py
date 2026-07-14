import os

from fastapi import FastAPI, HTTPException
from openai import AzureOpenAI, OpenAIError
from pydantic import BaseModel

app = FastAPI(title="Azure OpenAI Chat API")


# --- Konfiguracja Azure OpenAI ze zmiennych srodowiskowych ---
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")
# Nazwa deploymentu modelu w Azure oraz wersja API (z sensownymi domyslnymi wartosciami)
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o-mini")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-08-01-preview")


def get_client() -> AzureOpenAI:
    """Tworzy klienta Azure OpenAI, weryfikujac obecnosc wymaganych zmiennych."""
    if not AZURE_OPENAI_ENDPOINT or not AZURE_OPENAI_KEY:
        raise HTTPException(
            status_code=500,
            detail="Brak konfiguracji: ustaw zmienne AZURE_OPENAI_ENDPOINT oraz AZURE_OPENAI_KEY.",
        )
    return AzureOpenAI(
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_key=AZURE_OPENAI_KEY,
        api_version=AZURE_OPENAI_API_VERSION,
    )


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


@app.post("/", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    """Przyjmuje wiadomosc, przekazuje ja do Azure OpenAI (GPT-4o-mini) i zwraca odpowiedz."""
    client = get_client()
    try:
        completion = client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT,
            messages=[{"role": "user", "content": request.message}],
        )
    except OpenAIError as exc:
        raise HTTPException(status_code=502, detail=f"Blad Azure OpenAI: {exc}") from exc

    answer = completion.choices[0].message.content or ""
    return ChatResponse(response=answer)


@app.get("/health")
def health() -> dict:
    """Prosty endpoint sprawdzajacy stan aplikacji."""
    return {"status": "ok"}

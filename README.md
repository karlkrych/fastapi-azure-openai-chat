# FastAPI + Azure OpenAI (GPT-4o-mini)

Prosty serwis FastAPI z dwoma endpointami:

- `POST /` — przyjmuje `message`, przekazuje do Azure OpenAI (GPT-4o-mini) i zwraca odpowiedz.
- `GET /health` — zwraca `{"status": "ok"}`.

## Instalacja

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Konfiguracja

Ustaw zmienne srodowiskowe (lub skopiuj `.env.example` do `.env`):

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://twoj-zasob.openai.azure.com/"
$env:AZURE_OPENAI_KEY = "twoj-klucz-api"
```

Opcjonalnie: `AZURE_OPENAI_DEPLOYMENT` (domyslnie `gpt-4o-mini`) oraz
`AZURE_OPENAI_API_VERSION` (domyslnie `2024-08-01-preview`).

> Nazwa deploymentu musi odpowiadac deploymentowi modelu GPT-4o-mini w Twoim
> zasobie Azure OpenAI.

## Uruchomienie

```powershell
uvicorn main:app --reload
```

Dokumentacja interaktywna: http://127.0.0.1:8000/docs

## Uruchomienie w Dockerze

Skopiuj `.env.example` do `.env` i uzupelnij wartosci, a nastepnie:

```powershell
docker compose up --build
```

Albo bez compose:

```powershell
docker build -t azure-openai-api .
docker run -p 8000:8000 --env-file .env azure-openai-api
```

## Przyklad uzycia

```powershell
curl -X POST http://127.0.0.1:8000/ `
  -H "Content-Type: application/json" `
  -d '{\"message\": \"Czesc, jak sie masz?\"}'
```

Odpowiedz:

```json
{ "response": "..." }
```

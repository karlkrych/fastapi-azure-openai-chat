FROM python:3.12-slim

# Nie buforuj pyc, wypisuj logi od razu
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Najpierw zaleznosci (lepsze cache warstw)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kod aplikacji
COPY main.py .

# Uruchom jako uzytkownik bez uprawnien roota
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

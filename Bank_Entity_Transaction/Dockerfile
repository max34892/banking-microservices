FROM python:3.11-slim

WORKDIR /app

# ✅ Labels add here
LABEL project="banking-app"
LABEL service="transaction-service"
LABEL env="dev"

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
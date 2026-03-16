FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
# Cloud Run gives us a $PORT environment variable automatically
CMD exec uvicorn main:app --host 0.0.0.0 --port $PORT
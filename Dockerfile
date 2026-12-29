
FROM python:3.12-slim

WORKDIR /application

COPY exigences.txt .

RUN pip install --no-cache-dir --default-timeout=300 --retries=10 -r exigences.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "api.principal:application", "--host", "0.0.0.0", "--port", "8000"]

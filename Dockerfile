FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV PORT=8080
ENV CARD_TOTAL_LIMIT=8400
EXPOSE 8080
CMD ["python", "app.py"]

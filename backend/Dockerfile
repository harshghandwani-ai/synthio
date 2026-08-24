FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ ./backend/
# Also need to copy the DB for local Docker test if no external DB is provided
# We'll rely on mounting or assuming it's built separately, but let's copy the seed script just in case
COPY *.csv ./
COPY seed_db.py .
RUN python seed_db.py

EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]

# The Exploratory tab's service: Flask + DuckDB over the tables exported from the dashboard (data/), on Cloud Run.
# One process and one instance (the visitor limits and the day's budget are kept in memory); the key comes from Secret
# Manager as GOOGLE_API_KEY, the grounding check runs under the service account.
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV PYTHONUNBUFFERED=1
CMD exec gunicorn --bind :$PORT --workers 1 --threads 8 --timeout 120 app:app

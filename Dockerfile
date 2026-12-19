FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY predict.py model.joblib Housing.csv ./

ENV PYTHONUNBUFFERED=1
CMD ["python", "predict.py"]

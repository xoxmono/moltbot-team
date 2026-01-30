# syntax=docker/dockerfile:1
FROM python:3.12-slim AS builder
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*
WORKDIR /app
# Install dependencies
RUN pip install --no-cache-dir flask pandas scikit-learn shap
COPY model.py .
COPY requirements.txt .
RUN pip install -r requirements.txt

FROM python:3.12-slim AS runtime
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /app/model.py .
EXPOSE 5001
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s \
  CMD curl -f http://localhost:5001/healthz || exit 1
CMD ["python","-u","model.py"]
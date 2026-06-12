FROM python:3.12-slim
ARG DEBIAN_FRONTEND=noninteractive
WORKDIR /app
COPY requirements.txt* ./
RUN if [ -f requirements.txt ]; then pip install --no-cache-dir -r requirements.txt; fi
COPY . .
CMD ["python", "-m", "app.main"]

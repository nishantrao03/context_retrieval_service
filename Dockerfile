
FROM python:3.12.5-slim

# Prevent Python from buffering logs
ENV PYTHONUNBUFFERED=1

# Set application directory
WORKDIR /app

# Install Python dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu \
    && pip install --no-cache-dir -r requirements.txt

# Copy CRS application
COPY . .

# Hugging Face model cache location
ENV HF_HOME=/app/.cache/huggingface

# Render provides PORT; use 8000 as the local default
EXPOSE 8000

CMD ["sh", "-c", "uvicorn app:app --host 0.0.0.0 --port ${PORT:-8000}"]

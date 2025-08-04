# Use a lightweight Python image
FROM python:3.9-slim

# Set environment variables
ENV MODEL_NAME="facebook/m2m100_418M"

# Install system packages
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Set the working directory
WORKDIR /app

# Cache the model (optional for faster startup)
RUN python -c "from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer; \
    M2M100ForConditionalGeneration.from_pretrained('${MODEL_NAME}'); \
    M2M100Tokenizer.from_pretrained('${MODEL_NAME}')"

# Copy the FastAPI code
COPY app/ /app/app/

# Expose FastAPI port
EXPOSE 8000

# Run FastAPI using Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
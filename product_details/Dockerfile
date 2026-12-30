
# 1. Get Python base image
FROM python:3.12-slim

# 2. Set working directory
WORKDIR /app

# 3. Copy requirements
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy project code
COPY product.py .

# 6. Expose application port
EXPOSE 8000

# 7. Start FastAPI server
CMD ["uvicorn", "product:app", "--host", "0.0.0.0", "--port", "8000"]

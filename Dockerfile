# 1. Use an official lightweight Python image
FROM python:3.12-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy only requirements first (to leverage Docker cache)
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of the application code and the model
COPY src/ ./src/
COPY models/ ./models/

# 6. Set PYTHONPATH so the API can find the 'logic' and 'schemas' modules
ENV PYTHONPATH=/app/src

# 7. Expose the port FastAPI runs on
EXPOSE 8000

# 8. Command to run the API
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]

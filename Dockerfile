FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Copy requirements file
COPY server/requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY server/app.py .
COPY web/ ./web/

# Expose port (will be overridden by docker-compose)
EXPOSE 5000

# Run the application
CMD ["python", "app.py"]

# Use Python 3.10 slim image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Create logs directory
RUN mkdir -p logs

# Expose port 8080
EXPOSE 8080

# Set environment variable for Flask
ENV FLASK_APP=app.py
ENV PORT=8080

# Run the Flask app
CMD ["python", "app.py"]


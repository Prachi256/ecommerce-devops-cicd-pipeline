# Use Python 3.12 as the base image
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend application files
COPY . .

# Expose Flask application port
EXPOSE 5000

# Start Flask application
CMD ["python", "app.py"]

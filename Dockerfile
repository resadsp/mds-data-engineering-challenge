# Use Python 3.9 as base image
FROM python:3.9-slim

# Set working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Install dependencies from requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Expose port for any web services if necessary
EXPOSE 5000

# Define environment variable (optional, example for Flask app)
ENV FLASK_APP=src.main

# Run the main.py file when the container starts
CMD ["python", "src/main.py"]

# Step 1: Use official Python runtime as a parent image
FROM python:3.9-slim

# Step 2: Set the working directory in the container
WORKDIR /app

# Step 3: Copy the current directory contents into the container at /app
COPY . /app

# Step 4: Install the dependencies inside the container
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Set the PYTHONPATH environment variable (for Python imports)
ENV PYTHONPATH=/app/src:$PYTHONPATH

# Step 6: Run the tests on container startup (optional, can be replaced with your app)
CMD ["pytest", "tests", "--cov=src", "--cov-report=html"]

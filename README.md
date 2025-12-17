# MDS Data Engineer Test

## Overview

This repository contains a solution for the MDS Data Engineer Test, focusing on building a scalable and extensible data processing system using object-oriented programming (OOP) principles and adhering to SOLID principles.

The project involves:
- **Batching messages** using a Poisson distribution
- **File bucketing** for more efficient file processing
- **Worker pool management** using threads
- **Tournament optimization** (bonus task)

## Project Structure

This project is structured into several key components, each addressing a specific part of the task:

```
mds_data_engineer_test/
├── src/                       # Source code (all Python files)
│   ├── data_processing/        # Handling message batching
│   │   ├── __init__.py         # Package initialization
│   │   ├── message_batcher.py  # Logic for batching messages
│   ├── file_processing/        # Handling file bucketing
│   │   ├── __init__.py         # Package initialization
│   │   ├── file_bucketer.py    # Logic for bucketing files
│   ├── workers/                # Worker pool handling
│   │   ├── __init__.py         # Package initialization
│   │   ├── worker_pool.py      # Logic for managing worker pool
│   ├── tournament/             # Bonus task: Tournament optimization
│   │   ├── __init__.py         # Package initialization
│   │   ├── tournament.py       # Logic for tournament optimization
│   ├── main.py                 # Entry point for the application
├── tests/                      # Tests
│   ├── __init__.py             # Package initialization
│   ├── test_data_processing.py # Tests for message batching
│   ├── test_file_processing.py # Tests for file bucketing
│   ├── test_workers.py         # Tests for worker pool
│   ├── test_tournament.py      # Tests for bonus task (tournament)
├── requirements.txt            # List of dependencies
├── Dockerfile                  # Docker configuration
├── .gitignore                  # Files to be ignored by git
└── README.md                   # Project documentation
```

## How to Set Up and Run the Project

### 1. **Clone the repository:**
```bash
git clone https://github.com/resadsp/mds_data_engineer_test.git
cd mds_data_engineer_test
```

### 2. **Install dependencies:**
You can install the required dependencies using **Docker** or directly on your machine.

#### Using Docker:
Build the Docker image:
```bash
docker build -t mds_data_engineer_test .
```

Run the tests:
```bash
docker run --rm mds_data_engineer_test pytest tests --cov=src
```

#### Directly on your machine (if not using Docker):
Make sure you have **Python 3.9+** installed, and then run:
```bash
pip install -r requirements.txt
pytest tests --cov=src
```

### 3. **Running the application:**
If you have implemented a service or need to execute the app:

```bash
docker run --rm -p 5000:5000 mds_data_engineer_test
```

### 4. **Running tests with coverage:**
To check code coverage, you can use **pytest** with **coverage**:

```bash
docker run --rm mds_data_engineer_test pytest tests --cov=src --cov-report=html
```

This will generate a **HTML coverage report** in the `htmlcov/` directory.

### 5. **Running the tournament optimization (bonus task):**
The tournament optimization will be part of the bonus task. It ensures that players are grouped optimally to minimize repetition of opponents. You can run it using the main app or by calling `generate_round()` from the **TournamentOptimized** class.

### Additional Information
This project follows **SOLID principles** to ensure that the code is maintainable and easily extensible in the future.

## License

This project is open source and available under the MIT License.

---

**Bonus:**
You will find an additional implementation for **tournament optimization** in the `src/tournament/tournament.py`. This task optimizes how players are seated at tables and minimizes repeated matchups.

---

### Requirements

Create a `requirements.txt` file with the following content:

```text
# requirements.txt

pytest==6.2.4           # Test framework
pytest-cov==2.12.1       # Coverage integration for pytest
flask==2.0.1             # Optional: If you're creating an actual web service for your app
```

---

### Dockerfile

Create a **Dockerfile** to package your project in a container:

```dockerfile
# Dockerfile

# Step 1: Start with Python 3.9 image
FROM python:3.9-slim

# Step 2: Set the working directory inside the container
WORKDIR /app

# Step 3: Copy all files into the container
COPY . /app

# Step 4: Install the dependencies from requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Set the PYTHONPATH environment variable
ENV PYTHONPATH=/app/src:$PYTHONPATH

# Step 6: Run the application (for testing, replace with main.py or any other entry point)
CMD ["pytest", "tests", "--cov=src", "--cov-report=html"]
```

---

### .gitignore

Create a **.gitignore** file to ignore unnecessary files:

```gitignore
# .gitignore

# Python bytecode files
__pycache__/
*.pyc
*.pyo
*.pyd

# Virtual environments
venv/
env/

# IDE files
.vscode/
.idea/

# Docker files
docker-compose.override.yml

# Test results
*.log
*.tox
*.coverage
*.coverage.*
nosetests.xml
coverage.xml
*.hypothesis/
```

---

### Git Workflow

1. **Initialize the Git repo:**
   ```bash
   git init
   ```

2. **Add all files to Git:**
   ```bash
   git add .
   git commit -m "Initial commit with full project structure"
   ```

3. **Create a GitHub repo** and link it with your local:

   On GitHub, create a new repository (if you don’t already have one), and then link it with:

   ```bash
   git remote add origin https://github.com/resadsp/mds_data_engineer_test.git
   git push -u origin master
   ```

---

### Running Tests with Coverage

To run tests and check for code coverage:

```bash
pytest tests --cov=src --cov-report=html
```

This will generate an **HTML coverage report** inside the `htmlcov/` directory.

---

### Final Notes

This project adheres to **SOLID principles** to ensure maintainability, scalability, and extensibility.

**Good luck with your submission!**

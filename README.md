# MDS Data Engineering Challenge

## Overview
This project simulates a data processing system that handles message batching, file bucketing, and tournament scheduling using **Object-Oriented Programming (OOP)** and **SOLID principles**. The system consists of multiple components including data processing, file processing, tournament scheduling, and worker pool management. It is **Dockerized** for easy testing and deployment.

## Project structure
mds-data-engineering-challenge/
│
├── src/
│   ├── main.py                   # Entry point for the application
│   ├── app/
│   │   ├── views.py              # Application views (Flask-based)
│   │   └── __init__.py
│   │   └── templates/
│   │       └── stats.html        # Example HTML template
│   ├── data_processing/
│   │   ├── message_batcher.py    # Handles message batching
│   │   └── __init__.py
│   ├── file_processing/
│   │   ├── file_bucketer.py      # Handles file bucketing and packing strategies
│   │   └── __init__.py
│   ├── tournament/
│   │   ├── tournament.py         # Handles tournament scheduling and optimization
│   │   └── __init__.py
│   └── workers/
│       ├── worker_pool.py        # Manages worker threads for processing
│       └── __init__.py
│
├── tests/
│   ├── test_data_processing.py   # Unit tests for message batching
│   ├── test_file_processing.py   # Unit tests for file bucketing
│   ├── test_tournament.py        # Unit tests for tournament scheduling
│   ├── test_workers.py           # Unit tests for worker pool management
│   └── __init__.py
│
├── .gitignore                    # Specifies files to ignore in Git
├── docker-compose.yml            # Docker Compose configuration file
├── Dockerfile                    # Docker configuration file
├── README.md                     # Project documentation
├── requirements.txt              # Python dependencies
└── main.py                       # Entry point for the application

## Key components
- **Data Processing (`message_batcher.py`)**: Handles incoming messages and batches them for processing. Messages are collected for a defined interval and processed together as a batch.
- **File Processing (`file_bucketer.py`)**: Manages the bucketing of files into predefined bucket sizes (e.g., 10MB). Files are packed according to a defined packing strategy, and once a bucket is full, it is sent for processing.
- **Tournament Scheduling (`tournament.py`)**: Optimizes tournament scheduling to ensure that players are matched with as many different opponents as possible. Generates rounds of matches, with players split across multiple tables.
- **Worker Pool (`worker_pool.py`)**: Manages a pool of worker threads to process batches of messages and files concurrently.

## Requirements
- Python 3.9+
- Docker (for running in container)

## Installation
1. Clone the repository:
   git clone https://github.com/resadsp/mds-data-engineering-challenge.git
   cd mds-data-engineering-challenge

2. Install dependencies:
   pip install -r requirements.txt

3. Running with Docker:
   docker-compose up --build
   # Builds the image based on Dockerfile and starts the container using docker-compose.yml

4. Running locally (without Docker):
   python src/main.py

5. Run tests:
   pytest tests --cov=src --cov-report=html
   # Coverage report will be generated in htmlcov/index.html

## Usage
The entry point for the application is the main.py file. It simulates the data processing system by emitting messages, processing files, and scheduling a tournament.

- Run the application:
  python src/main.py

- How it works:
  - MessageBatcher emits messages periodically and collects them into batches for processing.
  - FileBucketer adds files and packs them into buckets before sending them to the worker pool.
  - TournamentOptimized generates an optimized tournament schedule, ensuring minimal repeat matchups.

## Testing
- Run all tests:
  pytest tests

- Coverage: Tests cover all major components of the system—data processing, file bucketing, worker pool management, and tournament scheduling.
- Mocking: Used to simulate message emissions, file sizes, and worker processing.

## Docker
- Build and run with Docker Compose:
  docker-compose up --build
  # Builds the Docker image and starts the app on port 5000 exposed to the host

- Optional: View coverage after tests in htmlcov/index.html

## Extending the system
- **Custom File Packing Strategy**: Create a class that inherits from FilePackingStrategy and implement pack(files, max_size).
- **New Tournament Scheduling Logic**: Extend TournamentOptimized and override generate_round().
- **Custom Worker Tasks**: Add new worker types managed by ThreadPoolExecutor in worker_pool.py.

## Conclusion
With its modular structure and Docker support, this project is easy to maintain, extend, and deploy. The use of OOP and SOLID principles ensures scalability and maintainability. Comprehensive unit tests provide confidence that the system behaves as expected.

## License
MIT License © 2025 Resad Spahovic, Python Engineer

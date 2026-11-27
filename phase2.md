# PHASE 2: PROJECT STRUCTURE AND PYTHON ENVIRONMENT SETUP

Project: Real-Time Flight Movement and Weather Analytics System – BLR

Project location:

/mnt/d/FLIGHT

Phase 1 environment inspection is complete.

## EXISTING ENVIRONMENT

- Ubuntu WSL
- Python 3.14.4
- pip 25.1.1
- OpenJDK 21.0.12
- Apache Kafka 4.3.1
- Kafka installed at /home/yashaswi_a_r/kafka
- Kafka broker currently stopped
- PostgreSQL 18.6
- PostgreSQL currently running on port 5432
- Existing PostgreSQL database: weather_db
- Docker Desktop 29.7.2 installed on Windows but currently stopped
- Superset source repository exists at /home/yashaswi_a_r/weather-dashboard/superset

## PROJECT OBJECTIVE

Develop a complete real-time flight and weather analytics platform for Kempegowda International Airport, Bengaluru.

Mandatory architecture:

- 2 Python producers
- 2 Python consumers
- 3 initial Kafka topics
- 1 PostgreSQL database
- 2 Apache Superset dashboards

Data sources:

1. OpenSky Network API
2. Open-Meteo API

Kafka topics:

1. flight_data
2. flight_movements
3. weather_data

PostgreSQL database:

flight_analytics_db

Superset dashboards:

1. BLR Public Flight Information
2. BLR Flight Operations Analytics

IMPORTANT: Do not use Power BI or SQLite.

## TASK 1: CREATE PROJECT DIRECTORY STRUCTURE

Create this structure:

FLIGHT/
    config/
    producers/
    consumers/
    utils/
    database/
    sql/
    logs/
    tests/
    docs/

Create __init__.py files in:

- config/
- producers/
- consumers/
- utils/
- database/

Do not create producer or consumer implementation scripts yet.

## TASK 2: CREATE PYTHON VIRTUAL ENVIRONMENT

Create a dedicated virtual environment:

/mnt/d/FLIGHT/.venv

Use the existing Python installation initially.

Commands should use python3 explicitly.

Activate the virtual environment and verify:

python --version
pip --version

Do not modify system Python.

Do not use sudo pip.

If Python 3.14 compatibility problems occur, report them rather than forcing installations.

## TASK 3: CREATE INITIAL CONFIGURATION FILES

Create:

1. .gitignore
2. .env.example
3. requirements.txt
4. README.md

The .gitignore must exclude:

.env
.venv/
__pycache__/
*.pyc
logs/
.pytest_cache/
.coverage

The .env.example should contain placeholders only.

Include:

OPENSKY_CLIENT_ID=
OPENSKY_CLIENT_SECRET=

OPENMETEO_BASE_URL=https://api.open-meteo.com/v1/forecast

AIRPORT_CODE=BLR
AIRPORT_LATITUDE=13.1986
AIRPORT_LONGITUDE=77.7066

KAFKA_BOOTSTRAP_SERVERS=localhost:9092

FLIGHT_TOPIC=flight_data
MOVEMENT_TOPIC=flight_movements
WEATHER_TOPIC=weather_data

DB_HOST=localhost
DB_PORT=5432
DB_NAME=flight_analytics_db
DB_USER=
DB_PASSWORD=

Never place actual credentials in .env.example.

Do not create .env with real credentials yet.

## TASK 4: INITIAL REQUIREMENTS

Prepare a compatible requirements.txt for the streaming application.

Consider:

- kafka-python or kafka-python-ng
- requests
- python-dotenv
- psycopg
- pydantic
- pytest

Check compatibility with Python 3.14 before installing.

Do not install Apache Superset into this project's virtual environment.

Do not install unnecessary libraries.

## TASK 5: README

Create an initial README explaining:

- Project title
- Project objectives
- Problem statement
- Technology stack
- Two-producer architecture
- Three Kafka topics
- Two-consumer architecture
- PostgreSQL database
- Two Superset dashboards

Do not claim that the system is already operational.

## TASK 6: VERIFICATION

After creating the structure:

1. Display the complete directory tree.
2. Verify that .venv exists.
3. Verify Python and pip inside .venv.
4. Verify .env is excluded by .gitignore.
5. Verify that .env.example contains placeholders only.
6. Report requirements compatibility.
7. List all created files.

## STRICT RULES

- Do not start Kafka.
- Do not modify Kafka configurations.
- Do not modify existing Kafka topics.
- Do not modify PostgreSQL databases.
- Do not create flight_analytics_db yet.
- Do not start Docker.
- Do not install Superset.
- Do not write producer or consumer implementations.
- Do not access or modify REALTIMEWEATHER.

Complete Phase 2 only.

Stop and provide a verification report.
Wait for approval before Phase 3.
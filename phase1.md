# PROJECT: REAL-TIME FLIGHT MOVEMENT AND WEATHER ANALYTICS SYSTEM – BLR

I am developing an MSc Data Science project using Antigravity IDE and Ubuntu through WSL.

My project folder is:

`/mnt/d/FLIGHT`

The folder is currently empty.

I want to build a complete real-time flight movement and weather analytics platform for Kempegowda International Airport, Bengaluru (BLR).

## 1. FINAL TECHNOLOGY STACK

- IDE: Antigravity
- Operating System: Ubuntu WSL
- Programming Language: Python
- Flight Data API: OpenSky Network
- Weather Data API: Open-Meteo
- Streaming Platform: Apache Kafka
- Database: PostgreSQL
- Visualization: Apache Superset

IMPORTANT:
I AM NOT USING POWER BI.
I AM USING APACHE SUPERSET.

## 2. MANDATORY PROJECT ARCHITECTURE

The final system must contain:

### TWO PRODUCERS

Producer 1 – Flight Producer
- Connects to OpenSky Network API.
- Authenticates using OAuth2.
- Retrieves aircraft state-vector information.
- Filters aircraft around Bengaluru airport.
- Publishes flight data to Kafka.

Producer 2 – Weather Producer
- Connects to Open-Meteo API.
- Retrieves Bengaluru weather information.
- Collects temperature, humidity, wind speed, wind direction and precipitation.
- Publishes weather information to Kafka.

### THREE INITIAL KAFKA TOPICS

1. flight_data
2. flight_movements
3. weather_data

### TWO CONSUMERS

Consumer 1 – Flight Consumer
- Subscribes to flight_data and flight_movements.
- Processes and transforms aircraft information.
- Stores processed information in PostgreSQL.

Consumer 2 – Weather Consumer
- Subscribes to weather_data.
- Processes and transforms weather information.
- Stores weather information in PostgreSQL.

### ONE POSTGRESQL DATABASE

Database name:

flight_analytics_db

### TWO APACHE SUPERSET DASHBOARDS

Dashboard 1:
BLR – Public Flight Information Dashboard

Dashboard 2:
BLR – Flight Operations Analytics Dashboard

Both dashboards must use the same PostgreSQL database.

## 3. IMPORTANT DEVELOPMENT RULES

- Develop the project phase by phase.
- Use modular Python architecture.
- Do not generate the entire project immediately.
- Do not use SQLite.
- Do not use Power BI.
- Do not use mock data as the final data source.
- Do not hardcode API credentials.
- Use .env for credentials.
- Add .env to .gitignore.
- Implement proper logging and exception handling.
- Use UTC timestamps consistently.
- Do not modify my existing REALTIMEWEATHER project.
- Do not overwrite existing Kafka configurations.
- Do not modify existing PostgreSQL databases.
- Reuse existing installations wherever possible.
- Do not reinstall software unnecessarily.

## 4. PHASE 1 – ENVIRONMENT INSPECTION ONLY

Before creating any project files, inspect my existing WSL environment.

Check the following:

1. Current working directory.
2. Operating system and Ubuntu version.
3. WSL environment.
4. Python version.
5. Python pip version.
6. Java version.
7. Apache Kafka installation path.
8. Apache Kafka version.
9. Kafka broker status.
10. Existing Kafka topics.
11. PostgreSQL installation.
12. PostgreSQL version.
13. PostgreSQL service status.
14. Existing PostgreSQL databases.
15. Docker installation and version.
16. Docker daemon status.
17. Apache Superset availability.
18. Available disk space.

Use safe, read-only inspection commands.

If a service is not running, report that it is not running.

DO NOT start or restart services.

DO NOT install or uninstall anything.

DO NOT modify configurations.

DO NOT create project files.

DO NOT expose passwords, API tokens or other secrets in terminal output.

If a component cannot be verified, clearly report that.

## 5. EXPECTED REPORT

Prepare a detailed environment inspection report using this structure:

| Component | Installed Version | Status | Remarks |
| Python | | | |
| pip | | | |
| Java | | | |
| Apache Kafka | | | |
| Kafka Broker | | | |
| PostgreSQL | | | |
| PostgreSQL Service | | | |
| Docker | | | |
| Docker Daemon | | | |
| Apache Superset | | | |
| Disk Space | | | |

After the table, explain:

1. Which existing installations can be reused.
2. Which services need to be started later.
3. Which dependencies are missing.
4. Any compatibility issues.
5. Recommended next steps.

## 6. STRICT STOP CONDITION

THIS IS PHASE 1 ONLY.

Do not proceed to Phase 2.

Do not create the folder structure.

Do not create Python scripts.

Do not install dependencies.

Do not configure APIs.

Finish the inspection report and WAIT for my approval.

I will share the report with ChatGPT before proceeding to the next phase.
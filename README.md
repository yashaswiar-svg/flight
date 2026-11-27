# Real-Time Flight Movement and Weather Analytics System – BLR

## Project Overview
This project is an MSc Data Science real-time streaming and analytics platform designed for **Kempegowda International Airport, Bengaluru (BLR)**. The system ingests, processes, and analyzes real-time aircraft state vectors and meteorological data around BLR to support flight operations, delay tracking, and public flight status monitoring.

> **Status Notice:** Phases 1–10 are **fully completed**. Apache Superset is installed in an isolated environment, connected to PostgreSQL (`flight_analytics_db`), and serving two independent interactive dashboards on `http://localhost:8088`. All 104 tests are passing.

---

## Technology Stack
- **Operating Environment:** Ubuntu Linux via WSL 2
- **Development Tool:** Antigravity IDE
- **Programming Languages & Runtimes:**
  - Python 3.14 (`.venv` for Kafka producers, consumers, and database repository)
  - Python 3.11.18 (`superset_env` for Apache Superset 6.1.0)
- **Flight Data API:** [OpenSky Network API](https://opensky-network.org/) (OAuth2 Authenticated)
- **Weather Data API:** [Open-Meteo API](https://open-meteo.com/)
- **Message Broker & Streaming:** Apache Kafka (KRaft mode, port 9092)
- **Relational Database:** PostgreSQL (`flight_analytics_db`, port 5432)
- **Business Intelligence & Visualization:** Apache Superset 6.1.0 (port 8088)

---

## System Architecture

```
                              +--------------------------+
                              |   OpenSky Network API    |
                              |  (OAuth2 Authenticated)  |
                              +-------------+------------+
                                            |
                                            v (Polled every 10s)
                               +----------------------------+
                               |    run_flight_producer     |
                               |      [FlightProducer]      |
                               +------+--------------+------+
                                      |              |
                      flight_data     |              | flight_movements
                      topic           v              v topic
                        +------------------+   +--------------------+
                        | Kafka Broker     |   | Kafka Broker       |
                        | Topic:           |   | Topic:             |
                        | flight_data      |   | flight_movements   |
                        +--------+---------+   +---------+----------+
                                 \                      /
                                  \                    /
                                   v                  v
                               +----------------------------+
                               |    run_flight_consumer     |
                               |      [FlightConsumer]      |
                               | Group: blr-flight-consumer |
                               +--------------+-------------+
                                              |
                                              | (Batched Transactional Inserts)
                                              v
+-----------------------+     +-------------------------------+
|    Open-Meteo API     |     |      PostgreSQL Database      |
| (Surface & Forecasts) |     |     (flight_analytics_db)     |
+-----------+-----------+     |                               |
            |                 | - flight_records              |
            v (Polled 60s)    | - flight_movements            |
+-----------------------+     | - weather_current             |
|  run_weather_producer |     | - weather_forecasts           |
|   [WeatherProducer]   |     | - ingestion_errors            |
+-----------+-----------+     +---------------+---------------+
            |                                 ^
            v weather_data                    | (Transactional Inserts)
+-----------------------+                     |
| Kafka Broker          |                     |
| Topic: weather_data   |                     |
+-----------+-----------+                     |
            |                                 |
            v                                 |
+-----------------------+                     |
|  run_weather_consumer |                     |
|   [WeatherConsumer]   |---------------------+
| Group: blr-weather    |
+-----------------------+
            |
            v
+-------------------------------------------------------------+
|              Analytical Views (sql/views.sql)               |
|  - view_public_live_flights       - view_operations_flight  |
|  - view_public_current_weather    - view_operations_weather |
|  - view_public_forecast           - view_operations_quality |
+------------------------------+------------------------------+
                               |
                               v (Port 8088)
+-------------------------------------------------------------+
|                Apache Superset 6.1.0                        |
|                                                             |
| [Dashboard A: BLR Public Flight Information Dashboard]     |
| [Dashboard B: BLR Flight Operations Analytics Dashboard]    |
+-------------------------------------------------------------+
```

---

## Apache Superset Dashboards (Phase 10)

Superset serves two independent interactive dashboards:

### 1. Dashboard A – BLR Public Flight Information Dashboard
- **URL**: [http://localhost:8088/superset/dashboard/blr-public-flight-information/](http://localhost:8088/superset/dashboard/blr-public-flight-information/)
- **Target Audience**: General public and airline passengers.
- **Key Visualizations**:
  - Real-time KPI cards: active aircraft, movement counts, surface temperature, wind speed.
  - Live monitored aircraft table with flight identification, altitude, velocity, and transponder track.
  - Airspace activity distributions and altitude profiles.
  - Weather summary, 24-hour hourly temperature trends, and precipitation forecast.
  - Operational notice and aeronautical limitation disclaimers.
- **Auto-Refresh**: Every 30 seconds.
- **Screenshot**: [`docs/screenshots/dashboard_a_public_flight_info.png`](file:///d:/FLIGHT/docs/screenshots/dashboard_a_public_flight_info.png)

### 2. Dashboard B – BLR Flight Operations Analytics Dashboard
- **URL**: [http://localhost:8088/superset/dashboard/blr-flight-operations-analytics/](http://localhost:8088/superset/dashboard/blr-flight-operations-analytics/)
- **Target Audience**: Airport operational teams, flight dispatchers, and aviation safety analysts.
- **Key Visualizations**:
  - Operational KPIs: total telemetry vectors, distinct airframes, movement counts, peak wind gusts, ingestion error count.
  - Airspace transitions breakdown (Treemap) and ground speed distribution.
  - Climb and descent dynamics (vertical rate m/s over time).
  - Spatial coordinates and geographic tracking around BLR terminal area.
  - Weather impact correlation: movements vs. wind speed and gusts.
  - Pipeline ingestion health, SLA tracking, and error quarantine monitor.
- **Auto-Refresh**: Every 60 seconds.
- **Screenshot**: [`docs/screenshots/dashboard_b_operations_analytics.png`](file:///d:/FLIGHT/docs/screenshots/dashboard_b_operations_analytics.png)

---

## Quickstart & Service Execution

### 1. Start Core Services & Superset
```bash
# Launch Kafka and Superset
wsl bash /mnt/d/FLIGHT/scripts/start_services_daemon.sh

# Verify all services and dashboards
wsl /home/yashaswi_a_r/superset_env/bin/python /mnt/d/FLIGHT/scripts/verify_superset.py
```

### 2. Start Streaming Pipeline (Phase 9)
```bash
python run_pipeline.py
```

### 3. Stop Superset
```bash
wsl bash /mnt/d/FLIGHT/scripts/stop_superset.sh
```

---

## Superset Access Credentials
- **Web UI**: [http://localhost:8088](http://localhost:8088)
- **Username**: `admin`
- **Password**: `admin`

---

## Project Structure
```
FLIGHT/
├── config/                  # Configuration templates and loaders
│   ├── __init__.py
│   └── superset_config.py.example # Superset configuration template
├── producers/               # Core Kafka producer implementations
│   ├── __init__.py
│   ├── opensky_auth.py           # OpenSky OAuth2 token management
│   ├── opensky_client.py         # OpenSky REST API client
│   ├── openmeteo_client.py       # Open-Meteo REST API client
│   ├── flight_producer.py        # Flight telemetry & movement event Kafka producer
│   └── weather_producer.py       # Surface observation & hourly forecast Kafka producer
├── consumers/               # Core Kafka consumer implementations
│   ├── __init__.py
│   ├── flight_consumer.py        # Subscribes to flight_data & flight_movements
│   └── weather_consumer.py       # Subscribes to weather_data
├── database/                # Database connection, schema DDL, and repository
│   ├── __init__.py
│   ├── connection.py             # PostgreSQL connection factory via psycopg 3
│   ├── schema.py                 # Schema DDL & views executor and verification
│   └── repository.py             # Transactional CRUD repository with idempotency
├── sql/                     # DDL and analytical views
│   ├── schema.sql                # Five-table DDL with indexes and constraints
│   └── views.sql                 # Six analytical views prepared for Superset
├── scripts/                 # Management, setup, and verification utilities
│   ├── run_superset.sh           # Superset foreground starter
│   ├── stop_superset.sh          # Superset shutdown script
│   ├── start_services_daemon.sh  # Kafka and Superset daemon runner
│   ├── setup_superset_db_and_datasets.py # Database & dataset registration
│   ├── create_dashboards.py      # Automated Slice & Dashboard creator
│   └── verify_superset.py        # Service & dashboard verification
├── run_pipeline.py          # Central orchestrator and subprocess supervisor
├── run_flight_producer.py   # Standalone runner for FlightProducer
├── run_weather_producer.py  # Standalone runner for WeatherProducer
├── run_flight_consumer.py   # Standalone runner for FlightConsumer
├── run_weather_consumer.py  # Standalone runner for WeatherConsumer
├── logs/                    # Application runtime rotating logs (gitignored)
├── tests/                   # Test suite (104 passing tests)
├── docs/                    # Technical documentation
│   ├── opensky_api_documentation.md
│   ├── openmeteo_api_documentation.md
│   ├── kafka_infrastructure.md
│   ├── kafka_consumers.md
│   ├── postgresql_database.md
│   ├── end_to_end_pipeline.md
│   ├── superset_setup.md
│   └── screenshots/
│       ├── dashboard_a_public_flight_info.png
│       └── dashboard_b_operations_analytics.png
├── .env.example             # Template for environment configuration
├── pytest.ini               # Pytest execution configuration
├── requirements.txt         # Python application dependencies
└── README.md                # Project documentation
```

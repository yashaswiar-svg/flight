# PHASE 9 – END-TO-END REAL-TIME PIPELINE INTEGRATION

Project: Real-Time Flight Movement and Weather Analytics System for Bengaluru (BLR)

Project directory: /mnt/d/FLIGHT

Phases 1–8 have been completed.

Implement Phase 9 only.

## 1. Objective

Integrate all existing components into one functioning end-to-end real-time data pipeline.

The final data flow must be:

OpenSky API → Flight Producer → Kafka → Flight Consumer → PostgreSQL

Open-Meteo API → Weather Producer → Kafka → Weather Consumer → PostgreSQL

PostgreSQL database:

flight_analytics_db

## 2. Preserve Existing Components

Reuse the existing:

Producers:
- producers/flight_producer.py
- producers/weather_producer.py

Consumers:
- consumers/flight_consumer.py
- consumers/weather_consumer.py

Kafka topics:
- flight_data
- flight_movements
- weather_data

Database modules:
- database/connection.py
- database/schema.py
- database/repository.py

Existing PostgreSQL tables:
- flight_records
- flight_movements
- weather_current
- weather_forecasts
- ingestion_errors

Do not recreate these components unnecessarily.

Do not create additional project producers or consumers.

There must remain exactly TWO producers and TWO consumers.

## 3. Pipeline Orchestration

Create a reliable way to start and stop the complete pipeline.

Suggested files:

- run_flight_producer.py
- run_weather_producer.py
- run_flight_consumer.py
- run_weather_consumer.py
- run_pipeline.py

The main pipeline launcher should:

1. Check Kafka broker connectivity.
2. Check PostgreSQL connectivity.
3. Verify required Kafka topics exist.
4. Verify the PostgreSQL database and tables exist.
5. Start both producers.
6. Start both consumers.
7. Monitor process health.
8. Handle unexpected process termination.
9. Support graceful shutdown.

Use Python subprocess management or another lightweight, reliable approach.

Do not install a complicated orchestration platform.

Do not modify existing Kafka broker configuration.

## 4. Configuration

Use existing .env configuration.

Support:
- Kafka bootstrap servers.
- Database connection settings.
- Flight polling interval.
- Weather polling interval.
- Consumer group IDs.
- Logging configuration.

Do not expose passwords or API secrets.

Do not create another .env file containing credentials.

## 5. End-to-End Data Verification

Create:

tests/run_end_to_end_pipeline.py

The test must verify the complete flow.

### Flight flow

1. Flight Producer retrieves live OpenSky data.
2. Flight messages reach flight_data.
3. Movement events reach flight_movements where detected.
4. Flight Consumer reads messages.
5. Records are stored in PostgreSQL.
6. Verify the corresponding database records.

### Weather flow

1. Weather Producer retrieves live Open-Meteo data.
2. Current observation and hourly forecast messages reach weather_data.
3. Weather Consumer reads messages.
4. Records are stored in PostgreSQL.
5. Verify the corresponding database records.

Use actual Kafka and PostgreSQL services for live verification.

Do not claim live verification based only on mocked tests.

## 6. Data Quality and Pipeline Monitoring

Implement lightweight monitoring.

Track:
- Flight records received.
- Movement events received.
- Current weather records received.
- Forecast records received.
- Database insertions.
- Duplicate records.
- Processing errors.
- Last successful processing timestamp.
- Consumer health.
- Producer health.

Create a simple pipeline status report or console monitoring output.

Do not build a web dashboard in this phase.

## 7. Logging

Create a consistent logging configuration.

Suggested structure:

logs/
- pipeline.log
- flight_producer.log
- weather_producer.log
- flight_consumer.log
- weather_consumer.log

Requirements:
- Timestamped logs.
- Clear component names.
- Appropriate log levels.
- No API secrets or database passwords.
- Log rotation to prevent unlimited growth.

Ensure sensitive values are masked.

## 8. Data Correctness

Verify:
- All timestamps remain UTC.
- Missing API values remain null.
- Duplicate messages do not create duplicate database rows.
- Failed database transactions do not advance Kafka offsets.
- Malformed messages are recorded in ingestion_errors.
- Movement event confidence and evidence are preserved.

Do not represent aircraft observations as official scheduled arrivals or departures.

Do not claim confirmed runway occupancy from OpenSky state vectors.

If schedule information is required, identify an appropriate schedule data source separately and distinguish official schedules from observed aircraft telemetry. Do not invent schedules.

## 9. Superset Preparation – Important Future Requirement

Do not install or configure Superset yet.

However, prepare the PostgreSQL data so it can support TWO DISTINCT dashboards in Phase 10.

Dashboard A:

BLR Public Flight Information Dashboard

Target audience: General public and passengers.

Potential metrics:
- Live aircraft observations.
- Aircraft identifiers and callsigns.
- Altitude, speed and direction.
- Observed movement activity.
- Current weather.
- 24-hour weather forecast.
- Flight activity summaries.

Dashboard B:

BLR Flight Operations Analytics Dashboard

Target audience: Airport operations and flight-control teams.

Potential metrics:
- Aircraft movement monitoring.
- Observed and inferred movement events.
- Aircraft activity over time.
- Altitude and speed distributions.
- Geographic distribution.
- Weather and wind conditions.
- Historical flight and weather analytics.
- Operational data-quality indicators.

Both dashboards must use flight_analytics_db as their PostgreSQL data source.

Keep their purposes, metrics and layouts separate.

If SQL views would improve dashboard usability, propose and implement appropriate read-only views without damaging existing tables or records.

Do not build the dashboards in Phase 9.

## 10. Testing

Run:
- All existing unit tests.
- Database integration tests.
- Producer tests.
- Consumer tests.
- End-to-end pipeline tests.

Verify the existing 93 tests continue to pass.

Add additional tests for orchestration, health checks and graceful shutdown.

Report exact test counts.

## 11. Documentation

Create:

docs/end_to_end_pipeline.md

Document:
- Complete architecture.
- Data flow.
- How to start Kafka.
- How to start PostgreSQL.
- How to start the complete pipeline.
- How to stop the pipeline.
- How to verify records in PostgreSQL.
- How to inspect logs.
- How to restart after closing WSL or shutting down the laptop.
- Common troubleshooting steps.

Update README.md with complete startup instructions.

## 12. Final Report

Create:

phase9_report.md

Include:
1. Files created and modified.
2. Pipeline orchestration design.
3. Producer and consumer integration.
4. Kafka verification.
5. PostgreSQL verification.
6. End-to-end live test results.
7. Full regression test results.
8. Monitoring and logging details.
9. SQL verification results.
10. Outstanding limitations.
11. Confirmation of exactly two producers and two consumers.

## 13. Strict Stop Condition

Complete Phase 9 only.

Do not begin Superset installation or dashboard creation.

Do not modify the previous REALTIMEWEATHER project or weather_db database.

Stop after completing the implementation, tests and live verification.

Wait for my review of phase9_report.md before proceeding to Phase 10.
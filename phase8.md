# PHASE 8 – POSTGRESQL DATABASE AND DATA PERSISTENCE

Project: Real-Time Flight Movement and Weather Analytics System for Bengaluru (BLR)

Project directory: /mnt/d/FLIGHT

Phases 1–7 are completed.

Implement Phase 8 only.

## 1. Existing Architecture

OpenSky API → Flight Producer → Kafka

Open-Meteo API → Weather Producer → Kafka

Kafka:
- flight_data
- flight_movements
- weather_data

Two consumers:
- consumers/flight_consumer.py
- consumers/weather_consumer.py

Do not recreate these components.

## 2. Database Requirements

Create exactly one project database:

flight_analytics_db

Use the existing PostgreSQL installation.

Important:
- Do not modify weather_db.
- Do not delete existing databases.
- Do not modify existing weather project tables.
- Do not install another database server.
- Do not use SQLite.
- Do not use Pandas for database ingestion.

Use psycopg 3, which is already installed.

Read database configuration from .env.

Never expose database passwords in logs or reports.

## 3. Database Schema

Create the following tables inside flight_analytics_db.

### Table 1: flight_records

Store aircraft telemetry from flight_data.

Suggested fields:
- id
- icao24
- callsign
- origin_country
- time_position
- last_contact
- longitude
- latitude
- baro_altitude
- on_ground
- velocity
- true_track
- vertical_rate
- geo_altitude
- squawk
- position_source
- airport_code
- collection_timestamp
- collection_time_utc
- source
- ingested_at

Preserve nullable source fields.

### Table 2: flight_movements

Store movement events from flight_movements.

Suggested fields:
- id
- icao24
- callsign
- event_type
- event_timestamp
- event_time_utc
- confidence
- evidence
- ingested_at

Store evidence as PostgreSQL JSONB.

Do not claim confirmed arrivals, landings, takeoffs or runway occupancy from transponder observations.

### Table 3: weather_current

Store CURRENT_OBSERVATION records.

Include:
- id
- airport_code
- latitude
- longitude
- weather_timestamp
- weather_time_utc
- temperature
- relative_humidity
- apparent_temperature
- precipitation
- rain
- weather_code
- cloud_cover
- wind_speed
- wind_direction
- wind_gusts
- surface_pressure
- source
- collection_timestamp
- ingested_at

### Table 4: weather_forecasts

Store HOURLY_FORECAST records.

Include:
- id
- airport_code
- forecast_timestamp
- forecast_time_utc
- temperature
- relative_humidity
- precipitation_probability
- precipitation
- weather_code
- cloud_cover
- wind_speed
- wind_direction
- wind_gusts
- source
- collection_timestamp
- ingested_at

Inspect the actual existing forecast message structure before finalizing its columns. Do not invent fields that the API does not provide.

### Table 5: ingestion_errors

Store processing failures and malformed messages.

Include:
- id
- topic
- partition
- message_offset
- message_key
- error_type
- error_message
- raw_payload
- created_at

Use JSONB where appropriate.

## 4. Database Design

Implement:
- Primary keys.
- Appropriate data types.
- NOT NULL constraints only for genuinely mandatory fields.
- Indexes on ICAO24, timestamps, event types and airport codes where useful.
- Appropriate uniqueness or idempotency protection.
- JSONB for structured evidence and raw error payloads.
- UTC timestamp handling.

Avoid duplicate database records when Kafka redelivers messages.

Document the idempotency strategy for each table.

## 5. Database Module

Create:

database/connection.py

database/schema.py

database/repository.py

database/__init__.py

Responsibilities:
- Establish PostgreSQL connections.
- Load credentials securely from .env.
- Initialize the database schema.
- Insert flight records.
- Insert movement events.
- Insert current weather.
- Insert hourly forecasts.
- Store ingestion errors.
- Support transaction commit and rollback.
- Use parameterized SQL.
- Handle connection failures safely.

Keep SQL schema definitions in the sql/ directory.

## 6. Integrate Both Consumers

Modify the existing two consumers carefully.

Flight Consumer:
- Process flight_data.
- Persist flight telemetry into flight_records.
- Process flight_movements.
- Persist events into flight_movements.

Weather Consumer:
- Process CURRENT_OBSERVATION.
- Persist into weather_current.
- Process HOURLY_FORECAST.
- Persist into weather_forecasts.

Critical offset requirement:

Do not commit a Kafka offset until the corresponding database transaction has succeeded.

If database persistence fails:
- Roll back the transaction.
- Do not commit the corresponding Kafka offset.
- Log the error.
- Retry safely according to a bounded retry strategy.

For malformed messages:
- Persist the message details in ingestion_errors.
- Commit the offset only after the error record has been successfully persisted.
- If the error record cannot be stored, do not silently discard the message.

Use idempotent database writes to handle possible redelivery.

## 7. Testing

Create:
- tests/test_database_connection.py
- tests/test_database_schema.py
- tests/test_database_repository.py
- tests/test_consumer_database_integration.py

Test:
- Database connection.
- Schema creation.
- All five tables.
- Flight record insertion.
- Movement event insertion.
- Current weather insertion.
- Forecast insertion.
- Error logging.
- Duplicate message handling.
- Transaction rollback.
- Offset commit only after successful persistence.
- Database failure handling.
- UTC timestamp preservation.

Use a safe test strategy. Do not delete or modify the previous weather_db database.

## 8. Live Integration Verification

Create:

tests/run_live_database_integration.py

Verify:
1. PostgreSQL connection to flight_analytics_db.
2. All five tables exist.
3. Flight records can be inserted.
4. Movement events can be inserted.
5. Current weather can be inserted.
6. Forecast records can be inserted.
7. Ingestion errors can be stored.
8. Records can be queried back.

Where possible, use real messages from Kafka.

Do not delete existing project data just to make the test pass.

## 9. Documentation

Create:

docs/postgresql_database.md

Document:
- Database architecture.
- Database connection settings.
- Five tables and their purposes.
- Column descriptions.
- Indexes.
- Idempotency strategy.
- Transaction handling.
- Kafka offset management.
- How to inspect database records.
- How to start and stop the database-dependent consumers.

Update README.md.

## 10. Final Report

Create phase8_report.md.

Include:
- Database creation verification.
- Schema and table details.
- Consumer integration details.
- Test results.
- Live database verification.
- Sample sanitized SQL query results.
- Confirmation that weather_db remains untouched.
- Any limitations or outstanding issues.

Do not expose .env credentials.

## 11. Strict Stop Condition

Implement Phase 8 only.

Do not begin end-to-end integration or Superset configuration.

Do not create dashboards yet.

After completing implementation, tests and live verification, stop and wait for my review.

Remember: the final project must have exactly TWO separate Apache Superset dashboards in Phase 10:

1. BLR Public Flight Information Dashboard – General/Public audience.
2. BLR Flight Operations Analytics Dashboard – Operational audience.

Both must use PostgreSQL as their data source. Preserve this requirement in subsequent phases.
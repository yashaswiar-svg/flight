# PHASE 7 – IMPLEMENT THE TWO KAFKA CONSUMERS

I am developing my MSc Data Science project:

**Real-Time Flight Movement and Weather Analytics System for Bengaluru (BLR)**

Project directory: `/mnt/d/FLIGHT`

Phases 1–6 are completed. I am now implementing Phase 7.

## 1. Existing Architecture – Preserve It

The current architecture is:

OpenSky API → Flight Producer → Kafka

Open-Meteo API → Weather Producer → Kafka

Kafka topics already created:

1. `flight_data`
2. `flight_movements`
3. `weather_data`

Exactly two producers already exist:

- `producers/flight_producer.py`
- `producers/weather_producer.py`

Do not recreate or replace them.

## 2. Phase 7 Objective

Create exactly TWO project Kafka consumers.

### Consumer 1: Flight Consumer

Create:

`consumers/flight_consumer.py`

Responsibilities:

- Subscribe to `flight_data`.
- Subscribe to `flight_movements`.
- Read JSON messages from both topics.
- Deserialize and validate incoming messages.
- Process aircraft telemetry records.
- Process movement events.
- Preserve aircraft ICAO24 identifiers and callsigns.
- Preserve event timestamps, event types, confidence levels and evidence.
- Handle missing or nullable fields safely.
- Handle malformed JSON and invalid messages without crashing.
- Log processing information clearly.
- Maintain separate processing statistics for flight telemetry and movement events.

Do not interpret `FIRST_OBSERVED` as a confirmed arrival.

Do not interpret `TRANSITION_TO_GROUND` as a confirmed landing.

Do not interpret `TRANSITION_TO_AIRBORNE` as a confirmed takeoff.

Do not claim runway occupancy from OpenSky state-vector observations.

### Consumer 2: Weather Consumer

Create:

`consumers/weather_consumer.py`

Responsibilities:

- Subscribe to `weather_data`.
- Deserialize incoming JSON.
- Validate weather records.
- Support both record types:
  - `CURRENT_OBSERVATION`
  - `HOURLY_FORECAST`
- Preserve timestamps in UTC.
- Preserve airport coordinates and source metadata.
- Preserve measurement units.
- Handle nullable or missing weather values safely.
- Log processed records.
- Maintain separate statistics for current observations and forecast records.

Do not fabricate missing weather values.

## 3. Consumer Configuration

Use the existing `.env` configuration and add only necessary consumer settings to `.env.example`.

Suggested settings:

FLIGHT_CONSUMER_GROUP_ID=blr-flight-consumer-group
WEATHER_CONSUMER_GROUP_ID=blr-weather-consumer-group
KAFKA_AUTO_OFFSET_RESET=earliest

Use the existing:

KAFKA_BOOTSTRAP_SERVERS=localhost:9092

Do not put credentials or secrets in source code.

## 4. Reliability Requirements

Implement:

- Explicit Kafka consumer configuration.
- JSON deserialization.
- Appropriate consumer group IDs.
- Manual offset commit after successful message processing.
- Graceful shutdown on SIGINT/SIGTERM.
- Proper consumer close handling.
- Error handling for Kafka connection failures.
- Error handling for malformed records.
- Clear logging with timestamps.
- No infinite tight retry loops.

Do not commit offsets for messages that have not been successfully processed.

Ensure a malformed message does not silently disappear.

Document how malformed messages are handled and how they can be inspected or retried.

Avoid accidental duplicate processing where possible. Explain the limitations of Kafka at-least-once processing.

## 5. Important Phase Boundary

This phase is ONLY for Kafka consumer implementation.

Do not:

- Create another producer.
- Create more than two project consumers.
- Create or modify PostgreSQL databases.
- Create or modify PostgreSQL tables.
- Install or configure Superset.
- Modify existing Kafka topics.
- Delete Kafka topics or existing weather project topics.
- Modify the existing OpenSky or Open-Meteo API integrations unnecessarily.
- Modify the previous REALTIMEWEATHER project.

PostgreSQL integration will be implemented separately in Phase 8.

For now, consumers should validate, process and log records. Structure the processing code so that a PostgreSQL persistence handler can be added cleanly in Phase 8 without rewriting the consumers.

## 6. Testing Requirements

Create:

- `tests/test_flight_consumer.py`
- `tests/test_weather_consumer.py`

Use mocked Kafka messages and mocked dependencies for unit tests.

Test at least:

Flight Consumer:
- Subscription to both required topics.
- Successful flight telemetry processing.
- Successful movement event processing.
- JSON deserialization.
- Missing and nullable fields.
- Invalid message handling.
- Offset commit behavior.
- Graceful shutdown.

Weather Consumer:
- Subscription to `weather_data`.
- Current observation processing.
- Hourly forecast processing.
- UTC timestamp handling.
- Missing weather fields.
- Invalid message handling.
- Offset commit behavior.
- Graceful shutdown.

Run the complete existing project test suite as well. Do not break the previous 48 passing tests.

## 7. Live Integration Verification

Create:

`tests/run_live_consumers.py`

This script must verify that the two consumers can connect to Kafka and read actual messages from the three existing project topics.

Requirements:

- Use temporary, unique test consumer group IDs for verification.
- Do not interfere with the normal consumer group offsets.
- Verify messages from `flight_data`.
- Verify messages from `flight_movements`.
- Verify messages from `weather_data`.
- Print message counts and representative sanitized records.
- Close all Kafka connections properly.
- Do not delete or modify any Kafka topics.

If no messages are available, explain how to start the producers and generate messages before retrying.

## 8. Documentation

Create:

`docs/kafka_consumers.md`

Document:

- Flight Consumer responsibilities.
- Weather Consumer responsibilities.
- Topic subscriptions.
- Consumer group IDs.
- Message validation.
- Offset management.
- Error handling.
- How to start each consumer.
- How to stop each consumer.
- How to run tests.
- How to run live integration verification.
- How Phase 8 will add PostgreSQL persistence.

Update README.md with the two consumer entry points and basic run instructions.

## 9. Final Verification Report

Create:

`phase7_report.md`

Include:

1. Files created and modified.
2. Flight Consumer functionality.
3. Weather Consumer functionality.
4. Kafka configuration.
5. Unit test results.
6. Full project test results.
7. Live integration results.
8. Confirmation that both consumers read the correct topics.
9. Confirmation that exactly two project consumers exist.
10. Confirmation that PostgreSQL and Superset remain untouched.
11. Any limitations or outstanding issues.

Do not claim success for tests or live verification that were not actually executed.

## 10. Strict Stop Condition

Complete Phase 7 only.

Do not begin Phase 8.

After implementation, testing and live verification, stop and wait for my review of `phase7_report.md`.
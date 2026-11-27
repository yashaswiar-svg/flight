# PHASE 6 – FLIGHT AND WEATHER KAFKA PRODUCERS

I have successfully completed Phases 1–5 of my MSc project:

**Real-Time Flight Movement and Weather Analytics System for Bengaluru (BLR)**

Current verified status:
- OpenSky API integration working.
- Open-Meteo API integration working.
- Kafka 4.3.1 running in KRaft mode.
- Three Kafka topics created and verified.
- All 31 existing project tests passed.

Now implement Phase 6: exactly TWO Python producers.

## 1. Mandatory architecture

OpenSky API
    ↓
Flight Producer
    ↓
flight_data
flight_movements

Open-Meteo API
    ↓
Weather Producer
    ↓
weather_data

Do not create additional producers.

## 2. Flight Producer

Create:

producers/flight_producer.py

Requirements:

1. Reuse the existing OpenSky authentication and API client modules.
2. Load configuration from `.env`.
3. Fetch aircraft observations for the configured BLR bounding box.
4. Normalize aircraft records.
5. Publish valid records to Kafka topic `flight_data`.
6. Use ICAO24 as the Kafka message key.
7. Include collection timestamp and source metadata.
8. Handle null or missing aircraft fields safely.
9. Use configurable polling intervals.
10. Handle API errors, Kafka errors and timeouts.
11. Implement graceful shutdown.
12. Log successful and failed publishing operations.

### Movement event detection

Publish derived movement events to `flight_movements`.

Implement conservative event detection using available aircraft observations, including:
- First observed aircraft within the configured airspace.
- Last observed aircraft before it disappears from observations.
- Observed on-ground state changes.
- Entry into and exit from configured geographic zones, if implemented.

Important:
- Clearly distinguish observed events from inferred events.
- Do not claim confirmed runway occupancy.
- Do not claim a confirmed landing or takeoff based only on a single state vector.
- Include event type, event timestamp, aircraft identifier, evidence and confidence.
- Avoid publishing duplicate movement events repeatedly.
- Handle application restarts without generating misleading duplicate transitions where possible.

Do not introduce an additional Kafka topic.

## 3. Weather Producer

Create:

producers/weather_producer.py

Requirements:

1. Reuse the existing Open-Meteo client.
2. Load configuration from `.env`.
3. Fetch current BLR airport weather.
4. Fetch the next 24-hour forecast.
5. Publish weather records to `weather_data`.
6. Include airport code, coordinates, collection timestamp and weather timestamp.
7. Use clear record types to distinguish current observations from hourly forecasts.
8. Use appropriate Kafka message keys.
9. Handle missing fields and invalid responses.
10. Handle Kafka failures and API timeouts.
11. Implement configurable polling intervals.
12. Implement graceful shutdown.

Avoid unnecessarily frequent API requests.

## 4. Kafka producer configuration

Use the existing Kafka broker:

`localhost:9092`

Topics:
- `flight_data`
- `flight_movements`
- `weather_data`

Configure:
- JSON serialization.
- Appropriate message keys.
- Reliable producer acknowledgements.
- Retries.
- Delivery error handling.
- Flush and close during shutdown.

Do not modify Kafka broker configuration or existing topic settings.

## 5. Configuration

Review `.env.example`.

Add only the necessary configuration variables, such as:

- FLIGHT_POLL_INTERVAL
- WEATHER_POLL_INTERVAL
- KAFKA_BOOTSTRAP_SERVERS

Use sensible defaults.

Never hardcode credentials.

Never print API secrets or tokens.

Do not display `.env` contents in the report.

## 6. Testing

Create separate test files:

- tests/test_flight_producer.py
- tests/test_weather_producer.py

Test:
- Record normalization.
- Correct topic selection.
- Kafka message keys.
- JSON serialization.
- Missing fields.
- API failures.
- Kafka publishing failures.
- Duplicate event prevention.
- Graceful shutdown.

Use mocked APIs and mocked Kafka producers for unit tests.

Do not depend on live external APIs for unit tests.

## 7. Live integration testing

Create suitable scripts under `tests/` to verify:

- Flight Producer connects to Kafka.
- Flight records reach `flight_data`.
- Derived movement events reach `flight_movements` when generated.
- Weather Producer connects to Kafka.
- Weather records reach `weather_data`.

Use a separate test consumer or Kafka CLI to verify actual messages.

Do not create permanent additional Kafka topics.

Do not create Python consumers as part of the project in this phase.

## 8. Important restrictions

- Exactly two Python producers.
- Do not create consumers yet.
- Do not modify existing OpenSky or Open-Meteo client behavior unnecessarily.
- Do not change Kafka topic configurations.
- Do not modify PostgreSQL.
- Do not start Superset.
- Do not modify my previous Weather project.
- Do not use SQLite or Pandas.
- Do not invent official airline schedules.
- Do not claim confirmed runway operations from inferred aircraft observations.

## 9. Final verification report

Provide:
1. Files created or modified.
2. Flight Producer functionality.
3. Weather Producer functionality.
4. Kafka publishing verification.
5. Number of unit tests passed.
6. Live integration test results.
7. Sample messages from all three topics.
8. Confirmation that exactly two producers exist.
9. Confirmation that no consumers were created.
10. Any outstanding issues.

Stop after Phase 6 and wait for my review.
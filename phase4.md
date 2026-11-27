# PHASE 4 – OPEN-METEO WEATHER API INTEGRATION

I have successfully completed Phase 3 of my MSc Data Science project:

**Real-Time Flight Movement and Weather Analytics System for Bengaluru (BLR)**

OpenSky OAuth2 authentication is working, and the live API successfully detected aircraft in the Bengaluru bounding box.

Now implement Phase 4: Open-Meteo Weather API integration.

## 1. Project architecture

Maintain the established architecture:

OpenSky API → Flight Producer → Kafka

Open-Meteo API → Weather Producer → Kafka

Kafka → Consumers → PostgreSQL → Apache Superset

The project must contain exactly:
- 2 Python producers: Flight Producer and Weather Producer.
- 2 Python consumers: Flight Consumer and Weather Consumer.
- 3 initial Kafka topics: flight_data, flight_movements, weather_data.
- 1 PostgreSQL database: flight_analytics_db.
- 2 Apache Superset dashboards.

Do not introduce SQLite, Power BI, additional producers, or additional consumers.

## 2. Open-Meteo API

Use the official Open-Meteo Forecast API:

https://api.open-meteo.com/v1/forecast

Use the existing configuration from `.env`:

- OPENMETEO_BASE_URL
- AIRPORT_CODE
- AIRPORT_LATITUDE
- AIRPORT_LONGITUDE

Bengaluru airport coordinates:
- Latitude: 13.1986
- Longitude: 77.7066

Do not hardcode configuration values when they already exist in `.env`.

Open-Meteo does not require an API key for standard forecast API access.

## 3. Required weather parameters

Collect the following current weather variables wherever available:

- Temperature (°C)
- Relative humidity (%)
- Apparent temperature (°C)
- Precipitation (mm)
- Rain (mm)
- Weather code
- Cloud cover (%)
- Wind speed (km/h)
- Wind direction (degrees)
- Wind gusts (km/h)
- Surface pressure (hPa)

Also collect hourly forecast data for the next 24 hours, including:
- Temperature
- Relative humidity
- Precipitation probability
- Precipitation
- Wind speed
- Wind direction
- Cloud cover

Use correct API parameter names and verify the actual response structure.

## 4. Files to implement

Create or update only the necessary files, such as:

- producers/openmeteo_client.py
- docs/openmeteo_api_documentation.md
- tests/test_openmeteo_client.py
- tests/run_live_openmeteo.py

Follow the existing project coding style and module structure.

## 5. Data quality and normalization

Implement:

- Timestamp normalization to UTC.
- Consistent field names.
- Numeric data validation.
- Missing-value handling.
- API response validation.
- Clear error messages.
- Logging without exposing secrets.
- A structured JSON output suitable for Kafka publishing later.

Include metadata:
- airport_code
- latitude
- longitude
- source
- collection_timestamp
- weather_timestamp

Do not invent missing weather values.

## 6. Error handling

Handle:
- Connection errors.
- Request timeouts.
- HTTP errors.
- Invalid JSON responses.
- Missing weather fields.
- Unexpected API response structures.

Use reasonable request timeouts and avoid excessive API calls.

## 7. Unit tests

Write tests covering:

- Successful API response.
- Current weather normalization.
- Hourly forecast normalization.
- Missing fields.
- Invalid response.
- HTTP errors.
- Timeout handling.
- Timestamp conversion.

Use mocked API responses for unit tests. Do not depend on internet access for unit tests.

## 8. Live integration test

Create:

`tests/run_live_openmeteo.py`

It should:
1. Load the existing `.env`.
2. Connect to Open-Meteo.
3. Fetch current weather for Bengaluru airport.
4. Fetch the next 24 hours of forecast data.
5. Validate the response.
6. Display a readable summary.
7. Save a sanitized sample JSON file to:

`data/sample/openmeteo_sample.json`

Do not start Kafka or modify PostgreSQL in this phase.

## 9. Documentation

Document:
- API endpoint.
- Parameters used.
- Data fields.
- Units.
- Response structure.
- Error handling.
- How to run unit tests.
- How to run the live integration test.

## 10. Important restrictions

- Do not modify the working OpenSky integration.
- Do not modify existing Kafka configuration or data.
- Do not modify the existing weather project or `weather_db`.
- Do not start Docker or Superset.
- Do not create Kafka topics yet.
- Do not create the Weather Producer's Kafka publishing loop yet.
- Do not use Pandas or SQLite.
- Do not proceed to Phase 5 automatically.

## 11. Verification and final report

Run:

`pytest tests/test_openmeteo_client.py -v`

Then run:

`python tests/run_live_openmeteo.py`

Report:
- Files created or modified.
- Number of unit tests passed.
- Live API connection status.
- Current weather values retrieved.
- Forecast records retrieved.
- Sample JSON file location.
- Any outstanding issues.

Stop after Phase 4 and wait for my review.
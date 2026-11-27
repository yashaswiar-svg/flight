# PHASE 10 – APACHE SUPERSET INSTALLATION AND TWO DASHBOARDS

Project: Real-Time Flight Movement and Weather Analytics System for Bengaluru (BLR)

Project directory: /mnt/d/FLIGHT

Phases 1–9 are completed and approved.

Implement Phase 10 only.

## 1. Main Objective

Install and configure Apache Superset, connect it to the existing PostgreSQL database, and develop exactly TWO separate interactive dashboards.

The dashboards must serve different audiences and have different layouts, visualizations and purposes.

IMPORTANT: Do not combine the two dashboards.

## 2. Initial Environment Inspection

Before installing anything, inspect:

- Existing Apache Superset installation or source clone.
- Existing Python versions.
- Existing Python virtual environments.
- PostgreSQL availability.
- Kafka availability.
- Available disk space.
- Existing port usage, especially 8088.
- Existing Superset configuration.
- Existing Docker installation and WSL integration.

An earlier Superset source clone may exist under:

/home/yashaswi_a_r/weather-dashboard/superset

Inspect it before deciding whether to reuse it.

Do not modify the previous REALTIMEWEATHER project.

Do not install Superset into the FLIGHT project's .venv.

Verify the currently supported Python version and installation requirements from official Apache Superset documentation.

Choose a compatible, isolated installation approach.

Consider available disk space before installing dependencies or downloading containers.

Do not perform unnecessary Docker downloads.

Preserve all existing project services and data.

## 3. Apache Superset Installation

Install and configure Apache Superset.

Requirements:

- Dedicated isolated Python environment or suitable deployment environment.
- Secure Superset configuration.
- Superset metadata database configured appropriately.
- Initial administrator account.
- Secret key configured securely.
- Web server accessible at localhost:8088.
- Persistent configuration and metadata.
- Reliable startup and shutdown instructions.

Do not use the FLIGHT PostgreSQL database as Superset's metadata database.

The project's flight_analytics_db must remain the analytical data source.

Never store passwords or secret keys in Git.

Create a secure configuration example without actual secrets.

## 4. PostgreSQL Connection

Connect Superset to:

Database: flight_analytics_db

Host: localhost
Port: 5432

Use the existing PostgreSQL database.

Use a suitable read-only analytical database account if possible.

Do not modify or delete existing records.

Verify that Superset can access all five tables and six existing analytical views.

Existing tables:

1. flight_records
2. flight_movements
3. weather_current
4. weather_forecasts
5. ingestion_errors

Existing analytical views:

1. view_public_live_flights
2. view_public_current_weather
3. view_public_forecast
4. view_operations_flight_movements
5. view_operations_weather_impact
6. view_operations_data_quality

Use the existing views wherever appropriate.

Do not unnecessarily recreate existing views.

## 5. Dashboard A – BLR Public Flight Information Dashboard

Create a separate dashboard named:

BLR Public Flight Information Dashboard

Target audience:
General public and passengers.

Purpose:
Present understandable information about aircraft activity around Bengaluru airport and current weather conditions.

Suggested layout:

### Section 1 – Key Information Cards

- Currently observed aircraft count.
- Observed movement events.
- Current temperature.
- Current wind speed.

### Section 2 – Live Aircraft Information

- Aircraft identification and callsign table.
- Aircraft altitude.
- Aircraft speed.
- Aircraft direction.
- Aircraft position where available.

### Section 3 – Flight Activity

- Aircraft activity over time.
- Observed movement event distribution.
- Aircraft altitude distribution.

### Section 4 – Weather Information

- Current temperature.
- Humidity.
- Wind speed and direction.
- 24-hour temperature forecast.
- Precipitation forecast.

### Section 5 – Information and Limitations

Clearly explain:

- Flight information is based on observed OpenSky aircraft telemetry.
- First observed aircraft detection is not necessarily an official arrival.
- Derived movement events are not confirmed airline schedule records.
- This dashboard does not establish confirmed runway occupancy.

Make the dashboard attractive, clean, professional and easy for non-technical users to understand.

Use appropriate titles, labels, units, tooltips and filters.

## 6. Dashboard B – BLR Flight Operations Analytics Dashboard

Create another independent dashboard named:

BLR Flight Operations Analytics Dashboard

Target audience:
Airport operations and flight-control teams.

Purpose:
Provide deeper analytical insight into aircraft movement patterns, flight activity and meteorological conditions.

Suggested layout:

### Section 1 – Operational KPIs

- Total aircraft observations.
- Distinct aircraft identifiers.
- Total observed movement events.
- Current weather conditions.
- Ingestion error count.

### Section 2 – Aircraft Movement Analysis

- Movement events over time.
- Event-type distribution.
- Aircraft activity by time.
- Aircraft altitude distribution.
- Aircraft speed distribution.

### Section 3 – Geographic Analysis

- Aircraft geographic distribution using latitude and longitude.
- A map visualization if the available data and chart type support it.
- Appropriate Bengaluru airport geographic context.

Do not fabricate positions or airport movement paths.

### Section 4 – Weather Analytics

- Temperature trends.
- Wind speed and direction.
- Humidity trends.
- Forecast conditions.
- Weather and aircraft activity comparisons where supported by actual data.

Do not claim causal weather impact without supporting analysis.

### Section 5 – Data Quality Monitoring

- Ingestion errors.
- Records received.
- Missing or null field indicators where available.
- Recent data timestamps.
- Data freshness.

Use operational terminology and detailed filters.

## 7. Dashboard Design Requirements

Both dashboards must:

- Be separate Superset dashboards.
- Have distinct layouts.
- Have different audiences.
- Use suitable charts and KPI cards.
- Have clear chart titles.
- Display appropriate measurement units.
- Use consistent professional styling.
- Have meaningful filters.
- Avoid empty or misleading visualizations.
- Use actual PostgreSQL data.

Do not create duplicate copies of the same dashboard.

Do not create a Power BI dashboard.

Do not use mock data to make charts appear populated.

If a chart cannot be supported by existing data, document the limitation instead of inventing values.

## 8. Data Refresh

Configure appropriate refresh behavior.

The public dashboard should refresh frequently enough to reflect the streaming data.

The operations dashboard should support appropriate refresh and time filtering.

Do not overload PostgreSQL with excessive queries.

Verify that refreshed charts reflect newly ingested records.

## 9. Dashboard Validation

Test both dashboards independently.

Verify:

- Every chart loads successfully.
- Every chart uses the intended table or view.
- No database connection errors.
- No SQL errors.
- No misleading empty charts.
- Filters work.
- Refresh works.
- Both dashboards remain separate.
- Dashboard names are correct.

Verify data freshness against PostgreSQL.

Capture screenshots of both completed dashboards for documentation.

## 10. Persistence and Restart Verification

The dashboard must remain available after closing the terminal or restarting WSL, provided the required services are started again.

Document:

- How to start PostgreSQL.
- How to start Kafka.
- How to start the Phase 9 pipeline.
- How to start Superset.
- How to access Superset at localhost:8088.
- How to stop Superset safely.
- How to restart everything after shutting down the laptop.

Ensure Superset metadata and dashboard definitions persist.

Do not rely on an unsaved browser session.

## 11. Documentation

Create:

docs/superset_setup.md

Document:

- Installation method.
- Environment details.
- Superset configuration.
- Metadata database.
- PostgreSQL analytical connection.
- Dataset registration.
- Chart creation.
- Dashboard creation.
- Refresh configuration.
- Startup and shutdown instructions.
- Troubleshooting.

Update README.md with the Superset instructions.

## 12. Final Phase 10 Report

Create:

phase10_report.md

Include:

1. Installation approach.
2. Superset version.
3. Python version and environment.
4. PostgreSQL connection verification.
5. Registered datasets.
6. Dashboard A details.
7. Dashboard B details.
8. Charts and KPIs in each dashboard.
9. Refresh configuration.
10. Screenshot locations.
11. Restart verification.
12. Problems encountered and solutions.
13. Final confirmation that exactly TWO dashboards were created.

## 13. Strict Stop Condition

Complete Phase 10 only.

Do not begin final submission preparation or Phase 11.

Do not modify the previous weather project.

Do not modify or delete existing Kafka topics or PostgreSQL databases.

Stop after both dashboards are created, tested and documented.

Wait for my review of phase10_report.md before proceeding to Phase 11.
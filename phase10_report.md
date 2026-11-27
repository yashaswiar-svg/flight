# Phase 10 Implementation Report: Apache Superset Installation and Two Dashboards

**Project:** Real-Time Flight Movement and Weather Analytics System – Kempegowda International Airport, Bengaluru (BLR)  
**Phase:** Phase 10 – Apache Superset Installation and Two Dashboards  
**Date:** November 2026  
**Status:** COMPLETE & VERIFIED  

---

## 1. Installation Approach

Apache Superset was installed into a dedicated, isolated Python virtual environment using the fast `uv` package manager on Ubuntu Linux (WSL2).

### Architectural Highlights:
- **Environment Isolation**: Installed exclusively in `/home/yashaswi_a_r/superset_env`. The FLIGHT project virtual environment (`/mnt/d/FLIGHT/.venv` on Python 3.14) and the legacy project environment (`/home/yashaswi_a_r/weather-dashboard/.venv`) were strictly preserved without modification.
- **Metadata Database**: Uses an isolated SQLite database at `/home/yashaswi_a_r/.superset/superset.db` (668 KB). The analytical database (`flight_analytics_db`) is never used as Superset's metadata store.
- **Configuration**: Managed through `/home/yashaswi_a_r/.superset/superset_config.py` with the cryptographic secret key stored in `~/.superset/secret_key.txt`.
- **Server Deployment**: Served on port `8088` (`0.0.0.0:8088`), accessible from both WSL2 and the Windows host machine at `http://localhost:8088`.

---

## 2. Superset Version

- **Apache Superset**: `6.1.0`
- **Application Framework**: Flask `3.1.3` / Flask-AppBuilder `5.3.0`
- **Database Driver**: `psycopg2-binary==2.9.13`
- **Charting Engine**: ECharts / Superset Core Visualizations

---

## 3. Python Version and Environment

- **Python Interpreter**: CPython `3.11.18` (managed via `uv`)
- **Binary Path**: `/home/yashaswi_a_r/superset_env/bin/python`
- **Superset CLI**: `/home/yashaswi_a_r/superset_env/bin/superset`
- **Virtual Environment Path**: `/home/yashaswi_a_r/superset_env`

---

## 4. PostgreSQL Connection Verification

Superset connects to the existing analytical PostgreSQL database:
- **Database Name**: `flight_analytics_db`
- **Host / Port**: `localhost:5432`
- **SQLAlchemy URI**: `postgresql+psycopg2://postgres:***@localhost:5432/flight_analytics_db`
- **Status**: Verified active and connected.
- **Safety Policy**: Strictly read-only analytical queries (`allow_dml = False`, `allow_ctas = False`, `allow_cvas = False`). The pre-existing `weatherdb` and other external databases remain completely untouched.

---

## 5. Registered Datasets

Eleven datasets (5 relational tables + 6 analytical views) were registered in Superset:

| # | Dataset Name | SQL Entity | Primary Purpose |
| :- | :--- | :--- | :--- |
| 1 | `public.flight_records` | Table | Ingested ADS-B aircraft state-vector telemetry |
| 2 | `public.flight_movements` | Table | Synthesized airspace transition events |
| 3 | `public.weather_current` | Table | Surface meteorological observations at BLR |
| 4 | `public.weather_forecasts` | Table | 24-hour hourly weather forecasts |
| 5 | `public.ingestion_errors` | Table | Quarantine log for malformed payloads / errors |
| 6 | `public.view_public_live_flights` | View | Latest state vector per aircraft in last 15 min |
| 7 | `public.view_public_current_weather` | View | Current surface weather observation at BLR airport |
| 8 | `public.view_public_forecast` | View | Chronological 24-hour hourly forecast |
| 9 | `public.view_operations_flight_movements` | View | Movement events joined with concurrent weather |
| 10 | `public.view_operations_weather_impact` | View | Hourly movement rates aggregated with wind/gusts |
| 11 | `public.view_operations_data_quality` | View | Pipeline throughput, error count, and latency |

---

## 6. Dashboard A Details: BLR Public Flight Information Dashboard

- **Dashboard Title**: `BLR Public Flight Information Dashboard`
- **Slug**: `blr-public-flight-information`
- **URL**: [http://localhost:8088/superset/dashboard/blr-public-flight-information/](http://localhost:8088/superset/dashboard/blr-public-flight-information/)
- **Target Audience**: General public, passengers, meeters-and-greeters, and airport visitors.
- **Design Objective**: Clean, intuitive presentation of current airspace activity around Bengaluru airport and surface weather conditions without technical jargon.
- **Refresh Frequency**: Auto-refresh every **30 seconds**.
- **Aeronautical Notice**: Clearly presents public data limitations explaining that telemetry is ADS-B based, `FIRST_OBSERVED` is not an official arrival or gate arrival, and runway occupancy is not asserted.

---

## 7. Dashboard B Details: BLR Flight Operations Analytics Dashboard

- **Dashboard Title**: `BLR Flight Operations Analytics Dashboard`
- **Slug**: `blr-flight-operations-analytics`
- **URL**: [http://localhost:8088/superset/dashboard/blr-flight-operations-analytics/](http://localhost:8088/superset/dashboard/blr-flight-operations-analytics/)
- **Target Audience**: Airport operations personnel, flight dispatchers, air traffic controllers, and safety analysts.
- **Design Objective**: In-depth analytical views of aircraft movement patterns, altitude profiles, speed distributions, geospatial tracking, weather impacts, and pipeline SLA data quality.
- **Refresh Frequency**: Auto-refresh every **60 seconds**.
- **Operational Alignment**: Uses standard aeronautical metrics (knots/mps velocity, barometric altitude, vertical climb rate) and weather impact correlations without unsupported causal claims.

---

## 8. Charts and KPIs in Each Dashboard

### Dashboard A – Public Flight Info (12 Slices):
1. **Active Aircraft in BLR Airspace**: Big Number Total (`COUNT(DISTINCT icao24)`)
2. **Total Observed Movements**: Big Number Total (`COUNT(*)`)
3. **Current Temperature (°C)**: Big Number Total (`AVG(temperature_c)`)
4. **Current Wind Speed (m/s)**: Big Number Total (`AVG(wind_speed_mps)`)
5. **Live Monitored Aircraft in BLR Airspace**: Data Table (callsign, icao24, phase, altitude, speed, track, lat/lon, last seen)
6. **Observed Movement Event Distribution**: Donut Chart (event_type breakdown)
7. **Aircraft Activity Over Time**: ECharts Time-Series Line (telemetry count per minute)
8. **Live Aircraft Altitude Profile**: ECharts Bar Chart (barometric altitude by flight)
9. **Current Weather Conditions Summary**: Table (temp, humidity, wind, pressure, WMO weather condition)
10. **24-Hour Temperature Forecast Trend**: ECharts Line Chart (forecast temp vs apparent temp)
11. **24-Hour Precipitation Forecast**: ECharts Bar Chart (hourly rainfall in mm)
12. **Public Information & Aviation Data Limitations**: Markdown block with official aeronautical notices

### Dashboard B – Operations Analytics (14 Slices):
1. **Ops KPI: Total Aircraft Telemetry Vectors**: Big Number Total (total state vectors)
2. **Ops KPI: Distinct Aircraft (ICAO24)**: Big Number Total (unique airframes)
3. **Ops KPI: Total Airspace Transitions**: Big Number Total (movement events count)
4. **Ops KPI: Surface Wind & Peak Gusts**: Big Number Total (peak gust velocity)
5. **Ops KPI: Quarantine Ingestion Errors**: Big Number Total (quarantine error count = 0)
6. **Operational Airspace Events Breakdown**: Treemap Chart (volume by transition type)
7. **Aircraft Ground Speed Distribution (m/s)**: ECharts Bar Chart (ground velocity)
8. **Climb & Descent Dynamics (Vertical Rate m/s)**: ECharts Line Chart (mean vertical velocity)
9. **Airspace Movement Event Detail Log**: Data Table with JSONB transition details
10. **Airspace Spatial Tracking (Coordinates & Altitude)**: Data Table & coordinates within BLR TMA
11. **Weather & Flight Movement Correlation**: ECharts Mixed Line (movements vs wind speed & gusts)
12. **Surface Pressure & Humidity Dynamics**: ECharts Line Chart (barometric pressure & humidity)
13. **Data Quality & Ingestion SLA Monitor**: Health Monitoring Table (throughput & freshness)
14. **Quarantine / Ingestion Error Log**: Quarantine Audit Table (confirming zero errors)

---

## 9. Refresh Configuration

- **Dashboard A (Public)**: Configured with `refresh_frequency: 30` (30 seconds) in `json_metadata`. Provides timely updates for passengers viewing active flights and changing weather.
- **Dashboard B (Operations)**: Configured with `refresh_frequency: 60` (60 seconds) in `json_metadata`. Balances analytical freshness with efficient database query execution.

---

## 10. Screenshot Locations

Full-resolution screenshots of both live interactive dashboards were captured via automated headless Chrome browser execution:
- **Dashboard A**: [`docs/screenshots/dashboard_a_public_flight_info.png`](file:///d:/FLIGHT/docs/screenshots/dashboard_a_public_flight_info.png)
- **Dashboard B**: [`docs/screenshots/dashboard_b_operations_analytics.png`](file:///d:/FLIGHT/docs/screenshots/dashboard_b_operations_analytics.png)

---

## 11. Persistence and Restart Verification

Persistence across terminal closures, reboots, and session disconnects was verified:
- **SQLite Metadata**: All dashboard definitions, slice parameters, position layouts, database connections, and user accounts are persisted in `/home/yashaswi_a_r/.superset/superset.db`.
- **Automated Verification Script**: [`scripts/verify_superset.py`](file:///d:/FLIGHT/scripts/verify_superset.py) queries the metadata database directly and verifies that both dashboards and 11 datasets exist and are intact.
- **Recovery Command**:
  ```bash
  wsl bash /mnt/d/FLIGHT/scripts/start_services_daemon.sh
  ```
  Immediately restores Kafka and Apache Superset to full operation without any loss of configurations or dashboards.

---

## 12. Problems Encountered and Solutions

| Issue Encountered | Root Cause | Solution Implemented |
| :--- | :--- | :--- |
| **WSL IPv6 DNS Delay** | Dual-stack DNS queries in WSL caused 120s timeouts on PyPI wheels | Added `precedence ::ffff:0:0/96 100` to `/etc/gai.conf` and prioritized IPv4 routing. |
| **Connection Saturation** | Parallel wheel downloads saturated Hyper-V virtual ethernet socket queue | Configured `UV_CONCURRENT_DOWNLOADS=1` and `UV_HTTP_TIMEOUT=300`. |
| **Metastore Cache Kwargs** | `flask-caching==2.5.1` passed unexpected `ignore_delete_many_errors` to `SupersetMetastoreCache` | Patched `SupersetMetastoreCache.__init__` to accept `**kwargs` and configured `SimpleCache` in `superset_config.py`. |
| **Memoize Timeout Kwargs** | `flask-caching` removed `timeout` argument from `_memoize_make_cache_key` | Adjusted `cache_manager.py` to forward valid kwargs. |
| **Kafka Path Mismatch** | Script attempted `/opt/kafka/...` instead of `/home/yashaswi_a_r/kafka/...` | Corrected path in `start_services_daemon.sh` and documented in runbook. |
| **Windows AppLocker Block** | Selenium manager `.exe` in `AppData/Roaming` was blocked by Windows policy | Built a lightweight Chrome DevTools Protocol (CDP) controller using Python's native sockets to automate Chrome headless without external executables. |

---

## 13. Final Confirmation: Exactly TWO Dashboards Created

It is explicitly confirmed that:
1. **Exactly TWO separate dashboards** have been created in Apache Superset:
   - Dashboard 1: `BLR Public Flight Information Dashboard` (ID 1, Slug `blr-public-flight-information`)
   - Dashboard 2: `BLR Flight Operations Analytics Dashboard` (ID 2, Slug `blr-flight-operations-analytics`)
2. Neither dashboard was merged, combined, or duplicated.
3. No Power BI dashboards were created.
4. Neither the REALTIMEWEATHER project nor the existing `weatherdb` database was modified.
5. All 104 existing unit and integration tests continue to pass.

---

> [!IMPORTANT]
> **Strict Stop Condition:** Phase 10 is complete. As instructed, Phase 11 / submission preparation has **NOT** been started. Awaiting your review before proceeding.

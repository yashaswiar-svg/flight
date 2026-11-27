# PHASE 5 – KAFKA INFRASTRUCTURE SETUP

I have successfully completed:

- Phase 1: Environment inspection.
- Phase 2: Project structure and Python environment.
- Phase 3: OpenSky API integration.
- Phase 4: Open-Meteo API integration.
- OpenSky safety verification.

All 26 project unit tests previously passed, and the OpenSky-specific verification passed all 16 tests.

Now implement Phase 5 of my MSc project:

**Real-Time Flight Movement and Weather Analytics System for Bengaluru (BLR)**

## 1. Existing Kafka environment

My existing environment:

- OS: WSL Ubuntu.
- Kafka version: 4.3.1.
- Java: OpenJDK 21.
- Kafka installation: `/home/yashaswi_a_r/kafka`.
- Kafka mode: KRaft.
- Existing Kafka data directory: `/home/yashaswi_a_r/kafka-data`.
- Project directory: `/mnt/d/FLIGHT`.

Use the existing Kafka installation. Do not download or reinstall Kafka.

## 2. Mandatory safety checks

Before making changes:

1. Inspect Kafka configuration.
2. Identify the active KRaft configuration file.
3. Identify the configured Kafka storage directory.
4. Check whether Kafka is already running.
5. Check whether port 9092 is occupied.
6. List existing Kafka topics.
7. Identify existing project topics belonging to my previous Weather project.

My previous project must remain unaffected.

NEVER:
- Run kafka-storage.sh format.
- Delete Kafka log directories.
- Delete existing topics.
- Reset Kafka cluster IDs.
- Reinstall Kafka.
- Modify previous Weather project topics.
- Modify existing PostgreSQL databases.

If Kafka configuration requires a change, explain the reason and request approval before modifying it.

## 3. Kafka topics required

Create exactly these three new project topics if they do not already exist:

1. `flight_data`
2. `flight_movements`
3. `weather_data`

Use sensible initial topic configurations:

- Partitions: 3.
- Replication factor: 1 (single-broker development environment).
- Retention: 7 days.

Explain the purpose of each topic.

Do not delete or overwrite any existing topic.

If any required topic already exists, inspect and reuse it rather than deleting or recreating it.

## 4. Kafka connectivity verification

Verify:

- Kafka broker starts successfully.
- Bootstrap server `localhost:9092` is reachable from WSL.
- Kafka metadata can be retrieved.
- All three required topics exist.
- Topic configurations are correct.
- Existing topics remain intact.

Use the Kafka command-line tools from the existing installation.

## 5. Project configuration

Review the existing `.env.example` and ensure it contains the required topic names and Kafka bootstrap configuration.

Do not expose or print the contents of `.env`.

Do not modify OpenSky or Open-Meteo API implementations.

## 6. Documentation

Create:

`docs/kafka_infrastructure.md`

Document:

- Kafka installation details.
- KRaft mode.
- Broker configuration.
- Topic names.
- Topic purposes.
- Partitions.
- Replication factor.
- Retention settings.
- Commands to start and stop Kafka.
- Commands to list and inspect topics.
- How to verify Kafka connectivity.

## 7. Testing

Perform non-destructive tests:

- Broker connectivity test.
- Topic listing test.
- Topic description test.
- Topic configuration verification.
- Existing topic preservation check.

Do not implement producers or consumers in this phase.

## 8. Final report

Provide:

1. Kafka broker status.
2. Kafka configuration used.
3. Storage directory.
4. Existing topics found before changes.
5. Three required project topics and their configurations.
6. Verification results.
7. Files created or modified.
8. Confirmation that previous Weather project data was preserved.
9. Any unresolved issues.

Stop after Phase 5.

Do not proceed to Phase 6 automatically. Wait for my review.
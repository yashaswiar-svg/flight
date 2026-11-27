"""Real-Time Streaming Pipeline Supervisor and Orchestrator.

Manages the lifecycle of all four pipeline processes:
1. Flight Producer  (OpenSky API -> Kafka: flight_data, flight_movements)
2. Weather Producer (Open-Meteo API -> Kafka: weather_data)
3. Flight Consumer  (Kafka -> PostgreSQL: flight_records, flight_movements)
4. Weather Consumer (Kafka -> PostgreSQL: weather_current, weather_forecasts)

Features pre-flight infrastructure verification, health monitoring, console metrics,
and coordinated graceful termination.
"""

import argparse
from datetime import datetime, timezone
import json
import logging
import os
import signal
import subprocess
import sys
import time
from typing import Dict, List, Optional
from dotenv import load_dotenv
from kafka import KafkaAdminClient
from kafka.errors import KafkaError

# Ensure project root is on sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from database.connection import DatabaseConnection
from database.schema import DatabaseSchema
from utils.logging_config import setup_component_logger

REQUIRED_TOPICS = ["flight_data", "flight_movements", "weather_data"]
REQUIRED_TABLES = [
    "flight_records",
    "flight_movements",
    "weather_current",
    "weather_forecasts",
    "ingestion_errors",
]


class PipelineOrchestrator:
    """Orchestrates and monitors the real-time flight and weather analytics pipeline."""

    def __init__(self, check_interval: float = 10.0) -> None:
        """Initialize orchestrator with environment configuration."""
        load_dotenv()
        self.logger = setup_component_logger("pipeline_orchestrator", "pipeline.log")
        self.check_interval = check_interval
        self.bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092").strip()

        self.db_conn = DatabaseConnection()
        self.schema_mgr = DatabaseSchema(db_conn=self.db_conn)

        self.processes: Dict[str, subprocess.Popen] = {}
        self.running: bool = False
        self.python_bin = sys.executable

    # --------------------------------------------------------------------------
    # Pre-Flight Verifications
    # --------------------------------------------------------------------------

    def check_kafka_connectivity(self) -> bool:
        """Verify Kafka broker is reachable and required topics exist."""
        self.logger.info("Checking Apache Kafka connectivity at %s...", self.bootstrap_servers)
        try:
            admin = KafkaAdminClient(
                bootstrap_servers=self.bootstrap_servers,
                request_timeout_ms=5000,
                client_id="pipeline-preflight-check",
            )
            existing_topics = set(admin.list_topics())
            admin.close()

            missing_topics = [t for t in REQUIRED_TOPICS if t not in existing_topics]
            if missing_topics:
                self.logger.error("Kafka connected, but required topics missing: %s", missing_topics)
                return False

            self.logger.info("Kafka verified: broker active, all topics present %s", REQUIRED_TOPICS)
            return True
        except Exception as exc:
            self.logger.error("Failed to connect to Kafka broker at %s: %s", self.bootstrap_servers, exc)
            return False

    def check_postgres_connectivity(self) -> bool:
        """Verify PostgreSQL connectivity and validate table presence."""
        self.logger.info(
            "Checking PostgreSQL connectivity to database '%s' at %s:%s...",
            self.db_conn.config.dbname,
            self.db_conn.config.host,
            self.db_conn.config.port,
        )
        try:
            # Verify tables
            table_status = self.schema_mgr.verify_tables()
            missing_tables = [tbl for tbl, exists in table_status.items() if not exists]
            if missing_tables:
                self.logger.warning("Applying schema migration for missing tables: %s", missing_tables)
                self.schema_mgr.apply_schema()
                table_status = self.schema_mgr.verify_tables()
                still_missing = [tbl for tbl, exists in table_status.items() if not exists]
                if still_missing:
                    self.logger.error("Failed to provision required PostgreSQL tables: %s", still_missing)
                    return False

            self.logger.info("PostgreSQL verified: database reachable, all tables exist %s", REQUIRED_TABLES)
            return True
        except Exception as exc:
            self.logger.error("Failed to connect to PostgreSQL database: %s", exc)
            return False

    def run_preflight_checks(self) -> bool:
        """Execute all infrastructure pre-flight checks."""
        self.logger.info("=" * 70)
        self.logger.info("EXECUTING PIPELINE PRE-FLIGHT VERIFICATIONS")
        self.logger.info("=" * 70)

        kafka_ok = self.check_kafka_connectivity()
        postgres_ok = self.check_postgres_connectivity()

        if kafka_ok and postgres_ok:
            self.logger.info("Pre-flight checks PASSED: Infrastructure is healthy and ready.")
            return True
        else:
            self.logger.error("Pre-flight checks FAILED: Ensure Kafka and PostgreSQL are active.")
            return False

    # --------------------------------------------------------------------------
    # Process Lifecycle Management
    # --------------------------------------------------------------------------

    def start_process(self, name: str, script_path: str) -> bool:
        """Spawn a child pipeline process."""
        if not os.path.exists(script_path):
            self.logger.error("Runner script does not exist: %s", script_path)
            return False

        self.logger.info("Spawning process [%s]: %s %s", name, self.python_bin, script_path)
        try:
            proc = subprocess.Popen(
                [self.python_bin, script_path],
                cwd=os.path.abspath(os.path.dirname(__file__)),
                stdout=None,  # Inherit stdout/stderr for unified logging
                stderr=None,
            )
            self.processes[name] = proc
            self.logger.info("Process [%s] started successfully with PID %d", name, proc.pid)
            return True
        except Exception as exc:
            self.logger.error("Failed to start process [%s]: %s", name, exc)
            return False

    def start_pipeline(self) -> bool:
        """Start all four pipeline workers in appropriate order (consumers first, then producers)."""
        base_dir = os.path.abspath(os.path.dirname(__file__))

        workers = [
            ("flight_consumer", os.path.join(base_dir, "run_flight_consumer.py")),
            ("weather_consumer", os.path.join(base_dir, "run_weather_consumer.py")),
            ("flight_producer", os.path.join(base_dir, "run_flight_producer.py")),
            ("weather_producer", os.path.join(base_dir, "run_weather_producer.py")),
        ]

        self.logger.info("Starting complete real-time data streaming pipeline...")
        for name, script in workers:
            if not self.start_process(name, script):
                self.logger.error("Pipeline startup aborted due to failure in [%s]", name)
                self.stop_pipeline()
                return False
            time.sleep(1.0)  # Stagger process starts cleanly

        self.logger.info("All 4 pipeline processes active and running.")
        return True

    def check_process_health(self) -> Dict[str, Optional[int]]:
        """Check status of all managed child processes. Returns {name: returncode}."""
        status = {}
        for name, proc in list(self.processes.items()):
            code = proc.poll()
            status[name] = code
            if code is not None:
                self.logger.warning("Process [%s] terminated unexpectedly with exit code %d", name, code)
        return status

    def print_pipeline_status(self) -> None:
        """Print current process statuses and database row counts to console."""
        print("\n" + "=" * 78)
        print(f"PIPELINE STATUS REPORT — {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}")
        print("=" * 78)

        print("Worker Processes:")
        for name, proc in self.processes.items():
            code = proc.poll()
            if code is None:
                state = f"RUNNING (PID: {proc.pid})"
            else:
                state = f"STOPPED (Exit code: {code})"
            print(f"  • {name:20s}: {state}")

        print("\nDatabase Metrics (flight_analytics_db):")
        try:
            counts = self.schema_mgr.get_table_counts()
            for tbl, count in counts.items():
                print(f"  • {tbl:20s}: {count:6d} rows")
        except Exception as exc:
            print(f"  [Error querying database counts: {exc}]")
        print("=" * 78 + "\n")

    def run(self, max_duration: Optional[float] = None) -> None:
        """Main supervisor loop with health monitoring and optional duration cutoff."""
        if not self.run_preflight_checks():
            sys.exit(1)

        self._setup_signal_handlers()

        if not self.start_pipeline():
            sys.exit(1)

        self.running = True
        start_time = time.time()
        self.logger.info("Entering pipeline monitoring loop (interval: %.1fs)...", self.check_interval)

        try:
            while self.running:
                time.sleep(self.check_interval)
                self.check_process_health()
                self.print_pipeline_status()

                # Check if all processes have died
                all_dead = all(proc.poll() is not None for proc in self.processes.values())
                if all_dead:
                    self.logger.warning("All pipeline child processes have terminated. Stopping supervisor.")
                    break

                if max_duration is not None and (time.time() - start_time) >= max_duration:
                    self.logger.info("Specified runtime duration (%.1fs) elapsed. Initiating shutdown.", max_duration)
                    break

        except KeyboardInterrupt:
            self.logger.info("KeyboardInterrupt caught by supervisor.")
        finally:
            self.stop_pipeline()

    def _setup_signal_handlers(self) -> None:
        """Register graceful shutdown handlers for SIGINT and SIGTERM."""
        def _handler(sig: int, frame: Any) -> None:
            self.logger.info("Supervisor signal (%s) received. Shutting down pipeline...", sig)
            self.running = False

        try:
            signal.signal(signal.SIGINT, _handler)
            signal.signal(signal.SIGTERM, _handler)
        except (ValueError, AttributeError):
            pass

    def stop_pipeline(self) -> None:
        """Terminate all child processes gracefully with SIGTERM/SIGINT, fallback to SIGKILL."""
        self.running = False
        self.logger.info("Terminating all pipeline child processes...")

        # 1. Send SIGTERM / SIGINT
        for name, proc in self.processes.items():
            if proc.poll() is None:
                self.logger.info("Sending SIGTERM to [%s] (PID %d)...", name, proc.pid)
                try:
                    proc.terminate()
                except Exception as exc:
                    self.logger.warning("Error terminating [%s]: %s", name, exc)

        # 2. Wait up to 5 seconds for clean exit
        deadline = time.time() + 5.0
        for name, proc in self.processes.items():
            remaining = max(0.1, deadline - time.time())
            try:
                proc.wait(timeout=remaining)
                self.logger.info("Process [%s] stopped cleanly.", name)
            except subprocess.TimeoutExpired:
                self.logger.warning("Process [%s] did not terminate in time. Sending SIGKILL...", name)
                try:
                    proc.kill()
                    proc.wait(timeout=2.0)
                except Exception as exc:
                    self.logger.error("Failed to kill process [%s]: %s", name, exc)

        self.logger.info("All pipeline child processes terminated. Pipeline supervisor stopped.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Real-Time Flight & Weather Streaming Pipeline Orchestrator")
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Run pre-flight checks and exit without starting processes",
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=None,
        help="Run pipeline for specified seconds then cleanly shut down",
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=10.0,
        help="Monitoring status check interval in seconds (default: 10.0)",
    )

    args = parser.parse_args()
    orchestrator = PipelineOrchestrator(check_interval=args.interval)

    if args.check_only:
        ok = orchestrator.run_preflight_checks()
        sys.exit(0 if ok else 1)

    orchestrator.run(max_duration=args.duration)


if __name__ == "__main__":
    main()

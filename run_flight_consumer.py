"""Flight Consumer Process Runner.

Entry point to execute the continuous flight Kafka consumer with PostgreSQL
persistence, rotating file logging to `logs/flight_consumer.log`, and stdout streaming.
"""

import os
import sys

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from consumers.flight_consumer import FlightConsumer
from utils.logging_config import setup_component_logger


def main() -> None:
    logger = setup_component_logger("flight_consumer", "flight_consumer.log")
    logger.info("Initializing and starting FlightConsumer process...")
    try:
        consumer = FlightConsumer()
        consumer.run(commit_on_malformed=True)
    except Exception as exc:
        logger.error("FlightConsumer process encountered fatal exception: %s", exc, exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

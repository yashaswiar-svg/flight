"""Flight Producer Process Runner.

Entry point to execute the continuous OpenSky Network flight state-vector producer
with rotating file logging to `logs/flight_producer.log` and stdout streaming.
"""

import os
import sys

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from producers.flight_producer import FlightProducer
from utils.logging_config import setup_component_logger


def main() -> None:
    logger = setup_component_logger("flight_producer", "flight_producer.log")
    logger.info("Initializing and starting FlightProducer process...")
    try:
        producer = FlightProducer()
        producer.run()
    except Exception as exc:
        logger.error("FlightProducer process encountered fatal exception: %s", exc, exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

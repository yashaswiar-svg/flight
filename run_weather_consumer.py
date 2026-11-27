"""Weather Consumer Process Runner.

Entry point to execute the continuous weather Kafka consumer with PostgreSQL
persistence, rotating file logging to `logs/weather_consumer.log`, and stdout streaming.
"""

import os
import sys

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from consumers.weather_consumer import WeatherConsumer
from utils.logging_config import setup_component_logger


def main() -> None:
    logger = setup_component_logger("weather_consumer", "weather_consumer.log")
    logger.info("Initializing and starting WeatherConsumer process...")
    try:
        consumer = WeatherConsumer()
        consumer.run(commit_on_malformed=True)
    except Exception as exc:
        logger.error("WeatherConsumer process encountered fatal exception: %s", exc, exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

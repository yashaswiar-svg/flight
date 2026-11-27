"""Weather Producer Process Runner.

Entry point to execute the continuous Open-Meteo meteorological producer
with rotating file logging to `logs/weather_producer.log` and stdout streaming.
"""

import os
import sys

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from producers.weather_producer import WeatherProducer
from utils.logging_config import setup_component_logger


def main() -> None:
    logger = setup_component_logger("weather_producer", "weather_producer.log")
    logger.info("Initializing and starting WeatherProducer process...")
    try:
        producer = WeatherProducer()
        producer.run()
    except Exception as exc:
        logger.error("WeatherProducer process encountered fatal exception: %s", exc, exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

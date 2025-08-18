import time
import random
import logging

def setup_logger(log_file="bot.log"):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_file, encoding="utf-8")
        ]
    )

def random_delay(min_seconds=2, max_seconds=5):
    """Sleep for a random interval to mimic human behavior."""
    delay = random.uniform(min_seconds, max_seconds)
    logging.info(f"Sleeping for {delay:.2f} seconds to avoid spam detection.")
    time.sleep(delay)

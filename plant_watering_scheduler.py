import schedule
import time
import logging
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("watering.log"),
    ],
)
logger = logging.getLogger(__name__)

PLANTS = [
    {"name": "Fern", "amount_ml": 200},
    {"name": "Cactus", "amount_ml": 50},
    {"name": "Tomato", "amount_ml": 300},
    {"name": "Basil", "amount_ml": 150},
]


def water_plants():
    logger.info("Starting daily watering cycle...")
    for plant in PLANTS:
        logger.info(f"Watering {plant['name']} with {plant['amount_ml']}ml of water")
    logger.info("Watering cycle complete.")


def main():
    schedule.every().day.at("17:00").do(water_plants)
    logger.info("Plant watering scheduler started. Will water plants daily at 5:00 PM.")

    while True:
        schedule.run_pending()
        time.sleep(30)


if __name__ == "__main__":
    main()

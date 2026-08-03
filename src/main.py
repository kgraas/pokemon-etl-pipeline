from extract import get_pokemon
from transform import transform_pokemon
from load import load_pokemon
from logger import get_logger
from file_handler import save_json
from datetime import datetime

logger = get_logger()

pokemon_name = input(
    "Enter Pokemon name: "
).lower()

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

logger.info("Pipeline started")

try:

    raw_data = get_pokemon(pokemon_name)

    save_json(
        raw_data,
        f"data/raw/{pokemon_name}_{timestamp}.json"
    )
    
    clean_data = transform_pokemon(raw_data)

    save_json(
        clean_data,
        f"data/processed/{pokemon_name}_{timestamp}.json"
    )

    load_pokemon(clean_data)

    logger.info("Pipeline completed successfully")

except Exception as error:

    logger.exception(error)
    print(error)
import requests
from logger import get_logger

logger = get_logger()

def get_pokemon(pokemon_name):

    logger.info(f"Extracting {pokemon_name}")

    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"

    response = requests.get(url)

    if response.status_code == 200:
        logger.info("Extraction successful")
        return response.json()

    logger.error(f"Pokemon not found: {pokemon_name}")
    raise Exception(f"Pokemon not found: {pokemon_name}")
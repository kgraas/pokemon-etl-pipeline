from logger import get_logger

logger = get_logger()

def transform_pokemon(data):

    logger.info("Transforming data")

    pokemon = {
        "name": data["name"],
        "height": data["height"],
        "weight": data["weight"]
    }

    logger.info("Transformation complete")

    return pokemon
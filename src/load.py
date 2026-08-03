from database import get_connection
from logger import get_logger

logger = get_logger()


def load_pokemon(pokemon):

    connection = get_connection()

    cursor = connection.cursor()

    logger.info(f"Loading {pokemon['name']} into PostgreSQL")

    cursor.execute(
        """
        INSERT INTO pokemon (name, height, weight)
        VALUES (%s, %s, %s)
        ON CONFLICT (name)
        DO NOTHING;
        """,
        (
            pokemon["name"],
            pokemon["height"],
            pokemon["weight"]
        )
    )

    connection.commit()

    if cursor.rowcount == 0:
        logger.info(f"{pokemon['name']} already exists. Skipping insert.")
        print(f"{pokemon['name']} already exists.")
    else:
        logger.info(f"{pokemon['name']} inserted successfully.")
        print(f"{pokemon['name']} loaded successfully!")

    cursor.close()
    connection.close()

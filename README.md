
![Python](https://img.shields.io/badge/Python-3.12-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)
![License](https://img.shields.io/badge/License-MIT-green)

# Pokémon ETL Pipeline

A Python ETL (Extract, Transform, Load) pipeline that retrieves Pokémon data from the PokéAPI, transforms the raw JSON into a structured format, and loads it into a PostgreSQL database.

This project was built as the first step in my data engineering portfolio. It demonstrates the core ETL concepts and architecture that I plan to apply to larger gaming datasets, including a future World of Warcraft analytics pipeline using the Blizzard API.

---

## Why I Built This Project

As an aspiring Data Engineer with an interest in the video game industry, I wanted to build a project that demonstrates the core principles of data engineering using a publicly available game-related API.

This project serves as the foundation for future portfolio projects, including a World of Warcraft Character Analytics Pipeline that will use Blizzard's Battle.net API and more advanced data engineering concepts.

---

## Key Skills

- Python
- ETL Pipeline Design
- PostgreSQL
- SQL
- REST API Integration
- JSON Processing
- Logging
- Environment Variables (.env)
- Git & GitHub

---

## Architecture

![Architecture](docs/images/architecture.png)

Supporting Components
---------------------

main.py
 └── Orchestrates the ETL workflow

logger.py
 └── Logs pipeline activity

.env
 └── Secure database configuration

 ---

## Project Overview

This pipeline follows the ETL process:

1. **Extract**
   - Retrieves Pokémon data from the PokéAPI.
   - Handles API errors and logs extraction status.

2. **Transform**
   - Cleans and formats the raw JSON response.
   - Extracts only the fields needed by the database.

3. **Load**
   - Inserts the transformed data into PostgreSQL.
   - Prevents duplicate records using `ON CONFLICT`.
   - Logs successful inserts and skipped duplicates.

---

## Data Flow

The pipeline processes data through the following stages:

1. Retrieve Pokémon data from the PokéAPI.
2. Save the raw API response as a JSON file.
3. Transform the raw JSON into a simplified data model.
4. Save the processed JSON for auditing and debugging.
5. Load the transformed data into PostgreSQL.
6. Record each step in the pipeline log.

---

## Example Pipeline Execution

![Pipeline](docs/images/pipeline-run.png)

---

## PostgreSQL Output

![Database](docs/images/database.png)

---

## Project Structure

![VS Code](docs/images/project-structure.png)

---

## Technologies Used

- Python 3
- PostgreSQL
- REST API (PokéAPI)
- psycopg2
- requests
- python-dotenv
- Git
- GitHub

---

## Features

- Modular ETL architecture
- REST API integration
- Raw JSON archival
- Processed JSON storage
- PostgreSQL integration
- Environment variable configuration
- Centralized logging
- Duplicate prevention using `ON CONFLICT`
- Parameterized SQL queries
- SQL schema initialization

---

## Database Schema

```sql
CREATE TABLE pokemon (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    height INTEGER NOT NULL,
    weight INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## Getting Started

### Clone the repository

```bash
git clone <https://github.com/kgraas/pokemon-etl-pipeline.git>
cd pokemon-etl-pipeline
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure environment variables

Create a `.env` file based on `.env.example`.

Example:

```text
DB_HOST=localhost
DB_NAME=pokemon_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_PORT=5432
```

### Create the database table

```bash
psql -U postgres -d pokemon_db -f sql/create_tables.sql
```

### Run the pipeline

```bash
python src/main.py
```

---

## Skills Demonstrated

- ETL Pipeline Development
- Data Modeling
- REST API Consumption
- SQL & PostgreSQL
- JSON Processing
- Data Validation
- Logging & Monitoring
- Environment Configuration
- Python Project Architecture
- Git Version Control

---

## Lessons Learned

Building this project helped me develop practical experience with:

- Designing a modular ETL pipeline
- Working with REST APIs and JSON data
- Structuring Python projects for maintainability
- Using PostgreSQL for persistent storage
- Preventing duplicate database inserts
- Separating configuration from application code using environment variables
- Implementing logging for observability
- Preserving raw and processed data to support debugging and future reprocessing

---

## Future Improvements

- Containerize the application using Docker
- Schedule automated runs using Apache Airflow
- Add unit tests with pytest
- Load data into cloud storage
- Build an analytics dashboard
- Extend the architecture to support the Blizzard World of Warcraft API

---

## Author

Created as part of my Data Engineering portfolio while learning modern data engineering practices. This is a stepping stone into a series of larger projects that will demonstrate my abilities as an aspiring data engineer.

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.



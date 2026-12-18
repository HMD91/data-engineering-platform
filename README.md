# Urban Mobility Data Platform

Data Engineering project focused on urban mobility in Toulouse, France.

## Data source

VélÔToulouse GBFS API:
https://api.cyclocity.fr/contracts/toulouse/gbfs/v2/station_information.json

## Current pipeline

- Fetch station information from the API.
- Save raw JSON extractions with timestamps.
- Validate the saved data.
- Handle HTTP and network errors.

## Technology

- Python 3.12
- Requests
- JSON

## Run

Install the dependency:

    pip install requests

Run the pipeline:

    python src/ingestion/fetch_stations.py

## Roadmap

- [x] API ingestion
- [x] Raw JSON storage
- [x] Basic validation
- [x] HTTP and network error handling
- [ ] Extraction metadata
- [ ] PostgreSQL
- [ ] dbt
- [ ] Airflow
- [ ] Docker
- [ ] Cloud deployment

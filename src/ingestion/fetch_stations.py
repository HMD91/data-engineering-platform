import datetime
import json
from pathlib import Path

import requests


def fetch_stations():
    url = 'https://api.cyclocity.fr/contracts/toulouse/gbfs/v2/station_information.json'
    
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
    except requests.RequestException as error:
        print(f"Error fetching station information: {error}")
        raise

    code = response.status_code
    print(f"Response code: {code}")
    response_data = response.json()
    return response_data





def save_raw_data(response_data):
    now = datetime.datetime.now()
    extraction_timestamp = now.strftime("%Y%m%d_%H%M%S")
    output_dir = Path("data/raw/velotoulouse/station_information")
    output_dir.mkdir(parents=True, exist_ok=True)
    file_path = output_dir / f"stations_{extraction_timestamp}.json"
    with open(file_path, 'w') as f:
        json.dump(response_data, f)
    return file_path



def validate_saved_data(file_path, response_data):
    with open(file_path, 'r') as f:
        data = json.load(f)

    # 1. Vérifier la structure principale
    if not isinstance(data, dict):
        raise TypeError("Expected saved data to be a dictionary")

    if 'data' not in data:
        raise TypeError("Missing key: data")

    if not isinstance(data['data'], dict):
        raise TypeError("Expected 'data' to be a dictionary")

    if 'stations' not in data['data']:
        raise TypeError("Missing key: stations")

    stations = data['data']['stations']

    if not isinstance(stations, list):
        raise TypeError("Expected 'stations' to be a list")

    # 2. Vérifier chaque station
    for station in stations:
        if not isinstance(station, dict):
            raise TypeError("Expected each station to be a dictionary")

        if 'station_id' not in station:
            raise TypeError("Missing key: station_id")

        if 'capacity' not in station:
            raise TypeError("Missing key: capacity")
        
            
        if type(station['capacity']) is not int or station['capacity'] < 0:
            print(
            f"Station: {station['station_id']} | "
            f"Capacity: {station['capacity']} | "
            f"Type: {type(station['capacity'])}"
            )       
            raise TypeError("Expected 'capacity' to be a non-negative integer")

    # 3. Comparer les données sauvegardées aux données reçues
    if data != response_data:
        raise TypeError("Saved data does not match response data")

    print("Validation successful.")
    
    
    
def run_pipeline():
    response_data = fetch_stations()
    file_path = save_raw_data(response_data)
    validate_saved_data(file_path, response_data)
    print("Pipeline completed successfully.") 



if __name__ == "__main__":
    run_pipeline()
    
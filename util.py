import pprint
import json



#Funktioner för att updatera data i animal_meta_data.json och emission_data.json


def update_emission_data(farms, data, filename="emission_data.json"):
    try:
        with open(filename, "r") as f:
            existing_data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        existing_data = {}

    existing_data[farms] = data

    with open(filename, "w") as f:
        json.dump(existing_data, f, indent=4)




def update_animal_data(data, filename="animal_meta_data.json"): 
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)




def update_manure_system(farm_name, system_name, key, data, filename="animal_meta_data.json"):
    with open(filename, "r") as f:
        farms = json.load(f)
    for farm in farms:
        if farm["name"] == farm_name:
            for animal in farm["animals"]:
                for system in animal["manure_systems"]:
                    if system["name"] == system_name:
                        system[key] = data


    with open(filename, "w") as f:
        json.dump(farms, f, indent=4)


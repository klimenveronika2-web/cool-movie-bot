import json
import logging
logger = logging.getLogger(__name__)

file_path = "data.json"
backup_path = "data_backup_json"

"""lets you get your films"""
def get_films() -> str:
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
        logging.info("User got their films")
    return data

"""puts your new films into the json file"""
def make_json(data) -> str:
    with open(backup_path, "w" , encoding="utf-8") as file:
        json.dump(data , file , indent=4)

"""lets you add films"""
def add_film(new_film) -> str:
    all_films = get_films()
    all_films.append(new_film)
    with open(file_path,"w" , encoding="utf-8") as file:
        json.dump(all_films , file , indent=4)
    logging.info("User added a film")

if __name__ == "__main__":
    print(get_films())
    add_film({"name":"film"})
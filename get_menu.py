import os
import requests, json
import asyncio
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

url = "https://go.prod.apis.huit.harvard.edu/ats/events"
recipe_url = "https://go.apis.huit.harvard.edu/ats/dining/v3/recipes"
loc_url = "https://go.apis.huit.harvard.edu/ats/dining/v3/recipes?locationId="



headers = {
    "X-Api-Key": os.getenv("API_KEY")
}

class BiMap:
    def __init__(self):
        self.name_to_id = {}
        self.id_to_name = {}

    def add(self, name, id_val):
        self.name_to_id[name] = id_val
        self.id_to_name[id_val] = name

    def get_id(self, name):
        return self.name_to_id.get(name)

    def get_name(self, id_val):
        return self.id_to_name.get(id_val)
    
    def exist_name(self, name):
        return name in self.name_to_id
    
    def exist_id(self, id_val):
        return id_val in self.id_to_name
    
loc_map = BiMap()

with open("locations.json", "r") as f:
    locs = json.load(f)

    for item in locs:
        loc_map.add(item['location_name'], int(item['location_number']))


def get_storage_date():
    dt = datetime.now()
    date = dt.strftime("%Y-%m-%d")
    return date

def get_date():
    dt = datetime.now()
    date = dt.strftime("%m/%d/%Y")

def get_info(location=None):
    # cur_url = url
    file_name = get_storage_date()
    date = get_date()

    params = {
        "locationId": None,
        "date": date
    }

    # if today's menu is already downloaded, return
    if os.path.exists(f"{get_date()}.json"):
        with open(f"{file_name}.json", 'r') as f:
            # return json
            data = json.load(f)
            return data

    # determine if we need a location url
    if location:
        print("found location")
        # Normalize location to ID (either it's already an ID or a name)
        if isinstance(location, int):
            location_id = location
        elif isinstance(location, str) and location.isdigit():
            location_id = int(location)
        else:
            location_id = loc_map.get_id(location)
        
        # Build URL if valid location ID found
        if location_id and loc_map.exist_id(location_id):
            params["locationId"] = f"{location_id:02d}"     

    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()

    # print(response.json())

    # formated json nicely
    with open(f"{file_name}.json", "w") as f:
        json.dump(response.json(), f, indent=4)

    return response.json()


def get_cs50():
    file_name = get_storage_date()
    date = get_date()

    cur_url = "https://api.cs50.io/dining/menus"

    params = {
        "location": "15",        
    }

    if os.path.exists(f"{get_date()}.json"):
        with open(f"{file_name}.json", 'r') as f:
            # return json
            data = json.load(f)
            return data


    response = requests.get(cur_url, params=params)
    response.raise_for_status()

    with open(f"{file_name}.json", "w") as f:
        json.dump(response.json(), f, indent=4)

    return response.json()



def get_menu(val=None):

    data = get_info(val)
    
    # if len(data) > 0:
        # print(data[0])

def save_locations():
    location_url = "https://go.apis.huit.harvard.edu/ats/dining/v3/locations"

    response = requests.get(location_url, headers=headers)
    response.raise_for_status()

    print(response.json())

    with open("locations.json", "w") as f:
        json.dump(response.json(), f, indent=4)

if __name__ == "__main__":
    get_cs50()

    date = get_date()

    # lowell = 15
    loc_id = 15

    categories = set()

    lunch = []
    dinner = []
    # process lunch
    # process dinner

    # with open(f"{date}.json", "r") as f:
    #     info = json.load(f)

    #     # Print categories
    #     for item in info:
    #         if item["Location_Number"] == "07":
    #             categories.add(item["Menu_Category_Name"])

    #             cat = item["Menu_Category_Name"]

    #             if cat == "Brunch" or cat == ""

    #     print(categories)

        # print(info[0])

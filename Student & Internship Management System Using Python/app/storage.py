
import json
import os

# Get the data folder location
DATA_FOLDER = os.path.join(os.path.dirname(__file__), "data")


# Create JSON files if they don't exist
def initialize_files():

    os.makedirs(DATA_FOLDER, exist_ok=True)

    files = [
        "students.json",
        "internships.json",
        "attendance.json",
        "performance.json"
    ]

    for filename in files:

        path = os.path.join(DATA_FOLDER, filename)

        if not os.path.exists(path):

            with open(path, "w") as file:
                json.dump([], file)


# Read data from JSON file
def load_data(filename):

    path = os.path.join(DATA_FOLDER, filename)

    try:
        with open(path, "r") as file:
            data = json.load(file)

        return data

    except (FileNotFoundError, json.JSONDecodeError):
        return []


# Save data into JSON file
def save_data(filename, data):

    path = os.path.join(DATA_FOLDER, filename)

    with open(path, "w") as file:
        json.dump(data, file, indent=4)
        print("Data saved to:", path)

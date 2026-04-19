import json
import os
import datetime
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ---------------- AIR QUALITY CHECK ---------------- #
def check_air_quality(pm25, pm10, co2):
    if pm25 <= 50 and pm10 <= 100 and co2 <= 1000:
        return "Good (Safe for Health)"
    else:
        return "Unhealthy (Not Safe)"


# ---------------- CLASS ---------------- #
class AirRecord:
    def __init__(self, location, pm25, pm10, co2):
        self.id = int(datetime.datetime.now().timestamp())
        self.location = location
        self.pm25 = float(pm25)
        self.pm10 = float(pm10)
        self.co2 = float(co2)
        self.status = check_air_quality(self.pm25, self.pm10, self.co2)
        self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return self.__dict__


# ---------------- FILE HANDLING ---------------- #
FILE = "data.json"

def load_data():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# ---------------- VALIDATION ---------------- #
def validate_value(val):
    try:
        val = float(val)
        if val < 0:
            raise ValueError
        return val
    except:
        print("Invalid input! Enter positive number.")
        return None


# ---------------- ANALYSIS ---------------- #
def analyze(data):
    if not data:
        print("No data available!")
        return

    df = pd.DataFrame(data)

    print("\n--- STATISTICS ---")
    print("Average PM2.5:", np.mean(df["pm25"]))
    print("Average PM10:", np.mean(df["pm10"]))
    print("Average CO2:", np.mean(df["co2"]))

    print("\n--- LOCATION COUNT ---")
    print(df["location"].value_counts())


# ---------------- VISUALIZATION ---------------- #
def visualize(data):
    if not data:
        print("No data available!")
        return

    df = pd.DataFrame(data)

    df.plot(x="location", y=["pm25", "pm10", "co2"], kind="bar")
    plt.title("Pollution Levels by Location")
    plt.show()


# ---------------- MAIN FUNCTIONS ---------------- #
def add_record(data):
    location = input("Enter location: ")

    pm25 = validate_value(input("Enter PM2.5: "))
    pm10 = validate_value(input("Enter PM10: "))
    co2 = validate_value(input("Enter CO2: "))

    if None in (pm25, pm10, co2):
        print("Record not added due to invalid input!")
        return

    record = AirRecord(location, pm25, pm10, co2)
    data.append(record.to_dict())
    save_data(data)
    print("Record Added Successfully!")


def display_all(data):
    if not data:
        print("No records found!")
        return

    for rec in data:
        print(f"""
ID: {rec['id']}
Location: {rec['location']}
PM2.5: {rec['pm25']}
PM10: {rec['pm10']}
CO2: {rec['co2']}
Status: {rec['status']}
Time: {rec['timestamp']}
""")


def search(data):
    loc = input("Enter location to search: ").lower()
    found = [r for r in data if r["location"].lower() == loc]

    if not found:
        print("No records found!")
    else:
        for r in found:
            print(f"""
Location: {r['location']}
PM2.5: {r['pm25']}
PM10: {r['pm10']}
CO2: {r['co2']}
Status: {r['status']}
""")


def delete_record(data):
    try:
        rid = int(input("Enter ID to delete: "))
    except:
        print("Invalid ID!")
        return data

    new_data = [r for r in data if r["id"] != rid]

    if len(new_data) == len(data):
        print("Record not found!")
    else:
        save_data(new_data)
        print("Deleted Successfully!")

    return new_data


# ---------------- MENU ---------------- #
def menu():
    data = load_data()

    while True:
        print("""
===== Air Quality Monitoring System =====
1. Add Record
2. Display All
3. Search
4. Delete
5. Analyze Data
6. Visualize Data
7. Exit
""")

        choice = input("Enter choice: ")

        if choice == "1":
            add_record(data)
        elif choice == "2":
            display_all(data)
        elif choice == "3":
            search(data)
        elif choice == "4":
            data = delete_record(data)
        elif choice == "5":
            analyze(data)
        elif choice == "6":
            visualize(data)
        elif choice == "7":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")


# ---------------- MAIN ---------------- #
if __name__ == "__main__":
    menu()
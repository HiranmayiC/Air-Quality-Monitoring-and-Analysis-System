from class_and_object import AirRecord
from files_and_exceptionhandling import load_data, save_data, validate_value
from numpy_pandas_matplot import analyze, visualize

def add_record(data):
    location = input("Enter location: ")

    pm25 = validate_value(input("Enter PM2.5: "))
    pm10 = validate_value(input("Enter PM10: "))
    co2 = validate_value(input("Enter CO2: "))

    if None in (pm25, pm10, co2):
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
        print(rec)

def search(data):
    loc = input("Enter location to search: ").lower()
    found = [r for r in data if r["location"].lower() == loc]

    if not found:
        print("No records found!")
    else:
        for r in found:
            print(r)

def delete_record(data):
    rid = int(input("Enter ID to delete: "))
    new_data = [r for r in data if r["id"] != rid]

    if len(new_data) == len(data):
        print("Record not found!")
    else:
        save_data(new_data)
        print("Deleted Successfully!")
    return new_data

def menu():
    data = load_data()

    while True:
        print("""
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
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()
import re

from storage import save_data

NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z '\-]{0,49}$")
PHONE_PATTERN = re.compile(r"^[0-9]{10}$")


def validate_name(name):
    name = name.strip()
    if not NAME_PATTERN.match(name):
        return None
    return name


def validate_phone(phone):
    phone = phone.strip()
    if not PHONE_PATTERN.match(phone):
        return None
    return phone


def read_valid(prompt, validator):
    while True:
        value = validator(input(prompt))
        if value is not None:
            return value
        print("Invalid input. Please try again.")


def next_patient_id(patients):
    ids = [int(p["id"]) for p in patients if p.get("id", "").isdigit()]
    return str(max(ids, default=0) + 1)


def add_patient(data):
    print("\nAdd patient")
    name = read_valid("Name: ", validate_name)
    phone = read_valid("Phone (10 digits): ", validate_phone)
    record = {
        "id": next_patient_id(data["patients"]),
        "name": name,
        "phone": phone,
    }
    data["patients"].append(record)
    if save_data(data):
        print("Patient added and saved. ID:", record["id"])
    else:
        print("Patient added in memory, but saving failed.")


def list_patients(data):
    print("\nPatients")
    if not data["patients"]:
        print("No patients yet.")
        return
    for patient in data["patients"]:
        print(
            "ID: {} | Name: {} | Phone: {}".format(
                patient.get("id", ""),
                patient.get("name", ""),
                patient.get("phone", ""),
            )
        )


def patients_menu(data):
    while True:
        print("\n--- Patients ---")
        print("1. Add patient")
        print("2. List patients")
        print("3. Back to main menu")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_patient(data)
        elif choice == "2":
            list_patients(data)
        elif choice == "3":
            return
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

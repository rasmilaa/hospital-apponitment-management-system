import re

from storage import save_data

NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z '\-]{0,49}$")
TIME_PATTERN = re.compile(r"^([01][0-9]|2[0-3]):[0-5][0-9]$")


def validate_name(name):
    name = name.strip()
    if not NAME_PATTERN.match(name):
        return None
    return name


def validate_time(value):
    value = value.strip()
    if not TIME_PATTERN.match(value):
        return None
    return value


def read_valid(prompt, validator):
    while True:
        value = validator(input(prompt))
        if value is not None:
            return value
        print("Invalid input. Please try again.")


def next_doctor_id(doctors):
    ids = [int(d["id"]) for d in doctors if d.get("id", "").isdigit()]
    return str(max(ids, default=0) + 1)


def add_doctor(data):
    print("\nAdd doctor")
    name = read_valid("Name: ", validate_name)
    specialty = read_valid("Specialty: ", validate_name)
    work_start = read_valid("Work start (HH:MM, 24-hour): ", validate_time)
    while True:
        work_end = read_valid("Work end (HH:MM, 24-hour): ", validate_time)
        if work_end > work_start:
            break
        print("Work end must be later than work start. Please try again.")
    record = {
        "id": next_doctor_id(data["doctors"]),
        "name": name,
        "specialty": specialty,
        "work_start": work_start,
        "work_end": work_end,
    }
    data["doctors"].append(record)
    if save_data(data):
        print("Doctor added and saved. ID:", record["id"])
    else:
        print("Doctor added in memory, but saving failed.")


def list_doctors(data):
    print("\nDoctors")
    if not data["doctors"]:
        print("No doctors yet.")
        return
    for doctor in data["doctors"]:
        print(
            "ID: {} | Name: {} | Specialty: {} | Hours: {}-{}".format(
                doctor.get("id", ""),
                doctor.get("name", ""),
                doctor.get("specialty", ""),
                doctor.get("work_start", ""),
                doctor.get("work_end", ""),
            )
        )


def doctors_menu(data):
    while True:
        print("\n--- Doctors ---")
        print("1. Add doctor")
        print("2. List doctors")
        print("3. Back to main menu")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_doctor(data)
        elif choice == "2":
            list_doctors(data)
        elif choice == "3":
            return
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

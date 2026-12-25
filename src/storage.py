import csv
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

PATIENT_FILE = os.path.join(DATA_DIR, "patients.csv")
DOCTOR_FILE = os.path.join(DATA_DIR, "doctors.csv")
APPOINTMENT_FILE = os.path.join(DATA_DIR, "appointments.csv")

PATIENT_FIELDS = ["id", "name", "phone"]
DOCTOR_FIELDS = ["id", "name", "specialty", "work_start", "work_end"]
APPOINTMENT_FIELDS = [
    "id",
    "patient_id",
    "doctor_id",
    "date",
    "time",
    "reason",
    "status",
]


def prepare_storage():
    try:
        os.makedirs(DATA_DIR, exist_ok=True)
        ready = ensure_csv_file(PATIENT_FILE, PATIENT_FIELDS)
        ready = ensure_csv_file(DOCTOR_FILE, DOCTOR_FIELDS) and ready
        ready = ensure_csv_file(APPOINTMENT_FILE, APPOINTMENT_FIELDS) and ready
        return ready
    except OSError as error:
        print("Could not prepare data files:", error)
        return False


def ensure_csv_file(path, fieldnames):
    try:
        if not os.path.exists(path) or os.path.getsize(path) == 0:
            return write_rows(path, fieldnames, [])
        return True
    except OSError as error:
        print("Could not check data file:", error)
        return False


def read_rows(path):
    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)
    except FileNotFoundError:
        return []
    except OSError as error:
        print("Could not read data file:", error)
        return []


def write_rows(path, fieldnames, rows):
    temp_path = path + ".tmp"
    try:
        with open(temp_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        os.replace(temp_path, path)
        return True
    except OSError as error:
        print("Could not save data file:", error)
        return False


def load_data():
    return {
        "patients": read_rows(PATIENT_FILE),
        "doctors": read_rows(DOCTOR_FILE),
        "appointments": read_rows(APPOINTMENT_FILE),
    }


def save_data(data):
    ok_patients = write_rows(PATIENT_FILE, PATIENT_FIELDS, data["patients"])
    ok_doctors = write_rows(DOCTOR_FILE, DOCTOR_FIELDS, data["doctors"])
    ok_appointments = write_rows(
        APPOINTMENT_FILE, APPOINTMENT_FIELDS, data["appointments"]
    )
    return ok_patients and ok_doctors and ok_appointments

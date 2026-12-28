import re
from datetime import datetime

from storage import save_data

DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TIME_PATTERN = re.compile(r"^([01][0-9]|2[0-3]):[0-5][0-9]$")
REASON_MAX_LENGTH = 100
FORMULA_STARTS = ("=", "+", "-", "@")


def validate_date(value):
    value = value.strip()
    if not DATE_PATTERN.match(value):
        return None
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError:
        return None
    return value


def validate_time(value):
    value = value.strip()
    if not TIME_PATTERN.match(value):
        return None
    return value


def validate_reason(value):
    value = value.strip()
    if not value or len(value) > REASON_MAX_LENGTH:
        return None
    if value[0] in FORMULA_STARTS or "\n" in value or "\r" in value:
        return None
    return value


def read_valid(prompt, validator):
    while True:
        value = validator(input(prompt))
        if value is not None:
            return value
        print("Invalid input. Please try again.")


def find_by_id(records, record_id):
    for record in records:
        if record.get("id") == record_id:
            return record
    return None


def prompt_id(prompt, records):
    # 0 lets the user leave the prompt without picking a record.
    while True:
        value = input(prompt).strip()
        if value == "0":
            return None
        record = find_by_id(records, value)
        if record is not None:
            return record
        print("No matching ID found. Enter 0 to go back.")


def next_appointment_id(appointments):
    ids = [int(a["id"]) for a in appointments if a.get("id", "").isdigit()]
    return str(max(ids, default=0) + 1)


def within_working_hours(doctor, time):
    return doctor.get("work_start", "") <= time < doctor.get("work_end", "")


def has_conflict(data, doctor_id, date, time):
    # Cancelled appointments do not reserve a time slot.
    for appointment in data["appointments"]:
        if (
            appointment.get("doctor_id") == doctor_id
            and appointment.get("date") == date
            and appointment.get("time") == time
            and appointment.get("status") == "booked"
        ):
            return True
    return False


def book_appointment(data):
    print("\nBook appointment")
    if not data["patients"] or not data["doctors"]:
        print("Add at least one patient and one doctor before booking.")
        return

    patient = prompt_id("Patient ID (0 to go back): ", data["patients"])
    if patient is None:
        return
    doctor = prompt_id("Doctor ID (0 to go back): ", data["doctors"])
    if doctor is None:
        return
    date = read_valid("Date (YYYY-MM-DD): ", validate_date)
    time = read_valid("Time (HH:MM, 24-hour): ", validate_time)
    reason = read_valid("Reason: ", validate_reason)

    if not within_working_hours(doctor, time):
        print("That time is outside this doctor's working hours.")
        return
    if has_conflict(data, doctor["id"], date, time):
        print("This doctor already has an appointment at that date and time.")
        return

    record = {
        "id": next_appointment_id(data["appointments"]),
        "patient_id": patient["id"],
        "doctor_id": doctor["id"],
        "date": date,
        "time": time,
        "reason": reason,
        "status": "booked",
    }
    data["appointments"].append(record)
    if save_data(data):
        print("Appointment booked and saved. ID:", record["id"])
    else:
        print("Appointment booked in memory, but saving failed.")


def list_appointments(data):
    print("\nAppointments")
    if not data["appointments"]:
        print("No appointments yet.")
        return
    for appointment in data["appointments"]:
        print(
            "ID: {} | Patient: {} | Doctor: {} | {} {} | Status: {} | Reason: {}".format(
                appointment.get("id", ""),
                appointment.get("patient_id", ""),
                appointment.get("doctor_id", ""),
                appointment.get("date", ""),
                appointment.get("time", ""),
                appointment.get("status", ""),
                appointment.get("reason", ""),
            )
        )


from storage import prepare_storage, load_data, save_data
from patients import patients_menu
from doctors import doctors_menu
from appointments import book_appointment, reschedule_appointment, list_appointments


def show_menu():
    print("\nHospital Appointment Management System")
    print("1. Patients")
    print("2. Doctors")
    print("3. Book appointment")
    print("4. Reschedule appointment")
    print("5. Cancel appointment")
    print("6. List appointments")
    print("7. Save and show record counts")
    print("8. Exit")


def get_menu_choice():
    return input("Choose an option: ").strip()


def show_counts(data):
    print("Patients:", len(data["patients"]))
    print("Doctors:", len(data["doctors"]))
    print("Appointments:", len(data["appointments"]))


def handle_choice(choice, data):
    if choice == "8":
        return False

    if choice == "1":
        patients_menu(data)
    elif choice == "2":
        doctors_menu(data)
    elif choice == "3":
        book_appointment(data)
    elif choice == "4":
        reschedule_appointment(data)
    elif choice == "5":
        print("This option will be added in a later day.")
    elif choice == "6":
        list_appointments(data)
    elif choice == "7":
        if save_data(data):
            print("Data saved.")
        show_counts(data)
    else:
        print("Invalid choice. Please enter a number from the menu.")

    return True


def main():
    if not prepare_storage():
        print("Program cannot start because storage is not ready.")
        return

    data = load_data()
    print("Program started. Data files are ready.")
    show_counts(data)

    running = True
    while running:
        show_menu()
        choice = get_menu_choice()
        running = handle_choice(choice, data)

    print("Goodbye.")


if __name__ == "__main__":
    main()
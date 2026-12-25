from storage import prepare_storage


def show_menu():
    print("\nHospital Appointment Management System")
    print("1. Patients")
    print("2. Doctors")
    print("3. Book appointment")
    print("4. Reschedule appointment")
    print("5. Cancel appointment")
    print("6. List appointments")
    print("7. Exit")


def get_menu_choice():
    return input("Choose an option: ").strip()


def handle_choice(choice):
    if choice == "7":
        return False

    if choice in {"1", "2", "3", "4", "5", "6"}:
        print("This option will be added in a later day.")
    else:
        print("Invalid choice. Please enter a number from 0 to 6.")

    return True


def main():
    if not prepare_storage():
        print("Program cannot start because storage is not ready.")
        return

    print("Program started. Data files are ready.")

    running = True
    while running:
        show_menu()
        choice = get_menu_choice()
        running = handle_choice(choice)

    print("Goodbye.")


if __name__ == "__main__":
    main()

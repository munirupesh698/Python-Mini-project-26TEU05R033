from ratings import (
    load_data, save_data, show_doctors, add_rating,
    show_rankings, show_doctor_feedback
)

def main():
    doctors, ratings = load_data()

    while True:
        print("\n===== HOSPITAL DOCTOR RATING SYSTEM =====")
        print("1. View doctors")
        print("2. Rate a doctor")
        print("3. View doctor rankings")
        print("4. View feedback for a doctor")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            show_doctors(doctors)
        elif choice == "2":
            add_rating(doctors, ratings)
            save_data(ratings)
        elif choice == "3":
            show_rankings(doctors, ratings)
        elif choice == "4":
            show_doctor_feedback(doctors, ratings)
        elif choice == "5":
            save_data(ratings)
            print("Thank you for using the Hospital Doctor Rating System!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")

if __name__ == "__main__":
    main()

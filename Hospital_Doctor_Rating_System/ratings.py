from pathlib import Path

DATA_FILE = Path(__file__).with_name("hospital.txt")

# Each rating is stored as: patient_id|doctor_id|stars|comment
DEFAULT_DOCTORS = {
    "D101": "Dr. Ravi",
    "D102": "Dr. Priya",
    "D103": "Dr. Kumar",
    "D104": "Dr. Anitha",
}

def load_data():
    """Load ratings from the text file. Create it if it does not exist."""
    ratings = []
    if not DATA_FILE.exists():
        DATA_FILE.write_text("", encoding="utf-8")
        return DEFAULT_DOCTORS.copy(), ratings

    with DATA_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            parts = line.rstrip("\n").split("|", 3)
            if len(parts) == 4:
                patient_id, doctor_id, stars_text, comment = parts
                try:
                    stars = int(stars_text)
                    if doctor_id in DEFAULT_DOCTORS and 1 <= stars <= 5:
                        ratings.append({
                            "patient_id": patient_id,
                            "doctor_id": doctor_id,
                            "stars": stars,
                            "comment": comment
                        })
                except ValueError:
                    continue
    return DEFAULT_DOCTORS.copy(), ratings

def save_data(ratings):
    """Save all ratings to hospital.txt."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        for item in ratings:
            # Replace separator/newlines so one rating stays on one line.
            comment = item["comment"].replace("|", "/").replace("\n", " ")
            file.write(
                f'{item["patient_id"]}|{item["doctor_id"]}|'
                f'{item["stars"]}|{comment}\n'
            )

def show_doctors(doctors):
    print("\n--- DOCTORS ---")
    for doctor_id, name in doctors.items():
        print(f"{doctor_id}: {name}")

def average_rating(doctor_id, ratings):
    doctor_ratings = [
        item["stars"] for item in ratings
        if item["doctor_id"] == doctor_id
    ]
    if not doctor_ratings:
        return None
    return sum(doctor_ratings) / len(doctor_ratings)

def add_rating(doctors, ratings):
    print("\n--- RATE A DOCTOR ---")
    show_doctors(doctors)

    patient_id = input("Enter your patient ID: ").strip()
    if not patient_id:
        print("Patient ID cannot be empty.")
        return

    doctor_id = input("Enter doctor ID: ").strip().upper()
    if doctor_id not in doctors:
        print("Doctor ID not found.")
        return

    # One rating per patient per doctor.
    already_rated = any(
        item["patient_id"].lower() == patient_id.lower()
        and item["doctor_id"] == doctor_id
        for item in ratings
    )
    if already_rated:
        print("You have already rated this doctor. Only one rating is allowed.")
        return

    try:
        stars = int(input("Give a rating (1-5): ").strip())
    except ValueError:
        print("Please enter a whole number from 1 to 5.")
        return

    if stars < 1 or stars > 5:
        print("Rating must be between 1 and 5.")
        return

    comment = input("Enter your comment: ").strip()
    ratings.append({
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "stars": stars,
        "comment": comment
    })
    print("Thank you! Your rating has been saved.")

def show_rankings(doctors, ratings):
    print("\n--- DOCTOR RATINGS AND RANKINGS ---")
    results = []
    for doctor_id, name in doctors.items():
        doctor_feedback = [
            item for item in ratings if item["doctor_id"] == doctor_id
        ]
        count = len(doctor_feedback)
        avg = average_rating(doctor_id, ratings)
        status = "New" if count < 3 else "Rated"
        results.append((avg if avg is not None else -1, name, doctor_id, count, status))

    results.sort(key=lambda row: row[0], reverse=True)

    for rank, (avg, name, doctor_id, count, status) in enumerate(results, start=1):
        avg_text = "No ratings" if avg < 0 else f"{avg:.2f}/5"
        rank_text = "Not ranked yet" if count == 0 else f"Rank {rank}"
        print(
            f"{rank_text}: {name} ({doctor_id}) | Average: {avg_text} "
            f"| Total ratings: {count} | Status: {status}"
        )

def show_doctor_feedback(doctors, ratings):
    print("\n--- DOCTOR FEEDBACK ---")
    doctor_id = input("Enter doctor ID: ").strip().upper()
    if doctor_id not in doctors:
        print("Doctor ID not found.")
        return

    matching = [item for item in ratings if item["doctor_id"] == doctor_id]
    print(f"\nFeedback for {doctors[doctor_id]}:")
    if not matching:
        print("No feedback available yet.")
        return

    for number, item in enumerate(matching, start=1):
        print(f"{number}. {item['stars']}/5 stars - {item['comment'] or 'No comment'}")
    avg = average_rating(doctor_id, ratings)
    print(f"Average rating: {avg:.2f}/5 ({len(matching)} ratings)")

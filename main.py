import pandas as pd

FILE = "daily_records.csv"
COLUMNS = ["Date", "Rating", "StudyHours", "WalkingMinutes", "Notes"]


def load_records():
    try:
        return pd.read_csv(FILE)
    except FileNotFoundError:
        return pd.DataFrame(columns=COLUMNS)


def add_record():
    date = input("Date (YYYY-MM-DD): ")
    rating = int(input("Enter your rating (0-10): "))
    study = float(input("Study hours: "))
    walking = int(input("Walking minutes: "))
    notes = input("Notes: ")

    if rating < 0 or rating > 10 or study < 0 or walking < 0:
        print("Please enter valid values.")
        return

    records = load_records()
    new_record = pd.DataFrame([[date, rating, study, walking, notes]],
                              columns=COLUMNS)
    records = pd.concat([records, new_record], ignore_index=True)
    records.to_csv(FILE, index=False)
    print("Record saved.")


def show_records():
    records = load_records()
    if records.empty:
        print("No records available.")
    else:
        print(records)


def show_summary():
    records = load_records()
    if records.empty:
        print("No records available.")
    else:
        print("Total records:", len(records))
        print("Average rating:", records["Rating"].mean())
        print("Total study hours:", records["StudyHours"].sum())
        print("Total walking minutes:", records["WalkingMinutes"].sum())


def main():
    while True:
        print("\nDAILY DATA TRACKER")
        print("1. Add a record")
        print("2. View all records")
        print("3. View summary")
        print("0. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_record()
        elif choice == "2":
            show_records()
        elif choice == "3":
            show_summary()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()

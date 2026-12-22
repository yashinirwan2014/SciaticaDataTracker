import pandas as pd


def show_summary(records):
    if records.empty:
        print("No records available.")
    else:
        print("Total records:", len(records))
        print("Average rating:", records["Rating"].mean())
        print("Total study hours:", records["StudyHours"].sum())
        print("Total walking minutes:", records["WalkingMinutes"].sum())

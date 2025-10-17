import pandas as pd

# Read attendance CSV file
csv_file = "attendance.csv"
try:
    df = pd.read_csv(csv_file)
    if df.empty:
        print("No attendance records found.")
    else:
        print("\nAttendance Records:")
        print(df.to_string(index=False))
except FileNotFoundError:
    print("Attendance file not found. No records yet.")

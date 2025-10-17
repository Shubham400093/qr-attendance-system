import pandas as pd

df = pd.DataFrame(columns=["StudentID", "Time"])
df.to_csv("attendance.csv", index=False)
print("Attendance data cleared!")

import cv2
import pandas as pd
from datetime import datetime
import os

def mark_attendance(student_id):
    csv_file = "attendance.csv"
    now = datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
    # Create CSV if doesn't exist
    if not os.path.exists(csv_file):
        df = pd.DataFrame(columns=["StudentID", "Time"])
        df.to_csv(csv_file, index=False)
    df = pd.read_csv(csv_file)
    if student_id not in df["StudentID"].values:
        df = pd.concat([df, pd.DataFrame([{"StudentID": student_id, "Time": timestamp}])], ignore_index=True)
        df.to_csv(csv_file, index=False)
        print(f"Marked present: {student_id}")
        return True
    else:
        # Only print once per session, not repeatedly in the loop
        return False

cap = cv2.VideoCapture(0)
detector = cv2.QRCodeDetector()

marked_this_session = set()

print("Show your QR code to the webcam. Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    data, bbox, _ = detector.detectAndDecode(frame)
    if data and data not in marked_this_session:
        if mark_attendance(data):
            marked_this_session.add(data)
        else:
            print(f"{data} was already marked present.")
            marked_this_session.add(data)
    cv2.imshow('QR Attendance Scanner', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()


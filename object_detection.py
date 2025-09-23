import cv2

# ===== 1. Phone camera URL =====
url = "http://192.0.0.4:8080/video"  # replace with your IP

# ===== 2. Load Haar cascade for object detection =====
# Example: full body
object_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_fullbody.xml")

# ===== 3. Open video stream =====
cap = cv2.VideoCapture(url)
if not cap.isOpened():
    print("Cannot open camera stream. Check your IP!")
    exit()

# ===== 4. Main loop =====
while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # ===== 5. Detect objects =====
    objects = object_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    # ===== 6. Draw rectangles =====
    for (x, y, w, h) in objects:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    # ===== 7. Display =====
    cv2.imshow("Object Detection", frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
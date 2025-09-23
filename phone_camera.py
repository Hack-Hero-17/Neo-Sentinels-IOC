import cv2

# Replace with your phone's IP from IP Webcam
url = "http://192.0.0.4/video"

# Open video stream
cap = cv2.VideoCapture(url)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break
    
    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Show the images
    cv2.imshow("Camera Feed", frame)
    cv2.imshow("Grayscale", gray)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()

import cv2
import numpy as np

canvas = np.ones((500, 500, 3), dtype=np.uint8) * 255
drawing = False
last_point = None

def draw(event, x, y, flags, param):
    global drawing, last_point

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        last_point = (x, y)
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            cv2.line(canvas, last_point, (x, y), (0, 0, 0), thickness=5)
            last_point = (x, y)
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        last_point = None

cv2.namedWindow("Canvas")
cv2.setMouseCallback("Canvas", draw)

while True:
    cv2.imshow("Canvas", canvas)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('c'):
        canvas[:] = 255  # Clear canvas
    elif key == ord('q'):
        break

cv2.destroyAllWindows()

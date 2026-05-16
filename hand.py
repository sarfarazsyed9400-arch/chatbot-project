import cv2
import numpy as np
import math

# Create a blank canvas
canvas = None

# Camera setup
cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

# Function to calculate distance between two points
def distance(p1, p2):
    return math.hypot(p1[0]-p2[0], p1[1]-p2[1])

# Previous pinch position
prev_x, prev_y = None, None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # mirror effect
    if canvas is None:
        canvas = np.zeros_like(frame)

    # Convert to HSV and mask for skin color
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_skin = np.array([0, 20, 70], dtype=np.uint8)
    upper_skin = np.array([20, 255, 255], dtype=np.uint8)
    mask = cv2.inRange(hsv, lower_skin, upper_skin)
    mask = cv2.GaussianBlur(mask, (5,5), 0)
    mask = cv2.dilate(mask, None, iterations=2)
    mask = cv2.erode(mask, None, iterations=2)

    # Find contours
    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    if contours:
        c = max(contours, key=cv2.contourArea)
        if cv2.contourArea(c) > 1000:
            hull_indices = cv2.convexHull(c, returnPoints=False)
            defects = cv2.convexityDefects(c, hull_indices)

            if defects is not None:
                finger_tips = []
                for i in range(defects.shape[0]):
                    s, e, f, _ = defects[i, 0]
                    start = tuple(c[s][0])
                    end = tuple(c[e][0])
                    finger_tips.append(start)
                    finger_tips.append(end)

                # Take top 2 points as thumb and index finger
                finger_tips = sorted(finger_tips, key=lambda x: x[1])[:2]
                if len(finger_tips) == 2:
                    fingertip1 = finger_tips[0]
                    fingertip2 = finger_tips[1]

                    # Distance between thumb and index
                    dist = distance(fingertip1, fingertip2)

                    # Midpoint of pinch
                    mid_x = (fingertip1[0] + fingertip2[0]) // 2
                    mid_y = (fingertip1[1] + fingertip2[1]) // 2

                    # Draw only if pinched
                    if dist < 50:
                        if prev_x is None and prev_y is None:
                            prev_x, prev_y = mid_x, mid_y
                        # Draw line on canvas
                        cv2.line(canvas, (prev_x, prev_y), (mid_x, mid_y), (0, 0, 255), 5)
                        prev_x, prev_y = mid_x, mid_y
                    else:
                        prev_x, prev_y = None, None  # <- fixed here

    # Overlay canvas on frame
    frame = cv2.add(frame, canvas)
    cv2.imshow("Pinch to Write", frame)

    # Exit on ESC
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

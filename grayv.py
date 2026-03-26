import cv2

cap = cv2.VideoCapture(0, cv2.CAP_MSMF)

if not cap.isOpened():
    print("Camera not working")
    exit()

printed = False  # Track if we've printed already

while True:
    ret, frame = cap.read()

    if not printed:
        print(ret)   # prints True or False only once
        printed = True

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Live Original", frame)
    cv2.imshow("Live Grayscale", gray)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()
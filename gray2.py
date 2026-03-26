import cv2

cap = cv2.VideoCapture("C:/Users/admin/Downloads/WhatsApp Video 2026-03-19 at 12.29.18 (1).mp4")

if not cap.isOpened():
    print("Video not found")
    exit()

# Get original size
width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('output.avi', fourcc, 20.0, (width, height), False)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Original Video", frame)
    cv2.imshow("Grayscale Video", gray)

    out.write(gray)

    if cv2.waitKey(25) == 27:
        break

cap.release()
out.release()
cv2.destroyAllWindows()
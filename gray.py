import cv2

img = cv2.imread(r"C:\Users\admin\OneDrive\Pictures\Camera Roll\WhatsApp Image 2025-10-01 at 21.16.13_7ec6402c.jpg")

if img is None:
   print("Error : Image is not found")
   exit()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imwrite("grayscale.jpg", gray)

cv2.imshow("Original Image", img)
cv2.imshow("GrayScale Image", gray)

cv2.waitKey(0)
cv2.destroyAllWindows()

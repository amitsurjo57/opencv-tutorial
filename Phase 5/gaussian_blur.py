import cv2

image = cv2.imread("surjo.jpg")

blurred = cv2.GaussianBlur(image, (5, 5), 0)

cv2.imshow("Original", image)
cv2.imshow("Blurred", blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()
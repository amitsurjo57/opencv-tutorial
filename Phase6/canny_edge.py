import cv2

image = cv2.imread("flower.jpeg", cv2.IMREAD_GRAYSCALE)

image = cv2.resize(image, (500, 500))

edged = cv2.Canny(image, 50, 150)

cv2.imshow("Original", image)
cv2.imshow("Edged image", edged)
cv2.waitKey(0)
cv2.destroyAllWindows()
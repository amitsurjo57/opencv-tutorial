import cv2

image = cv2.imread("flower.jpeg", cv2.IMREAD_GRAYSCALE)
image = cv2.resize(image, (500, 500))

ret, thresh_image = cv2.threshold(image, 120, 255, cv2.THRESH_BINARY)

cv2.imshow("Original", image)
cv2.imshow("Threshed Image", thresh_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
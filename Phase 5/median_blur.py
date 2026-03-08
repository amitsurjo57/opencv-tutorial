import cv2

image = cv2.imread("noisy_image.jpg")

image = cv2.resize(image, (600, 600))

clear_image = cv2.medianBlur(image, 9)

cv2.imshow("Original", image)
cv2.imshow("Clear", clear_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
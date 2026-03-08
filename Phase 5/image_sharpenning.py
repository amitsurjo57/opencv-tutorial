import cv2
import numpy as np

image = cv2.imread("low_res.jpg")

image = cv2.resize(image, (500, 500))

# Kernel 1
sharpen_kernel_1 = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
])

# Kernel 2
sharpen_kernel_2 = np.array([
    [-1, -1, -1],
    [-1, 9, -1],
    [-1, -1, -1]
])

sharpen_image_kernel_1 = cv2.filter2D(image, -1, sharpen_kernel_1)
sharpen_image_kernel_2 = cv2.filter2D(image, -1, sharpen_kernel_2)

cv2.imshow("Original Image", image)
cv2.imshow("Sharpen Image with Kernel 1", sharpen_image_kernel_1)
cv2.imshow("Sharpen Image with Kernel 2", sharpen_image_kernel_2)
cv2.waitKey(0)
cv2.destroyAllWindows()

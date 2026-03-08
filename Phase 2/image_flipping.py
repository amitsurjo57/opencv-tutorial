import cv2

image = cv2.imread("surjo.jpg")

if image is not None:
    image = cv2.resize(image, (400, 400))

    flip_horizontal = cv2.flip(image, 1)
    flip_vertical = cv2.flip(image, 0)
    flip_both = cv2.flip(image, -1)

    cv2.imshow("Original", image)
    cv2.imshow("Horizontal flipped", flip_horizontal)
    cv2.imshow("Vertical flipped", flip_vertical)
    cv2.imshow("Both flipped", flip_both)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

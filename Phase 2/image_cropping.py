import cv2

image = cv2.imread("surjo.jpg")

if image is not None:

    cropped = image[:500, 100:700]

    cv2.imshow("Original", image)
    cv2.imshow("Cropped", cropped)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
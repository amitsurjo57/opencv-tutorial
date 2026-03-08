import cv2

image = cv2.imread("surjo.jpg")

if image is not None:

    pt1 = (200, 25)
    pt2 = (600, 500)
    color = (0, 0, 255)
    thickness = 4

    cv2.rectangle(image, pt1, pt2, color, thickness)

    cv2.imshow("Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
import cv2

image = cv2.imread("surjo.jpg")

if image is not None:

    cv2.circle(image, (400,250), 220, (0,0,255), 5)

    cv2.imshow("Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
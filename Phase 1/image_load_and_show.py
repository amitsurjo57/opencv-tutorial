import cv2

image = cv2.imread("surjo.jpg")

if image is not None:
    print(image)
    cv2.imshow("My Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image could not load")
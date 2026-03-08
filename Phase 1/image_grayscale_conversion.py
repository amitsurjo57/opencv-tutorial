import cv2

image = cv2.imread("surjo.jpg")

if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Gray Image 1", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Couldn't load image")
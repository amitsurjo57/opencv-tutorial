import cv2

image = cv2.imread("surjo.jpg")

if image is not None:
    saved_image = cv2.imwrite("saved_surjo.png", image)
    if saved_image is not None:
        print("Image saving successful")
    else:
        print("Image saving failed")
else:
    print("Image could not load")
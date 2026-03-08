import cv2

image = cv2.imread("surjo.jpg")

if image is not None:
    h, w, c = image.shape

    print(f"Height: {h}\nWidth: {w}\nChannels: {c}")
else:
    print("Could not load image")

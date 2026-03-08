import cv2

image = cv2.imread("circle.png")
image = cv2.resize(image, (800, 800))

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

_, thresh = cv2.threshold(gray, 220, 255, cv2.THRESH_BINARY)

contours, hierarchy =  cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

cv2.drawContours(image, contours, -1, (0, 0, 255), 3)

for contour in contours:
    approx = cv2.approxPolyDP(contour, 0.01 * cv2.arcLength(contour, True), True)

    corners = len(approx)

    if corners == 3:
        shape = "Triangle"
    elif corners == 4:
        shape = "Rectangle"
    elif corners == 5:
        shape = "Pentagon"
    elif corners > 5:
        shape = "Circle"
    else:
        shape = "Unknown"

    cv2.drawContours(image, [approx], -1, (0,0,255), 3)
    x = approx.ravel()[0]
    y = approx.ravel()[1] - 10
    cv2.putText(image, shape, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,0,255), 3)

cv2.imshow("Contours", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
import cv2

image_path = input("Enter your image path: ")

image = cv2.imread(image_path)


def show_image():
    image_option = int(input("Enter what you want.\n\t*Press 1 for Color image\n\t*Press 2 for Gray image\n\tYour entry: "))

    if image_option == 1:
        cv2.imshow(image_path, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    elif image_option == 2:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        cv2.imshow(image_path, gray)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("You entered wrong input")


def save_image():
    image_name = input("Enter saved image name: ")
    cv2.imwrite(image_name, image)
    print("Image saved successfully")

if image is not None:
    option = int(input("Enter what you want.\n\t*Press 1 for show image\n\t*Press 2 for save image\n\tYour entry: "))
    if option == 1:
        show_image()
    elif option == 2:
        save_image()
    else:
        print("Wrong Input")
else:
    print("Could not load image")
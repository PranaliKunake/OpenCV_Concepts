import cv2
picture = input("Which Image is to change(with format):")
image = cv2.imread(picture)

if image is None:
    print("Image not found...")
else:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    choice = input("Enter 1 to Show image, 2 to Save image, 3 for Both: ")
    match choice:
        case "1":
            img = cv2.imshow("GrayScale Image",gray)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        case "2":
            success = cv2.imwrite("Gray_Image.png",gray)
            if success:
                print("Successfully....")
            else:
                print("Sorry....")
        case "3":
            img = cv2.imshow("GrayScale Image",gray)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            success = cv2.imwrite("Gray_Image.png",gray)
            if success:
                print("Successfully....")
            else:
                print("Sorry....")
        case _:
            print("Invalid.....")

    
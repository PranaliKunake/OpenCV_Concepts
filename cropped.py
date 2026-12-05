import cv2
image = cv2.imread("Image.jpeg")

if image is not None:
    cropped = image[100:200,50:150]

    cv2.imshow("Original",image)
    cv2.imshow("Cropped",cropped)
    cv2.waitKey()
    cv2.destroyAllWindows()
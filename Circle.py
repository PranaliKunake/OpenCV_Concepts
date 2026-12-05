import cv2
image = cv2.imread("Image.jpeg")

if image is None:
    print("Image is not Loaded")
else:
    print("Image is Loaded")
    cv2.circle(image,(400,600),90,(0,0,250),2)
    cv2.imshow("Circle Draw",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
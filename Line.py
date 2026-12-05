import cv2
image = cv2.imread("Image.jpeg")

if image is None:
    print("Image is not Load!..")
else:
    print("Image Loaded...")
    pt1 = (10,200)
    pt2 = (800,200)
    color = (255,0,0)
    cv2.line(image,pt1,pt2,color,2)
    cv2.imshow("Line Draw",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
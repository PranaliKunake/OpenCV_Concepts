import cv2
image = cv2.imread("Image.jpeg")

if image is None:
    print("Image not Loaded!..")
else:
    print("Image Loaded...")
    pt1=(50,200)
    pt2=(200,400)
    color= (255,0,0)
    cv2.rectangle(image,pt1,pt2,color,3)
    cv2.imshow("Rectangle Draw",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
import cv2
image = cv2.imread("Image.jpeg")

if image is None:
    print("Image is not Load...")
else:
    print("Image is Loaded...")
    cv2.putText(image,"Pranali Kunake...",(500,600),cv2.FONT_HERSHEY_SCRIPT_COMPLEX,1.2,(255,0,0),2)
    cv2.imshow("Adding Text",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

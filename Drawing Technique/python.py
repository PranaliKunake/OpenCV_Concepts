import cv2

image = cv2.imread("image.jpeg")

if image is None:
    print("Image not found...")
else:
    print("Image is Loaded...")
    choice = input("Enter \n1 Add Line\n2 Add Circle\n2 Add Rectangle\n3 Add Text\n Choice: ")
    match choice:
        case "1":
            print("Adding Line...")
            pt1 = (10,200)
            pt2 = (800,200)
            color = (255,0,0)
            cv2.line(image,pt1,pt2,color,2)
            cv2.imshow("Line Draw",image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        case "2":
            print("Adding Circle...")
            cv2.circle(image,(400,600),90,(0,0,250),2)
            cv2.imshow("Circle Draw",image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        case "3":
            pt1=(50,200)
            pt2=(200,400)
            color= (255,0,0)
            cv2.rectangle(image,pt1,pt2,color,3)
            cv2.imshow("Rectangle Draw",image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        case "4":
            cv2.putText(image,"Pranali Kunake...",(500,600),cv2.FONT_HERSHEY_SCRIPT_COMPLEX,1.2,(255,0,0),2)
            cv2.imshow("Adding Text",image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        case _:
            print("Invalid.....")
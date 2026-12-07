import cv2 
image = cv2.imread("Picture.jpeg")

blurred = cv2.medianBlur(image,11)

cv2.imshow("Original",image)
cv2.imshow("Cleaned Image", blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()
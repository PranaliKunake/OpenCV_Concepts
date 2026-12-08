import cv2
image = cv2.imread("Picture.jpeg",cv2.IMREAD_GRAYSCALE)

edges = cv2.Canny(image,50,150)

cv2.imshow("Original Image",image)
cv2.imshow("Outline Image",edges)

cv2.waitKey(0)
cv2.destroyAllWindows()
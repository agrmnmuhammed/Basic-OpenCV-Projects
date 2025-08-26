import cv2
img = cv2.imread("klon.jpg")
cv2.namedWindow("Klon",cv2.WINDOW_NORMAL)

img=cv2.resize(img,(2000,2000))

cv2.imshow("Klon",img)
cv2.waitKey(0)
cv2.destroyAllWindows()


import cv2 
import numpy as np 

image=cv2.pyrUp(cv2.imread("esra.png"))
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
blur=cv2.GaussianBlur(gray,(5,3),0)
canny=cv2.Canny(blur,50,101)


cv2.imshow("Original picture",image)
cv2.imshow("Blured images",blur)
cv2.imshow("Kenarlari cikarilmis resim",canny)
cv2.waitKey(0)
cv2.destroyAllWindows()
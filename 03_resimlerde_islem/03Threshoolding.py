import cv2 
import numpy as np 

img=cv2.imread("deniz.png",0)
image=cv2.pyrDown(img)
resim=cv2.pyrDown(image)
ret,thresh1=cv2.threshold(resim,127,255,cv2.THRESH_BINARY)
ret,thresh2=cv2.threshold(resim,127,255,cv2.THRESH_BINARY_INV)
ret,thresh3=cv2.threshold(resim,127,255,cv2.THRESH_TRUNC)
ret,thresh4=cv2.threshold(resim,127,255,cv2.THRESH_TOZERO)
cv2.imshow("Original",resim)
cv2.imshow("Thresh binary",thresh1)
cv2.imshow("Thresh binary INV",thresh2)
cv2.imshow("Thresh trunc",thresh3)
cv2.imshow("Thresh tozero",thresh4)
cv2.waitKey(0)
cv2.destroyAllWindows()
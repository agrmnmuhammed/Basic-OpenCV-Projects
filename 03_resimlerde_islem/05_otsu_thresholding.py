import cv2
import numpy as np 

image=cv2.imread("klon.jpg",0)

resim=cv2.pyrDown(image)

#simple thresholding
ret,thresh1=cv2.threshold(resim,127,255,cv2.THRESH_BINARY)

#OTSU THRESHOLDING
ret2,thresh2=cv2.threshold(resim,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)

cv2.imshow("Original picture",resim)
cv2.imshow("SİMPLE THRESHOLDİNG",thresh1)
cv2.imshow("Outsu Thresholding",thresh2)
cv2.waitKey(0)
cv2.destroyAllWindows()

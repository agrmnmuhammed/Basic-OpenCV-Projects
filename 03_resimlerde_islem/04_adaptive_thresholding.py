import cv2 
import numpy as np 

img=cv2.imread("dag.png",0)
image=cv2.pyrDown(img)
resim=cv2.pyrDown(image)
resim2=cv2.blur(resim,(5,5))
#simple thresholding
ret,thresh1=cv2.threshold(resim,127,255,cv2.THRESH_BINARY)
 #adaptive thresholding
thresh2=cv2.adaptiveThreshold(resim,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,11,3)
thresh3=cv2.adaptiveThreshold(resim,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY,11,3)


cv2.imshow("Original picture",resim)
cv2.imshow("Simple Thresholding",thresh1)
cv2.imshow("ADAPTIVE MEAN Thresholding",thresh2)
cv2.imshow("ADAPTIVE GAUİSAN Thresholding",thresh3)
cv2.imshow("Blurlu resim",resim2)



cv2.waitKey(0)
cv2.destroyAllWindows()
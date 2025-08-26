import cv2 
import numpy as np 

img=cv2.imread("mami.png")
kernel=np.ones((3,3),"uint8")
erotion=cv2.erode(img,kernel,iterations=1)
dilation=cv2.dilate(erotion,kernel,iterations=1)
tophat=cv2.morphologyEx(img,cv2.MORPH_TOPHAT,kernel)
opening=cv2.morphologyEx(img,cv2.MORPH_OPEN,kernel)
closing=cv2.morphologyEx(opening,cv2.MORPH_CLOSE,kernel)
gradian=cv2.morphologyEx(img,cv2.MORPH_GRADIENT,kernel)
blackhat=cv2.morphologyEx(img,cv2.MORPH_BLACKHAT,kernel)

cv2.imshow("resimim",img)
cv2.imshow("her ikisi",dilation)
cv2.imshow("MorphologyEX",opening)
cv2.imshow( "Closing Picture",closing)
cv2.imshow("Gradien picture",gradian)
cv2.imshow("Tophat picture",tophat)
cv2.imshow("Blackhat",blackhat)
cv2.waitKey(0)
cv2.destroyAllWindows()
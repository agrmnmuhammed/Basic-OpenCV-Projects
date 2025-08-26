import cv2 
import numpy as np 

img=cv2.imread("klon.jpg")

dikdortgen=cv2.rectangle(img,(300,200),(500,50),(90,0,200),5)
cv2.imshow("kesilmis dikdortgen",dikdortgen)

cv2.waitKey(0)
cv2.destroyAllWindows()
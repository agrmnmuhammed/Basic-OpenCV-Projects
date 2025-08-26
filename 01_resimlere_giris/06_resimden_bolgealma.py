import cv2
import numpy as np 

img=cv2.imread("klon.jpg")

kesit=img[0:180,0:180]

#cv2.imshow("Kesilmis Goruntum",kesit)

img[180:360,180:360]=kesit
#img[:,:,2]=195

img[14:156,23:253]=(123,0,167)

cv2.imshow("Orjinal Goruntum",img)

cv2.waitKey(0)
cv2.destroyAllWindows() 
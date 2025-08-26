import cv2
import numpy as np

img=np.zeros((400,540,3),dtype="uint8")

cv2.line(img,(300,0),(0,500),(0,0,255),5)


cv2.circle(img,(150,150),80,(30,34,155),4)
cv2.putText(img,"Muhammed Agirman",(180,290),cv2.FONT_HERSHEY_DUPLEX,1,(0,255,0),1)
cv2.imshow("Circle text and line",img)

cv2.waitKey(0)
cv2.destroyAllWindows()


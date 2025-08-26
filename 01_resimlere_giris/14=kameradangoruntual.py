import cv2
import numpy as np 

video=cv2.VideoCapture(0)
                    
while True:
    ret,goruntu=video.read()
    cv2.imshow("KAYIT",goruntu)
    if cv2.waitKey(30) & 0xFF ==ord("q"):
        break
video.release()


cv2.waitKey(0)
cv2.destroyAllWindows()
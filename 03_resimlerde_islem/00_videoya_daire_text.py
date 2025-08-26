import cv2
import numpy as np

kamera=cv2.VideoCapture(0)

while True:
    ret,goruntu=kamera.read()

    cv2.rectangle(goruntu,(200,400),(500,100),(255,56,145),4)
    cv2.line(goruntu,(0,300),(200,50),(130,23,233),4)
    cv2.circle(goruntu,(200,168),25,(12,45,243),12)
    cv2.imshow("Goruntu",goruntu)

    if cv2.waitKey(10) & 0xFF==ord("q"):
        break

kamera.release()
cv2.destroyAllWindows()

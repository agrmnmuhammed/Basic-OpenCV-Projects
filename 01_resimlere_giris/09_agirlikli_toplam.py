import cv2 
import numpy as np

klon=cv2.imread("klon.jpg")
turkan=cv2.imread("turkan.jpg")

cv2.imshow("KLON",klon)
cv2.imshow("Turkan Soray",turkan)

print(klon[40,99])
print(turkan[180,223])

 
agirliklitoplam=klon[40,99]+turkan[180,223]
print(agirliklitoplam)
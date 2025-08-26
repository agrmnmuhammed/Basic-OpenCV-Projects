import cv2
import numpy as np

img=cv2.imread("klon.jpg")
aynalananResim=cv2.copyMakeBorder(img,150,150,160,160,cv2.BORDER_REFLECT)
uzatilanresim=cv2.copyMakeBorder(img,190,190,120,120,cv2.BORDER_REPLICATE)
tekrarlananresim=cv2.copyMakeBorder(img,300,300,100,100,cv2.BORDER_WRAP)
cerceve_resim=cv2.copyMakeBorder(img,40,40,40,40,cv2.BORDER_CONSTANT,(255,60,65))

cv2.imshow("NORMAL KLON RESMI",img)
cv2.imshow("Aynalanan goruntum",aynalananResim)
cv2.imshow("Uzatilan Goruntum",uzatilanresim)
cv2.imshow("Tekrarlanan Resim",tekrarlananresim)
cv2.imshow("Cerceveli Resim",cerceve_resim)
cv2.waitKey(0)
cv2.destroyAllWindows()

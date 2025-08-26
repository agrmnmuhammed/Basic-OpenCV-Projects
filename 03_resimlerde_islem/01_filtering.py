import cv2
import numpy as np 
#MEAN FILTER(ortalama)
resim=cv2.imread("gurultu.png")

gurultusuz=cv2.blur(resim,(3,3))
cv2.imshow("Blurlu resim",resim)
cv2.imshow("Duzeltilmis 3*3 Resim",gurultusuz)
gurultusuz2=cv2.blur(resim,(6,6))
cv2.imshow("Dzueltilmis 6*6 Resim",gurultusuz2)

#MEDIAN FILTER


medianfilter=cv2.medianBlur(resim,3)
medianfilter2=cv2.medianBlur(resim,7)
cv2.imshow("FILTRESİZ ORIGINAL",resim)
cv2.imshow("MEDIAN FILTRELI 3*3",medianfilter)
cv2.imshow("MEDIAN FILTRELI 7*7",medianfilter2)
cv2.waitKey(0)
cv2.destroyAllWindows() 

gaus=cv2.GaussianBlur(resim,(3,3),0)
gaus1=cv2.GaussianBlur(resim,(5,5),0)
gaus2=cv2.GaussianBlur(resim,(7,7),0)

cv2.imshow("Original picture",resim)
cv2.imshow("3*3 Gausian filter",gaus)
cv2.imshow("5*5 Gausian filter",gaus1)
cv2.imshow("7*7 gausian filter",gaus2)

cv2.waitKey(0)
cv2.destroyAllWindows() 
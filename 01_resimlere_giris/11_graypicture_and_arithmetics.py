import cv2
import numpy as np

image=cv2.imread("turkan.jpg")

grayimage=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

yukseklik,genislik,kanalsayisi = image.shape
print("Original",yukseklik,genislik,kanalsayisi)

yukseklikgri,genislikgri = grayimage.shape

print("Gri Resim",yukseklikgri,genislikgri)
cv2.imshow("Original Picture",image)
cv2.imshow("Gray Picture",grayimage)

cv2.waitKey(0)
cv2.destroyAllWindows()


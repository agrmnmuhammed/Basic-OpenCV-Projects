import cv2
import numpy as np

resim=cv2.imread("turkan.jpg")

ikikatbuyuk=cv2.pyrUp(resim)
ikikatkucuk=cv2.pyrDown(resim)

cv2.imshow("Original picture",resim)
cv2.imshow("2x picture",ikikatbuyuk)
cv2.imshow("2x Small Picture",ikikatkucuk)

print(ikikatkucuk.shape)
print(resim.shape)
print(ikikatbuyuk.shape)



cv2.waitKey(0)
cv2.destroyAllWindows()
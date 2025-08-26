import cv2
import numpy as np

img=cv2.imread("klon.jpg")
cv2.imshow("RESİM",img)

print(img[(15,40)])

print("Resmin boyutu:"+str(img.size))
print("Resmin Özelliği: ",img.shape)
print("Resmin data tipi: ",(img.dtype))
cv2.waitKey(0)
cv2.destroyAllWindows()
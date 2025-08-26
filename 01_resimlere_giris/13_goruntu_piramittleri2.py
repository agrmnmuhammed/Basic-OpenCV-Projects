import numpy as np,cv2
img=np.zeros((700,800,3),dtype="uint8")
print(img)

cv2.imshow("Resim",img)
cv2.waitKey(0)
cv2.destroyAllWindows() 

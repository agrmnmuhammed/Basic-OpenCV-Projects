import cv2
import numpy as np 

dag=cv2.imread("dag.png")
deniz=cv2.imread("deniz.png")

cv2.imshow("DAG RESMI",dag)
cv2.imshow("Deniz Resmi",deniz)

toplam=cv2.add(dag,deniz)
#cv2.imshow("Birlesmis resim",toplam)

agirliklitoplam=cv2.addWeighted(dag,0.9,deniz,0.1,0)
cv2.imshow("Agirlikli Toplam",agirliklitoplam)
cv2.waitKey(0)
cv2.destroyAllWindows()


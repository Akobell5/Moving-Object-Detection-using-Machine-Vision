import cv2                                           
import imutils                          #to resize 
img = cv2.imread("akobelll.jpg")
resizeImg = imutils.resize(img,width=20)
cv2.imwrite("resizedImage.jpg",resizeImg)

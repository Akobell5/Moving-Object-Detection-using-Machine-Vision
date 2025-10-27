import cv2
img = cv2.imread("akobelll.jpg")
grayImg = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
thresImg = cv2.threshold(grayImg,180,255,cv2.THRESH_BINARY)[1] #you can adjust the threshold value
cv2.imwrite("akobellthresh2.jpg",thresImg)

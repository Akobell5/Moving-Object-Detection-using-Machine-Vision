import cv2 as cv #Please install with PIP: pip install cv2
import numpy as np

key = None
ret = None
Frame1 = None
Frame2 = None
cap = None

def CalculatePercentage(f1,f2):
  res = cv.absdiff(f1,f2)
  res = res.astype(np.uint8)
  resultat = (np.count_nonzero(res) * 100)/ res.size
  return resultat


print('Start')
cap = cv.VideoCapture(0)
ret , Frame1 = cap.read()
cv.waitKey(500)
while True:
  ret , Frame2 = cap.read()
  cv.imshow('Window',Frame2)
  if (CalculatePercentage(Frame1,Frame2)) >= 90:
    print('Motion detected')
  key = cv.waitKey(500)
  if key == (ord('q')):
    break
  Frame1 = Frame2
cv.destroyAllWindows()
cap.release()
print('THE END')

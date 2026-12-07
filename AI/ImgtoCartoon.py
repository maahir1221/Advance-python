import cv2
import matplotlib.pyplot as plt

img = cv2.imread("OIP.jpeg")

# Convert to cartoon
cartoon=cv2.stylization(img ,sigma_s=1 ,sigma_r=1)
cv2.imshow("Original Image", img)
cv2.imshow("Cartoon Image", cartoon)
cv2.imwrite("cartoon.jpeg", cartoon)

cv2.waitKey(0)
cv2.destroyAllWindows()
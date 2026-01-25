import cv2
import matplotlib.pyplot as plt

image = "Coding Image.jpg"
image = cv2.imread(image)

image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
height, width, __ = image.shape

cv2.arrowedLine(image_rgb, (110 , 5), (110 , height - 5), (255, 255, 255), 15, tipLength = 0.04)
cv2.putText(image_rgb, f"{height}px", (130 ,height // 2), cv2.FONT_HERSHEY_SIMPLEX, 5, (255, 255, 0), 10, cv2.LINE_AA)
cv2.arrowedLine(image_rgb,  (5, height - 110), (width - 5 , height - 110), (255, 255, 255), 15, tipLength = 0.02)
cv2.putText(image_rgb, f"{width}px", (width // 2, height - 150), cv2.FONT_HERSHEY_SIMPLEX, 5, (255, 255, 0), 10, cv2.LINE_AA)


plt.imshow(image_rgb)
plt.show()


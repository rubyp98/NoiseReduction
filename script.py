import cv2
import numpy as np 
import matplotlib.pyplot as plt

original = cv2.imread('/Users/rubypham/Desktop/School/CSC515/Module5/handwrittennote.jpg')

(thresh, binary_img) = cv2.threshold(original, 127, 255, cv2.THRESH_BINARY)

kernel = np.ones((9,9), np.uint8)

erosion = cv2.erode(binary_img, kernel, iterations = 1)

dilation = cv2.dilate(binary_img, kernel, iterations = 1)

opening = cv2.morphologyEx(binary_img, cv2.MORPH_OPEN, kernel)

closing = cv2.morphologyEx(binary_img, cv2.MORPH_CLOSE, kernel)

titles = ['Original Image', 'Binary Image', 'Erosion', 'Dilation', 'Opening', 'Closing']
images = [original, binary_img, erosion, dilation, opening, closing]

for i in range(6):
    plt.subplot(2, 3, i+1), plt.imshow(images[i], 'gray')
    plt.title(titles[i])
    plt.xticks([]), plt.yticks([])

plt.show()

import cv2
import numpy as np
import matplotlib.pyplot as plt
def display_image(title,image):
    plt.figure(figsize = (8,8))
    if len(image.shape) == 2:
     plt.imshow(image, cmap = 'gray')
    else:
     plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.axis('off')
    plt.show()
def interactive_edge_detection(image_path):
    image = cv2.imread(image_path)
    if image is None:
     print('Error')
     return
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    display_image('Original Grayscale Image',gray_image)
    print('Select an option')
    print('1. Canny Edge Detecttion')
    print('2. Laplacian Edge Detecttion')
    print('3. Median Filtering')
    print('4. Exit')
    while True:
     choice = input('Enter your choice 1-4')
     if choice == '1':
      print('Adjust thresholds for Canny default 100 and 200')
      lower = int(input('Enter lower threshold'))
      upper = int(input('Enter upper threshold'))
      edges = cv2.Canny(gray_image, lower, upper)
      display_image('Canny Age Detection', edges)
     elif choice == '2':
      laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
      display_image('Laplacian Age Deection', np.abs(laplacian).astype(np.uint8))
     elif choice == '3':
      print('Adjust kernel size for median filtering must be on by default size')
      kernel_size = int(input('Enter kernel size (Odd number)'))
      median_filtered = cv2.medianBlur(image, kernel_size)
      display_image('Median Filtered Image', median_filtered)
     elif choice == '4':
      print('Exitting ')
      break
     else:
      print('Invalid choice')
interactive_edge_detection('example (2).jpg')
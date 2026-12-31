import cv2
import numpy as np

# Read the image
img = cv2.imread("images.jpg")

if img is None:
    print("Image not found")
else:
    # Display original image
    cv2.imshow("Original Image", img)

    # Create kernel
    kernel = np.ones((5, 5), np.uint8)

    # Apply erosion
    erode = cv2.erode(img, kernel, iterations=1)

    # Display eroded image
    cv2.imshow("Eroded Image", erode)

    # Save the eroded image
    cv2.imwrite("eroded.jpg", erode)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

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

    # Apply dilation
    dilate = cv2.dilate(img, kernel, iterations=1)

    # Display dilated image
    cv2.imshow("Dilated Image", dilate)

    # Save the dilated image
    cv2.imwrite("dilated.jpg", dilate)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

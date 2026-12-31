import cv2

# Read the image
img = cv2.imread("images.jpg")

# Check whether image is loaded
if img is None:
    print("Image not found")
else:
    # Display original image
    cv2.imshow("Original Image", img)

    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply histogram equalization
    equalized = cv2.equalizeHist(gray)

    # Display equalized image
    cv2.imshow("Histogram Equalized Image", equalized)

    # Save the equalized image
    cv2.imwrite("equalized.jpg", equalized)

    # Wait for key press
    cv2.waitKey(0)

    # Close all windows
    cv2.destroyAllWindows()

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

    # Apply Canny Edge Detection
    edges = cv2.Canny(gray, 100, 200)

    # Display outline image
    cv2.imshow("Canny Edge Detection", edges)

    # Save the outline image
    cv2.imwrite("outline.jpg", edges)

    # Wait for key press
    cv2.waitKey(0)

    # Close all windows
    cv2.destroyAllWindows()

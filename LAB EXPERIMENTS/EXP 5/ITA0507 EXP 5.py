import cv2
import matplotlib.pyplot as plt

# Read the image
img = cv2.imread("images.jpg")

if img is None:
    print("Image not found")
else:
    # Calculate and display color histograms
    colors = ['b', 'g', 'r']

    for i in range(3):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])
        plt.plot(hist, color=colors[i])

    plt.title("Color Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")
    plt.show()

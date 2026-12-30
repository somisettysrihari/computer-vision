import cv2

# Read the input image
image = cv2.imread("sample.jpg")

# Convert to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply Canny edge detection (thresholds: 100 and 200)
edges = cv2.Canny(gray_image, 100, 200)

# Display the images
cv2.imshow("Original Image", image)
cv2.imshow("Edge Detected Image", edges)

cv2.waitKey(0)
cv2.destroyAllWindows()

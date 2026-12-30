import cv2

# Read the input image
image = cv2.imread("sample.jpg")

# Apply Gaussian Blur with a (15, 15) kernel
blurred_image = cv2.GaussianBlur(image, (15, 15), 0)

# Display the images
cv2.imshow("Original Image", image)
cv2.imshow("Blurred Image", blurred_image)

cv2.waitKey(0)
cv2.destroyAllWindows()

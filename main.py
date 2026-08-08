import cv2
import easyocr

# --------------------------------
# 1. Open and Read Image
# --------------------------------

# image = cv2.imread("images/R4.jpg")
image = cv2.imread("images/sample.webp") 

if image is None:
    print("Image not found!")
    exit()

print("Image loaded successfully!")
print("Image Shape:", image.shape)


# --------------------------------
# 2. Image Preprocessing
# --------------------------------

# Convert to Grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Noise Reduction
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Thresholding
_, thresh = cv2.threshold(
    blur,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)


# --------------------------------
# 3. EasyOCR Text Detection
# --------------------------------

ocr_reader = easyocr.Reader(['en'])

result = ocr_reader.readtext(image)
result = ocr_reader.readtext(image)

print("Detected Text:")
print(result)
print("****************************************************************************************************")

for detection in result:
    bbox = detection[0]
    text = detection[1]
    confidence = detection[2]

    print("Text:", text,"   -->  Confidence:", confidence)
    # print("Confidence:", confidence)
    # print("Bounding Box:", bbox)
   

print("****************************************************************************************************")

# --------------------------------
# 4. Display Images
# --------------------------------

cv2.imshow("Original Image", image)
cv2.imshow("Grayscale Image", gray)
cv2.imshow("Blur Image", blur)
cv2.imshow("Threshold Image", thresh)

cv2.waitKey(0)
cv2.destroyAllWindows()
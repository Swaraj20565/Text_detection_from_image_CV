# 🔎 Text Detection from Image using Python

A Computer Vision project that detects and recognizes text from an image using **Python, OpenCV, and EasyOCR**.

## 🚀 Project Overview

This project takes an input image and uses **EasyOCR** to detect and recognize text present in the image.

The system also performs basic image preprocessing using OpenCV before the OCR process.

## 🛠️ Technologies Used

* 🐍 Python
* 👁️ OpenCV
* 🔍 EasyOCR
* 🔥 PyTorch
* 🔢 NumPy

## 🔄 Project Workflow

```text
Input Image
     ↓
Read Image using OpenCV
     ↓
Image Preprocessing
     ↓
Grayscale Conversion
     ↓
Gaussian Blur
     ↓
Otsu Thresholding
     ↓
EasyOCR
     ↓
Text Detection & Recognition
     ↓
Detected Text + Confidence Score
```

## 📌 Image Preprocessing

### 1. Grayscale Conversion

Converts the color image into a grayscale image.

```python
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
```

### 2. Noise Reduction

Gaussian Blur is used to reduce small unwanted noise.

```python
blur = cv2.GaussianBlur(gray, (5, 5), 0)
```

### 3. Thresholding

Otsu's thresholding is used to create a binary image.

```python
_, thresh = cv2.threshold(
    blur,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)
```

## 🔍 Text Detection with EasyOCR

EasyOCR is used to detect and recognize text from the image.

```python
ocr_reader = easyocr.Reader(['en'])

result = ocr_reader.readtext(image)
```

Each detection provides:

* 📍 Bounding box coordinates
* 📝 Detected text
* 📊 Confidence score

## 📊 Example Result

The model successfully detected:

```text
SCIENCE
Confidence: 99.88%

Textbook for Class VIII
Confidence: 96.93%
```

## 📁 Project Structure

```text
Text_Detection/
│
├── images/
│   └── sample.webp
│
├── output/
│
├── env/
│
├── main.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Swaraj20565/Text_detection_from_image_CV.git
```

### 2. Navigate to the Project

```bash
cd Text_detection_from_image_CV
```

### 3. Create Virtual Environment

```bash
python -m venv env
```

### 4. Activate Virtual Environment

**Windows:**

```bash
env\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Run the Project

```bash
python main.py
```

## 🎯 Learning Outcomes

Through this project, I learned:

* How to read images using OpenCV
* Basic image preprocessing
* Grayscale conversion
* Noise reduction
* Otsu thresholding
* Text detection using EasyOCR
* Text recognition
* Bounding box coordinates
* Confidence scores

## 🔮 Future Improvements

* Draw bounding boxes around detected text
* Display detected text directly on the image
* Save the processed output image
* Add support for multiple languages
* Extend the project to real-time camera text detection

## 🔗 GitHub

**Repository:**
https://github.com/Swaraj20565/Text_detection_from_image_CV

---

⭐ If you find this project useful, feel free to explore the repository and follow my Computer Vision learning journey.

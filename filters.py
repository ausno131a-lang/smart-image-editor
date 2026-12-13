
import cv2

# 1. 흑백 변환
def grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 2. 밝기 증가
def brightness(image):
    return cv2.convertScaleAbs(image, alpha=1, beta=50)

# 3. 블러 효과
def blur(image):
    return cv2.GaussianBlur(image, (15, 15), 0)

# 4. 윤곽선 검출
def edge_detection(image):
    gray = grayscale(image)
    return cv2.Canny(gray, 100, 200)

# 5. 스케치 효과
def sketch(image):
    gray = grayscale(image)
    inverted = cv2.bitwise_not(gray)
    blurred = cv2.GaussianBlur(inverted, (21, 21), 0)
    return cv2.divide(gray, 255 - blurred, scale=256)

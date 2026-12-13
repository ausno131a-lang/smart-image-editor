import cv2
import matplotlib.pyplot as plt

# 이미지 불러오기
image = cv2.imread("sample.jpg")

# 이미지 불러오기 성공 여부 확인
if image is None:
    print("이미지를 불러올 수 없습니다.")
else:
    print("이미지 불러오기 성공!")

    # BGR을 RGB로 변환
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # 이미지 화면에 출력
    plt.imshow(image_rgb)
    plt.title("Original Image")
    plt.axis("off")
    plt.show()

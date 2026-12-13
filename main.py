
import cv2
import matplotlib.pyplot as plt
import filters
import os

# 원본 이미지 불러오기
image = cv2.imread("sample.jpg")

if image is None:
    print("이미지를 불러올 수 없습니다.")
    exit()

# 결과 저장 폴더 생성
os.makedirs("results", exist_ok=True)

# 이미지 출력 함수
def show_image(img, title):
    if len(img.shape) == 2:
        plt.imshow(img, cmap="gray")
    else:
        plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

    plt.title(title)
    plt.axis("off")

# 프로그램 반복 실행
while True:
    print("\n==============================")
    print("     SMART IMAGE EDITOR")
    print("==============================")
    print("1. Grayscale")
    print("2. Brightness")
    print("3. Blur")
    print("4. Edge Detection")
    print("5. Pencil Sketch")
    print("0. Exit")
    print("==============================")

    choice = input("Select a filter (0-5): ")

    if choice == "1":
        result = filters.grayscale(image)
        name = "Grayscale"

    elif choice == "2":
        result = filters.brightness(image)
        name = "Brightness"

    elif choice == "3":
        result = filters.blur(image)
        name = "Blur"

    elif choice == "4":
        result = filters.edge_detection(image)
        name = "Edge_Detection"

    elif choice == "5":
        result = filters.sketch(image)
        name = "Pencil_Sketch"

    elif choice == "0":
        print("Program closed.")
        break

    else:
        print("Invalid choice. Try again.")
        continue

    # 원본과 편집 이미지 비교
    plt.figure(figsize=(12, 6))

    plt.subplot(1, 2, 1)
    show_image(image, "Original Image")

    plt.subplot(1, 2, 2)
    show_image(result, name)

    plt.tight_layout()
    plt.show()

    # 편집 이미지 저장
    save = input("Save image? (y/n): ")

    if save.lower() == "y":
        filename = "results/" + name + ".jpg"

        if cv2.imwrite(filename, result):
            print("Image saved:", filename)
        else:
            print("Failed to save image.")


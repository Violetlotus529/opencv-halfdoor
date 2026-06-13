from pathlib import Path
import cv2

INPUT_FILE = Path("input/sample.jpg")
OUTPUT_FILE = Path("output/cropped_gap.jpg")

def load_image(image_path):
    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(f"画像が読み込めせん: {image_path}")
    
    return image

def crop_roi(image):
    # 仮の値（後で調整する）
    y1 = 100
    y2 = 300
    x1 = 200
    x2 = 400

    roi = image[y1:y2, x1:x2]

    return roi

def save_image(image, output_path):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), image)

def main():
    image = load_image(INPUT_FILE)
    roi = crop_roi(image)
    save_image(roi, OUTPUT_FILE)

if __name__ == "__main__":
    main()
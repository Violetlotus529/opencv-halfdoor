from pathlib import Path
import cv2

INPUT_FILE = Path("input/sample.jpg")
OUTPUT_FILE = Path("output/measure_gap.jpg")

def load_image(image_path):
    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(f"画像を読み込めませんでした: {image_path}")
    
    return image

def crop_roi(image):
    # 仮の座標
    y1 = 100
    y2 = 300
    x1 = 200
    x2 = 400

    roi = image[y1:y2, x1:x2]

    return roi

def convert_to_gray(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return gray

def convert_to_binary(gray):
    threshold_value = 80
    max_value = 255

    _, binary = cv2.threshold(
        gray,
        threshold_value,
        max_value,
        cv2.THRESH_BINARY_INV
    )

    return binary

def find_gap_contours(binary):
    contours, _ = cv2.findContours(
        binary,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    return contours

def measure_gap_area(contours):
    total_area = 0

    for contour in contours:
        area = cv2.contourArea(contour)
        total_area += area

    return total_area

def draw_result(image, contours, gap_area):
    result_image = image.copy()

    cv2.drawContours(
        result_image,
        contours,
        -1,
        (0, 255, 0),
        2
    )

    cv2.putText(
        result_image,
        f"gap_area: {gap_area}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    return result_image

def save_image(image, output_path):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), image)

def main():
    image = load_image(INPUT_FILE)
    roi = crop_roi(image)
    gray = convert_to_gray(roi)
    binary = convert_to_binary(gray)
    contours = find_gap_contours(binary)
    gap_area = measure_gap_area(contours)
    result_image = draw_result(roi, contours, gap_area)
    save_image(result_image, OUTPUT_FILE)

if __name__ == "__main__":
    main()
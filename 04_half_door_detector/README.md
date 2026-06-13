# 04_half_door_detector 設計書
```python
from pathlib import Path
import csv
import cv2

INPUT_FILE = Path("input/sample.jpg")
OUTPUT_IMAGE = Path("output/result.jpg")
OUTPUT_CSV = Path("output/result.csv")

AREA_THRESHOLD = 3000


def load_image(image_path):
    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(f"画像を読み込めません: {image_path}")

    return image


def crop_roi(image):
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


def judge_half_door(gap_area):
    if gap_area >= AREA_THRESHOLD:
        return "OPEN"
    else:
        return "CLOSED"


def draw_result(image, contours, gap_area, result):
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
        f"result: {result}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    cv2.putText(
        result_image,
        f"gap_area: {gap_area}",
        (10, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    return result_image


def save_image(image, output_path):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), image)


def save_csv(output_path, result, gap_area):
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["result", "gap_area", "threshold"])
        writer.writerow([result, gap_area, AREA_THRESHOLD])


def main():
    image = load_image(INPUT_FILE)
    roi = crop_roi(image)
    gray = convert_to_gray(roi)
    binary = convert_to_binary(gray)
    contours = find_gap_contours(binary)
    gap_area = measure_gap_area(contours)
    result = judge_half_door(gap_area)
    result_image = draw_result(roi, contours, gap_area, result)

    save_image(result_image, OUTPUT_IMAGE)
    save_csv(OUTPUT_CSV, result, gap_area)


if __name__ == "__main__":
    main()
```
## 概要

測定した隙間面積を基準値と比較し、全閉 / 半ドアを判定する。

この工程で、画像処理結果を最終判定に変換する。

---

## 目的
```
隙間面積から OPEN / CLOSED を判定する
```
---
## 処理フロー
```
input/sample.jpg
↓
画像読み込み
↓
ROI切り出し
↓
グレースケール化
↓
二値化
↓
輪郭検出
↓
面積測定
↓
閾値判定
↓
結果描画
↓
result.jpg 保存
↓
result.csv 保存
```
---
## 入力ファイル
```
input/sample.jpg
```
---
## 出力ファイル
```
output/result.jpg
output/result.csv
```
---
## ディレクトリ構成
```
opencv-halfdoor/
├── input/
│   └── sample.jpg
├── output/
│   ├── result.jpg
│   └── result.csv
└── 04_half_door_detector/
    ├── main.py
    └── README.md
```
---
## 使用ライブラリ
```
pathlib
OpenCV
csv
```
---
## 定数
```
INPUT_FILE      : 入力画像
OUTPUT_IMAGE    : 判定画像の保存先
OUTPUT_CSV      : 判定結果CSVの保存先
AREA_THRESHOLD  : 半ドア判定の基準値
```
---
## 関数一覧
|     関数名         | 役割                     |
|-------------------|-------------------------|
|load_image()       |入力画像を読み込む          |
|crop_roi()         |ドア隙間部分を切り出す       |
|convert_to_gray()  |ROI画像をグレースケール化する |
|convert_to_binary()|グレースケール画像をニ値化する |
|find_gap_contours()|隙間領域の輪郭を検出する      |
|measure_gap_area() |隙間面積を計算する           |
|judge_half_door()  |面積からOPEN/CLOSEDを判定する|
|draw_result()      |判定結果を画像に描画する      |
|save_image()       |判定画像を保存する           |
|save_csv()         |判定結果をCSV保存する        |
|main()             |全体の処理順序を管理する      |
---
## judge_half_door(gap_area)
### 目的
隙間面積を基準値と比較し、判定結果を返す。
### 引数
```
gap_area : 測定した隙間面積
```
### 戻り値
```
result : OPEN または CLOSED
```
### 判定条件
```
gap_area >= AREA_THRESHOLD → OPEN
gap_area <  AREA_THRESHOLD → CLOSED
```
---
## draw_result(image, contours, gap_area, result)
### 目的
検出輪郭、隙間面積、判定結果を画像に描画する。
### 引数
```
image    : 描画対象画像
contours : 検出された輪郭一覧
gap_area : 測定した隙間面積
result   : 判定結果
```
### 戻り値
```
result_image : 描画済み画像
```
### 処理内容
```
輪郭を描画する
gap_area を描画する
OPEN / CLOSED を描画する
```
---
## save_csv(output_path, result, gap_area)
### 目的
判定結果をCSVに保存する。
### 出力内容
```
result,gap_area
OPEN,4280
```
### 処理内容
```
CSVヘッダーへ書き込む
判定結果を書き込む
測定値を書き込む
```
---
## main()
### 目的
処理全体の流れを管理する
### 処理内容
```
1. 画像を読み込む
2. ROIを切り出す
3. グレースケール化する
4. 二値化する
5. 輪郭を検出する
6. 面積を測定する
7. OPEN / CLOSED を判定する
8. 結果を描画する
9. 画像を保存する
10. CSVを保存する
```
---
## データの流れ
```
input/sample.jpg
↓
load_image()
↓
image
↓
crop_roi()
↓
roi
↓
convert_to_gray()
↓
gray
↓
convert_to_binary()
↓
binary
↓
find_gap_contours()
↓
contours
↓
measure_gap_area()
↓
gap_area
↓
judge_half_door()
↓
result
↓
draw_result()
↓
result_image
↓
save_image()
↓
output/result.jpg
↓
save_csv()
↓
output/result.csv
```
---
## 重要概念
### 1.閾値判定
測定した面積を基準値を比較する。
```
面積が大きい = 隙間が大きい = 半ドア
面積が小さい = 隙間が小さい = 全閉
```
---
### 2.AREA_THRESHOLD
OPEN / CLOSED を分ける基準値。
最初は仮でよい。
実画像を複数枚試して、後から調整する。
---
### 3.判定結果
```
OPEN   : 半ドア
CLOSED : 全閉
```
---
### 4.CSV出力の目的
画像だけでは後から比較しにくい。
CSVに残すことで、
```
画像名
判定結果
隙間面積
閾値
```
を後から確認できる。
---
## 成功条件
```
output/result.jpg が作成される
output/result.csv が作成される
画像に OPEN / CLOSED が表示される
CSVに判定結果と隙間面積が保存される
```

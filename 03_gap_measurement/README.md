# 03_gap_measurement 設計書

## 概要

二値化画像から隙間領域を検出し、面積や幅を計測する。

この工程では、画像を「見た目」ではなく「数値」として扱える状態にする。

---
```python
from pathlib import Path
import cv2

INPUT_FILE = Path("input/sample.jpg")
OUTPUT_FILE = Path("output/measured_gap.jpg")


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
```

## 目的

```
黒い隙間領域を検出し、面積を数値化する
```
## 処理フロー
```
input/sample.jpg
↓
画像読み込み
↓
ROi切り出し
↓
グレースケール化
↓
二値化
↓
黒領域検出
↓
面積測定
↓
output/measured_gap.jpg
```
## 入力ファイル
```
input/sample.jpg
```
## 出力ファイル
```
output/measured_gap.jpg
```
## ディレクトリ構成
```
opencv-halfdoor/
├── input/
│   └── sample.jpg
├── output/
│   └── measured_gap.jpg
└── 03_gap_measurement/
    ├── main.py
    └── README.md
```
## 使用ライブラリ
```
pathlib
OpenCV
```
## 定数
```
INPUT_FILE  : 入力画像のパス
OUTPUT_FILE : 測定結果画像の保存先パス
```
## 関数一覧
|      関数名        |          役割            |
|-------------------|-------------------------|
|load_image()       |入力画像を読み込む          |
|crop_roi()         |ドア隙間部分を切り出す      |
|convert_to_gray()  |ROI画像をグレースケール化する|
|convert_to_binary()|グレースケール画像を二値化する|
|find_gap_contours()|隙間領域の輪郭を検出する     |
|measure_gap_area() |隙間領域の輪郭を検出する     |
|draw_result()      |測定結果を画像に描画する     |
|save_image()       |結果画像を保存する          |
|main()             |全体の処理順序を管理する     |
## load_image(image_path)
### 目的
入力画像を読み込む。
### 引数
```
image_path : 読み込む画像ファイルのパス
```
### 戻り値
```
image : 読み込んだカラー画像
```
### 処理内容
```
画像ファイルを読み込む
読み込めなかった場合はエラーにする
```
## crop_roi(image)
### 目的
画像全体からドア隙間だけを切り出す。
### 引数
```
image : 読み込んだカラー画像
```
### 戻り値
```
roi : 切り出した画像
```
### 処理内容
```
y方向とx方向の範囲を指定する
指定した範囲だけを切り出す
```
## convert_to_gray(image)
### 目的
カラー画像をグレースケール画像に変換する。
### 引数
```
image : ROI画像
```
### 戻り値
```
gray : グレースケール画像
```
### 処理内容
```
色の情報を捨てる
明るさ情報だけの画像に変換する
```
## convert_to_binary(gray)
### 目的
グレースケール画像を二値化する。
### 引数
```
gray : グレースケール画像
```
### 戻り値
```
binary : 二値化画像
```
### 処理内容
```
閾値を基準に黒と白へ分ける
黒い隙間を検出しやすい画像にする
```
## find_gap_contours(binary)
### 目的
二値化画像から隙間領域の輪郭を検出する。
### 引数
```
binary : 二値化画像
```
### 戻り値
```
contours : 検出された輪郭一覧
```
### 処理内容
```
白または黒のまとまりを輪郭として検出する
後続処理で面積を測定できる状態にする
```
## measure_gap_area(contours)
### 目的
検出された輪郭の面積を計算する。
### 引数
```
contours : 検出された輪郭一覧
```
### 戻り値
```
gap_area : 隙間領域の面積
```
### 処理内容
```
検出された輪郭ごとの面積を計算する
必要に応じて面積を合計する
```
## draw_result(image, contours, gap_area)
### 目的
検出した隙間領域と測定値を画像に描画する。
### 引数
```
image    : 描画対象画像
contours : 検出された輪郭一覧
gap_area : 測定した隙間面積
```
### 戻り値
```
result_image : 描画済み画像
```
### 処理内容
```
検出した輪郭を画像上に描画する
測定値を画像上に表示する
```
## save_image(image, output_path)
### 目的
結果画像を保存する。
### 引数
```
image       : 保存する画像
output_path : 保存先パス
```
### 戻り値
```
なし
```
### 処理内容
```
出力フォルダを作成する
画像を保存する
```
## main()
### 目的
処理全体の流れを管理する。
### 処理内容
```
1. 画像を読み込む
2. ROIを切り出す
3. グレースケール化する
4. 二値化する
5. 輪郭を検出する
6. 面積を測定する
7. 結果を描画する
8. 保存する
```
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
draw_result()
↓
result_image
↓
save_image()
↓
output/measured_gap.jpg
```
## 重点概念
### 1. 輪郭検出
二値化画像の中から、白または黒のまとまりの境界線を検出する処理
```
白黒画像
↓
まとまりを探す
↓
輪郭として取得する
```
### 2.contours
[contours]は、検出された輪郭の一覧。
```
contours = 輪郭のリスト
```
画像内に複数の黒領域・白領域があれば、複数の輪郭が検出される。
### 3.面積測定
検出した輪郭に対して、面積を計算する。
```
輪郭
↓
面積
↓
隙間の大きさ
```
### 4.なぜ面積を測るのか
半ドア判定では、最終的に以下のように判断したい。
```
隙間面積が小さい → 全閉
隙間面積が大きい → 半ドア
```
そのため、面積を数値化する必要がある。
### 5.boundingRect
輪郭を囲む四角形を取得する処理。
面積だけでなく、隙間の幅や高さを見たい場合に使う。
```
輪郭
↓
概説矩形
↓
x, y, width, height
```
### 6.面積と幅の違い
**面積**
```
隙間全体の大きさを見る
```
**幅**
```
隙間がどれだけ開いているを見る
```
半ドア判定では、まず面積で十分。
必要なら後で幅も使う。
## 実行コマンド
```bash
cd ~/opencv-halfdoor
source .venv/bin/activate
python 03_gap_measurement/main.py
```
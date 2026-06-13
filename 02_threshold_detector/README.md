# 02_threshold_detector 設計書

## 概要

ROI画像をグレースケール化し、二値化画像として保存する。

この工程では、半ドア判定に使う「黒い隙間」を抽出しやすい状態に変換する。

---
```python
from pathlib import Path
import cv2

INPUT_FILE = Path("input/sample.jpg")
OUTPUT_FILE = Path("output/binary_gap.jpg")


def load_image(image_path):
    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(f"画像を読み込めません: {image_path}")

    return image


def crop_roi(image):
    # 仮の座標。01_image_crop と同じ考え方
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
        cv2.THRESH_BINARY
    )

    return binary


def save_image(image, output_path):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), image)


def main():
    image = load_image(INPUT_FILE)
    roi = crop_roi(image)
    gray = convert_to_gray(roi)
    binary = convert_to_binary(gray)
    save_image(binary, OUTPUT_FILE)


if __name__ == "__main__":
    main()
```
---
## 目的

```
カラー画像を白黒の判定用画像に変換する
```
## 処理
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
output/binary_gap.jpg
```
## 入力ファイル
```
input/sample.jpg
```
## 出力ファイル
```
output/binary_gap.jpg
```
## ディレクトリ構成
```
opencv-halfdoor/
├── input/
│   └── sample.jpg
├── output/
│   └── binary_gap.jpg
└── 02_threshold_detector/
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
INPUT_FILE : 入力画像のパス
OUTPUT_FILE : 二値化画像の保存先パス
```
## 関数一覧

| 画像名             | 役割                  |
|-------------------|----------------------|
|load_image()       |入力画像を読み込む       |
|crop_roi()         |ドア隙間部分を切り出す    |
|convert_to_grey()  |ROI画像をグレースケール化する|
|convert_to_binary()|グレースケール画像を二値化 |
|save_image()       |変換後画像を保存する      |
|main()             |全体の処理順序を管理する   |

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
読み込まなかった場合はエラーにする
```
## crop_roi(image)
### 目的
画像全体からドア隙間部分だけを切り出す。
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
### 注意点
```
画像の指定順は y, x
つまり 縦方向, 横方向
```
## convert_to_gray(image)
### 目的
カラー画像をグレースケール画像に変換する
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
BGR形式の画像をグレースケールに変換する
```
### グレースケールとは
```
色をなくし、明るさだけで表現した画像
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
閾値を決まる
閾値よりも明るい部分を白にする
閾値以下の部分を黒にする
```
### 二値化とは
```
画像を黒または白の２種類だけに変換する処理
```
### パラメータ
```
threshold_value : 黒白を分ける基準値
max_value       : 白として扱う値
```
## save_image(image, output_path)
### 目的
二値化画像を保存する。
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
5. 保存する
```
### データの流れ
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
save_image()
↓
output/binary_gap.jpg
```
## 重点概念
### 1.グレースケール
カラー画像は色の情報を持っている。
```
BGR
```
半ドア判定では色そのものより、隙間の暗さを見たい。
そのため、色を捨てて明るさだけに変換する。
### 2.二値化
グレースケール画像は、黒から白までの濃淡を持つ。
```
0   = 黒
255 = 白
```
二値化では、指定した基準で黒か白に分ける。
### 閾値
閾値は、黒と白を分ける境界線。
例:
```
閾値 = 80
```
この場合、
```
80以下 → 黒
81以上 → 白
```
のように分ける。
### 4.なぜ二値化するのか
面積測定をしやすくするため。
カラー画像やグレースケール画像のままだと、隙間の境界線が曖昧。
二値化すると、
```
隙間    = 黒
それ以外 = 白
```
のように扱いやすくなる。

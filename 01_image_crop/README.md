# 01_image_crop 設計書
```python
from pathlib import Path
import cv2

INPUT_FILE = Path("../input/sample.jpg")
OUTPUT_FILE = Path("../output/cropped_gap.jpg")


def load_image(image_path):
    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(f"画像を読み込めません: {image_path}")

    return image


def crop_roi(image):
    # 仮の座標（後で実際の画像に合わせて調整する）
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
```
## 概要

入力画像からドア隙間部分のみを切り出し、別画像として保存する。

半ドア判定 PoC の最初のステップであり、
「見るべき場所だけを抽出する」ことが目的。

---

## 目的

```
画像全体から判定対象領域（ROI）を切り出す
```
## 処理フロー
```
input/sample.jpg
↓
画像読み込み
↓
ROI切り出し
↓
output/cropped_gap.jpg
```
## 入力ファイル
```
input/sample.jpg
```
## 出力ファイル
```
output/cropped_gap.jpg
```
## ディレクトリ構成
```
opencv-halfdoor/
├── input/
│   └── sample.jpg
├── output/
│   └── cropped_gap.jpg
└── 01_image_crop/
    ├── main.py
    └── README.md
```
## 使用ライブラリ
```
from pathlib import Path
import cv2
```
## 定数
```
INPUT_FILE = Path("input/sample.jpg")
OUTPUT_FILE = Path("output/cropped_gap.jpg")
```
## 関数一覧

|関数名       |	役割             |
|------------|-----------------|
|load_image()|	画像を読み込む   |
|crop_roi()	 |指定範囲を切り出す  |
|save_image()|	画像を保存する   |
|main()	     |全体の流れを制御する|

## load_image(image_path)
### 目的
```
画像ファイルを読み込む。
```
### 引数
```
image_path : 読み込む画像ファイルのパス
```
### 戻り値
```
image : 画像データ（NumPy配列）
```
### 処理内容
```
cv2.imread() で画像を読み込む
読み込めなければ FileNotFoundError を発生させる
```
## crop_roi(image)
### 目的
```
画像の一部（ROI）を切り出す。
```
### 引数
```
image : 読み込んだ画像
```
### 戻り値
```
roi : 切り出した画像
```
### 座標
```
y1 = 100
y2 = 300
x1 = 200
x2 = 400
```
### 切り出し処理
```
roi = image[y1:y2, x1:x2]
```
## save_image(image, output_path)
### 目的
```
画像を保存する。
```
### 引数
```
image       : 保存する画像
output_path : 保存先パス
```
### 処理内容
```
出力フォルダを作成する
cv2.imwrite() で保存する
```
## main()
### 目的
```
処理全体を実行する。
```
### 処理内容
```
1. 画像読み込み
2. ROI切り出し
3. 画像保存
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
save_image()
↓
output/cropped_gap.jpg
```
### 画像の基本概念
### 画像は NumPy 配列
```
image = cv2.imread(...)
```
で読み込んだ画像は NumPy 配列。

### image.shape
```
print(image.shape)
```
出力例:
```
(720, 1280, 3)
```
意味:
```
高さ = 720
幅 = 1280
色チャンネル数 = 3 (BGR)
```
## ROI の基本概念
### ROI (Region Of Interest)

注目したい領域だけを切り出すこと。

### 書式
```
image[y1:y2, x1:x2]
```
### 順番
```
image[縦方向, 横方向]
image[y, x]
```
### 座標の意味
```
y1 : 上端
y2 : 下端
x1 : 左端
x2 : 右端
```
### なぜ ROI を使うのか

画像全体には不要な情報が含まれる。

- 車体
- 背景
- 照明
- 他部品

必要なのは、
```
ドア隙間部分のみ
```
そのため最初に ROI を切り出す。
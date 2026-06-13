- cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
カラー画像 → グレースケール画像
・cvtColor 色変換
・image 変換したい画像
・cv2.COLOR_BGR2GRAY BGR画像をGRAY画像に変換する
・GRAY画像（0 = 黒、255 = 白）

- threshold_value = 80
黒と白を分ける基準値（境目）
0~80 → 黒
81~255 → 白

- max_value = 255
白として使う最大値

- _, binary = cv2.threshold(...)
cv2.threshold() グレースケール画像を黒白画像にする（２つ返す）
→ ①実際に使われた閾値 ②ニ値化画像
①はいらないから（_,）になる

- cv2.threshold(
      gray, 入力画像(グレースケール画像)
      threshold_value, 黒白を分ける基準値
      max_value, 白として使う値
      cv2.THRESH_BINARY　二値化モード(通常の白黒二値化)
)

- cv2.findContours とは？
白黒画像の「輪郭」を探す関数（塊の外周を取得する）

- cv2.findContours は二つ返す
・contours = 検出した輪郭データ
・hierarchy = 輪郭同士の親子関係情報
親子情報はいらないから「 _ 」になる

- cv2.RETR_EXTERNAL とは？
輪郭の取得モード（１番外側の輪郭だけを取得する）

- cv2.CHAIN_APPROX_SIMPLE とは？
輪郭データの取得方法（必要最低限の点だけ保存する）全てのpxを取得しない
・メモリ削減
・処理高速化

- total_area
合計面積

- cv2.contourArea とは？
輪郭の面積を計算する関数（輪郭 → 面積）

- result_image = image.copy()
元画像を壊したくないから複製する（別画像を作る、同じ画像を共有しない）

- cv2.drawContours とは？
輪郭を画像上に描画する（検出した隙間を線で囲う）

- cv2.drawContours(
        result_image, 複製した画像
        contours, 輪郭データ
        -1, 全輪郭（0 = 最初の輪郭、1 = 2番目の輪郭）
        (0, 255, 0), 線の色が緑（B=0,G=255,R=0）
        2 線の太さが「２px」
    )

- cv2.putTextとは？
画像上に文字を書く関数（測定値表示）

- cv2.putText(
        result_image, 複製した画像
        f"gap_area: {gap_area}", (gap_area: 4280)
        (10, 30), (x=10, y=30) 左から10px、上から30pxの位置に文字を書く
        cv2.FONT_HERSHEY_SIMPLEX, 文字フォント(OpenCV標準フォント)
        0.8, 文字サイズ
        (0, 0, 255), (B=0, G=0, R=255) 赤文字
        2 文字の太さが「２px」
    )

- gap_area とは？
gap_area = total_areaになる(main定義されている)

- AREA_THRESHOLD とは？
半ドアかどうかを判定する基準値（測定した面積を OPEN / CLOSED に分ける）
※ threshold_valueは画像を白黒に分ける基準値

- result とは？
判定結果 = 「OPEN」結果を画面に表示する

- gap_area とは？
判定根拠 = 「gap_area: 4280」面積の数値を表示する

- save_csv() とは？
CSV保存用の関数

- with open(output_path, "w", newline="") as file: 

・with        = 処理が終了したら自動で閉じる
・open()      = ファイルを開く関数
・output_path = 開くファイル
・"w"         = 書き込みモード  "r" = 読み込み、"a" = 追記
・newline=""  = CSVで余計な空行が入るのを防ぐ

- writer = csv.writer(file)
CSV専用の書き込み道具を作る
[file → csv.writer() → writer]

- writer.writerow(
      ["result", "gap_area", "threshold"] → result,gap_area,threshold
)
・writernow() = CSVに１行書く関数
CSVファイル
↑
writer（CSVを書く人）
↑
writerow()（1行書けという命令）

result,gap_area,threshold
OPEN,4280,3000

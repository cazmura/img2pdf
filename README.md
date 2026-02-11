# img2pdf

ディレクトリ内の画像を自動的に検出して、1つのPDFファイルに変換するシンプルなツールです。

## インストール

```bash
pip install Pillow
```

## 使い方

### 1. 最もシンプルな使い方（推奨）

画像をディレクトリに入れて、そのディレクトリで実行するだけ：

```bash
# 画像ファイルがあるディレクトリに移動
cd /path/to/images

# 実行（output.pdfが生成されます）
python img2pdf.py
```

### 2. ディレクトリを指定

```bash
python img2pdf.py ./my_images
```

### 3. 出力ファイル名も指定

```bash
python img2pdf.py ./my_images document.pdf
```

## 対応している画像形式

- JPEG (.jpg, .jpeg)
- PNG (.png)
- GIF (.gif)
- BMP (.bmp)
- TIFF (.tiff)
- WebP (.webp)

## 仕様

- 画像はファイル名順にソートされます
- 各画像が1ページになります
- 画像は自動的にRGBモードに変換されます

## 実行例

```bash
$ python img2pdf.py ./photos
ディレクトリ: /home/user/photos
出力PDF: output.pdf

見つかった画像: 3枚
  1. photo1.jpg
  2. photo2.png
  3. photo3.jpg

✓ PDFを作成しました: output.pdf
  ページ数: 3
```

## トラブルシューティング

### 画像が見つからない
- 対応する拡張子の画像ファイルが存在するか確認してください
- 隠しファイル（.で始まるファイル）は検出されません

### 順序を制御したい
- ファイル名の先頭に番号をつけると良いです（例: 01_page1.jpg, 02_page2.jpg）

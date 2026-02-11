#!/usr/bin/env python3
"""
指定ディレクトリ内の画像を1つのPDFに変換するプログラム
"""

from PIL import Image
import os
import sys
from pathlib import Path


# 対応する画像拡張子
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp'}


def get_image_files(directory):
    """
    ディレクトリ内の画像ファイルを取得（ファイル名順にソート）
    
    Args:
        directory: 検索するディレクトリのパス
        
    Returns:
        画像ファイルパスのリスト
    """
    image_files = []
    
    for file in sorted(os.listdir(directory)):
        file_path = os.path.join(directory, file)
        if os.path.isfile(file_path):
            ext = Path(file).suffix.lower()
            if ext in IMAGE_EXTENSIONS:
                image_files.append(file_path)
    
    return image_files


def images_to_pdf(image_paths, output_pdf):
    """
    複数の画像を1つのPDFファイルに変換
    
    Args:
        image_paths: 画像ファイルのパスのリスト
        output_pdf: 出力PDFファイルのパス
    """
    if not image_paths:
        raise ValueError("画像ファイルが見つかりませんでした")
    
    print(f"見つかった画像: {len(image_paths)}枚")
    for i, img_path in enumerate(image_paths, 1):
        print(f"  {i}. {os.path.basename(img_path)}")
    
    # 画像を開く
    images = []
    for img_path in image_paths:
        try:
            img = Image.open(img_path)
            # RGBモードに変換（PDFはRGBが必要）
            if img.mode != 'RGB':
                img = img.convert('RGB')
            images.append(img)
        except Exception as e:
            print(f"警告: {img_path} の読み込みに失敗しました: {e}")
            continue
    
    if not images:
        raise ValueError("有効な画像ファイルがありませんでした")
    
    # 最初の画像を基準に、残りをページとして追加
    first_image = images[0]
    other_images = images[1:] if len(images) > 1 else []
    
    # PDFとして保存
    first_image.save(
        output_pdf,
        "PDF",
        resolution=100.0,
        save_all=True,
        append_images=other_images
    )
    
    print(f"\n✓ PDFを作成しました: {output_pdf}")
    print(f"  ページ数: {len(images)}")


def main():
    """メイン関数"""
    # 引数の処理
    if len(sys.argv) == 1:
        # 引数なし: カレントディレクトリを使用
        image_dir = "."
        output_pdf = "output.pdf"
    elif len(sys.argv) == 2:
        # 引数1つ: ディレクトリ指定
        image_dir = sys.argv[1]
        output_pdf = "output.pdf"
    elif len(sys.argv) == 3:
        # 引数2つ: ディレクトリと出力ファイル名指定
        image_dir = sys.argv[1]
        output_pdf = sys.argv[2]
    else:
        print("使い方:")
        print("  python images_to_pdf.py                    # カレントディレクトリの画像 → output.pdf")
        print("  python images_to_pdf.py <ディレクトリ>     # 指定ディレクトリの画像 → output.pdf")
        print("  python images_to_pdf.py <ディレクトリ> <出力PDF>")
        print()
        print("例:")
        print("  python images_to_pdf.py")
        print("  python images_to_pdf.py ./images")
        print("  python images_to_pdf.py ./images my_document.pdf")
        sys.exit(1)
    
    # ディレクトリの存在確認
    if not os.path.isdir(image_dir):
        print(f"エラー: ディレクトリが見つかりません: {image_dir}")
        sys.exit(1)
    
    print(f"ディレクトリ: {os.path.abspath(image_dir)}")
    print(f"出力PDF: {output_pdf}")
    print()
    
    try:
        # 画像ファイルを取得
        image_files = get_image_files(image_dir)
        
        # PDFに変換
        images_to_pdf(image_files, output_pdf)
        
    except Exception as e:
        print(f"エラー: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

# Raspberry Pi用のPython ARM64イメージを使用
FROM python:3.11-slim-bookworm

# 作業ディレクトリを設定
WORKDIR /app

# システムパッケージの更新と必要なパッケージのインストール
RUN apt-get update && apt-get install -y \
    gcc \
    python3-dev \
    libgpiod2 \
    && rm -rf /var/lib/apt/lists/*

# requirements.txtをコピーして依存関係をインストール
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# アプリケーションファイルをコピー
COPY main.py .

# スクリプトに実行権限を付与
RUN chmod +x main.py

# デフォルトコマンド
CMD ["python3", "main.py"]

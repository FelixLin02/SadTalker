#!/bin/bash

# LINE LIFF AI AVATAR 啟動腳本 (Linux/WSL)

echo "🚀 啟動 LINE LIFF AI AVATAR 系統"
echo "=================================="

# 檢查虛擬環境
if [ ! -d "venv" ]; then
    echo "建立 Python 虛擬環境..."
    python3 -m venv venv
fi

# 啟動虛擬環境
echo "啟動虛擬環境..."
source venv/bin/activate

# 檢查並安裝依賴
if [ ! -f "venv/installed" ]; then
    echo "安裝 Python 依賴..."
    pip install -r requirements.txt
    touch venv/installed
fi

# 檢查環境設定
if [ ! -f ".env" ]; then
    echo "❌ 找不到 .env 檔案"
    echo "請先執行: python setup.py"
    exit 1
fi

# 檢查 OpenAI API 金鑰
if ! grep -q "OPENAI_API_KEY=sk-" .env; then
    echo "⚠️  請在 .env 檔案中設定您的 OpenAI API 金鑰"
fi

# 檢查 SadTalker
if [ ! -d "SadTalker" ]; then
    echo "❌ 找不到 SadTalker 目錄"
    echo "請先執行: python setup.py"
    exit 1
fi

# 檢查虛擬人圖片
if [ ! -f "assets/avatar.jpg" ]; then
    echo "⚠️  找不到虛擬人圖片: assets/avatar.jpg"
    echo "請添加您的虛擬人圖片"
fi

# 檢查模型檔案
if [ ! "$(ls -A checkpoints)" ]; then
    echo "⚠️  checkpoints 目錄是空的"
    echo "請下載 SadTalker 預訓練模型"
fi

echo ""
echo "✅ 環境檢查完成"
echo "📡 啟動 API 伺服器..."
echo ""

# 啟動應用程式
python -m app.main 
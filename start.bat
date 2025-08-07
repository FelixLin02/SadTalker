@echo off
chcp 65001 >nul

REM LINE LIFF AI AVATAR 啟動腳本 (Windows)

echo 🚀 啟動 LINE LIFF AI AVATAR 系統
echo ==================================

REM 檢查虛擬環境
if not exist "venv" (
    echo 建立 Python 虛擬環境...
    python -m venv venv
)

REM 啟動虛擬環境
echo 啟動虛擬環境...
call venv\Scripts\activate.bat

REM 檢查並安裝依賴
if not exist "venv\installed" (
    echo 安裝 Python 依賴...
    pip install -r requirements.txt
    echo. > venv\installed
)

REM 檢查環境設定
if not exist ".env" (
    echo ❌ 找不到 .env 檔案
    echo 請先執行: python setup.py
    pause
    exit /b 1
)

REM 檢查 SadTalker
if not exist "SadTalker" (
    echo ❌ 找不到 SadTalker 目錄
    echo 請先執行: python setup.py
    pause
    exit /b 1
)

REM 檢查虛擬人圖片
if not exist "assets\avatar.jpg" (
    echo ⚠️  找不到虛擬人圖片: assets\avatar.jpg
    echo 請添加您的虛擬人圖片
)

REM 檢查模型檔案
dir /b checkpoints 2>nul | find /v "" >nul
if errorlevel 1 (
    echo ⚠️  checkpoints 目錄是空的
    echo 請下載 SadTalker 預訓練模型
)

echo.
echo ✅ 環境檢查完成
echo 📡 啟動 API 伺服器...
echo.

REM 啟動應用程式
python -m app.main

pause 
#!/usr/bin/env python3
"""
LINE LIFF AI AVATAR 專案設置腳本
此腳本將協助您快速設置專案環境
"""

import os
import sys
import subprocess
import urllib.request
import zipfile
import shutil


def create_directories():
    """建立必要的目錄結構"""
    dirs = ["temp", "output", "public/videos", "assets", "checkpoints"]

    for dir_path in dirs:
        os.makedirs(dir_path, exist_ok=True)
        print(f"✓ 已建立目錄: {dir_path}")


def download_sample_avatar():
    """下載範例虛擬人圖片"""
    avatar_path = "assets/avatar.jpg"

    if not os.path.exists(avatar_path):
        print("正在下載範例虛擬人圖片...")
        # 這裡可以下載一個範例圖片，或者提示使用者手動添加
        print(f"請將您的虛擬人圖片放在: {avatar_path}")
        print("建議使用清晰的正面人像照片，JPG 或 PNG 格式")


def setup_sadtalker():
    """設置 SadTalker 環境"""
    sadtalker_dir = "SadTalker"

    if not os.path.exists(sadtalker_dir):
        print("正在下載 SadTalker...")
        try:
            subprocess.run(
                ["git", "clone", "https://github.com/OpenTalker/SadTalker.git"],
                check=True,
            )
            print("✓ SadTalker 下載完成")
        except subprocess.CalledProcessError:
            print("❌ SadTalker 下載失敗，請手動執行:")
            print("git clone https://github.com/OpenTalker/SadTalker.git")
            return False

    # 檢查 checkpoints 目錄
    checkpoints_dir = "checkpoints"
    if not os.listdir(checkpoints_dir):
        print("\n⚠️  重要提醒：")
        print("您需要下載 SadTalker 的預訓練模型")
        print("請參考以下步驟：")
        print("1. 前往 SadTalker GitHub 專案頁面")
        print("2. 按照官方說明下載 checkpoints 檔案")
        print("3. 將所有模型檔案放入 ./checkpoints 目錄")
        print("4. 常見模型檔案包括:")
        print("   - mapping_00109-model.pth.tar")
        print("   - BFM_model_front.mat")
        print("   - BFM_model_front.pth")
        print("   - etc.")

    return True


def check_environment():
    """檢查環境依賴"""
    print("檢查環境依賴...")

    # 檢查 Python 版本
    python_version = sys.version_info
    if python_version.major < 3 or python_version.minor < 9:
        print("❌ 需要 Python 3.9 或更高版本")
        return False
    else:
        print(f"✓ Python 版本: {python_version.major}.{python_version.minor}")

    # 檢查 Git
    try:
        subprocess.run(["git", "--version"], check=True, capture_output=True)
        print("✓ Git 已安裝")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ 請先安裝 Git")
        return False

    # 檢查虛擬環境
    if hasattr(sys, "real_prefix") or (
        hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix
    ):
        print("✓ 在虛擬環境中執行")
    else:
        print("⚠️  建議在虛擬環境中執行")
        print("執行: python -m venv venv && source venv/bin/activate")

    return True


def install_dependencies():
    """安裝 Python 依賴"""
    print("安裝 Python 依賴...")
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            check=True,
        )
        print("✓ 依賴安裝完成")
        return True
    except subprocess.CalledProcessError:
        print("❌ 依賴安裝失敗")
        return False


def create_env_file():
    """建立環境變數檔案"""
    env_file = ".env"
    env_example = ".env.example"

    if not os.path.exists(env_file):
        if os.path.exists(env_example):
            shutil.copy(env_example, env_file)
            print(f"✓ 已建立 {env_file}")
            print("⚠️  請編輯 .env 檔案，填入您的 API 金鑰")
        else:
            # 建立基本的 .env 檔案
            with open(env_file, "w", encoding="utf-8") as f:
                f.write(
                    """# OpenAI API 設定
OPENAI_API_KEY=your_openai_api_key_here

# AWS S3 設定 (可選)
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=ap-southeast-1
S3_BUCKET_NAME=

# 應用程式設定
DEBUG=True
HOST=0.0.0.0
PORT=8000

# SadTalker 模型路徑
SADTALKER_CHECKPOINTS_DIR=./checkpoints
AVATAR_IMAGE_PATH=./assets/avatar.jpg

# 檔案儲存設定
TEMP_DIR=./temp
OUTPUT_DIR=./output
"""
                )
            print(f"✓ 已建立 {env_file}")
    else:
        print(f"✓ {env_file} 已存在")


def main():
    """主要設置流程"""
    print("🚀 LINE LIFF AI AVATAR 專案設置")
    print("=" * 50)

    # 檢查環境
    if not check_environment():
        print("\n❌ 環境檢查失敗，請先解決上述問題")
        return

    # 建立目錄
    print("\n📁 建立專案目錄...")
    create_directories()

    # 建立環境變數檔案
    print("\n⚙️ 設定環境變數...")
    create_env_file()

    # 安裝依賴
    print("\n📦 安裝依賴套件...")
    if not install_dependencies():
        return

    # 設置 SadTalker
    print("\n🎭 設置 SadTalker...")
    setup_sadtalker()

    # 下載範例素材
    print("\n🖼️ 設置虛擬人素材...")
    download_sample_avatar()

    print("\n" + "=" * 50)
    print("✅ 專案設置完成！")
    print("\n接下來的步驟：")
    print("1. 編輯 .env 檔案，填入您的 OpenAI API 金鑰")
    print("2. 下載 SadTalker 預訓練模型到 ./checkpoints 目錄")
    print("3. 將虛擬人圖片放入 ./assets/avatar.jpg")
    print("4. 執行: python -m app.main")
    print("\n詳細說明請參考 README.md")


if __name__ == "__main__":
    main()

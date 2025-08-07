#!/usr/bin/env python3
"""
設定檢查腳本 - 檢查專案是否已正確設定
"""

import os
from dotenv import load_dotenv


def check_env_file():
    """檢查 .env 檔案"""
    print("🔍 檢查環境設定...")

    if not os.path.exists(".env"):
        print("❌ 找不到 .env 檔案")
        print("請建立 .env 檔案並加入以下內容：")
        print(
            """
# OpenAI API 設定
OPENAI_API_KEY=sk-your-actual-openai-api-key-here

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
        return False

    # 載入環境變數
    load_dotenv()

    # 檢查 OpenAI API 金鑰
    openai_key = os.getenv("OPENAI_API_KEY", "")
    if not openai_key or openai_key == "your_openai_api_key_here":
        print("❌ OpenAI API 金鑰未設定")
        print("請在 .env 檔案中設定您的 OpenAI API 金鑰")
        return False
    elif openai_key.startswith("sk-"):
        print("✅ OpenAI API 金鑰已設定")
    else:
        print("⚠️  OpenAI API 金鑰格式可能不正確")

    return True


def check_avatar_image():
    """檢查虛擬人圖片"""
    print("\n🖼️ 檢查虛擬人圖片...")

    avatar_path = "./assets/avatar.jpg"

    if not os.path.exists(avatar_path):
        print("❌ 找不到虛擬人圖片")
        print(f"請將您的虛擬人圖片放在: {avatar_path}")
        print("建議使用清晰的正面人像照片，JPG 或 PNG 格式")
        return False
    else:
        # 檢查檔案大小
        file_size = os.path.getsize(avatar_path)
        if file_size > 0:
            print(f"✅ 找到虛擬人圖片 (大小: {file_size:,} bytes)")
            return True
        else:
            print("❌ 虛擬人圖片檔案是空的")
            return False


def check_sadtalker():
    """檢查 SadTalker 設定"""
    print("\n🎭 檢查 SadTalker 設定...")

    # 檢查 SadTalker 目錄
    if not os.path.exists("./SadTalker"):
        print("❌ 找不到 SadTalker 目錄")
        print("請執行: git clone https://github.com/OpenTalker/SadTalker.git")
        return False
    else:
        print("✅ SadTalker 目錄存在")

    # 檢查模型檔案
    checkpoints_dir = "./checkpoints"
    if not os.path.exists(checkpoints_dir):
        print("❌ 找不到 checkpoints 目錄")
        return False

    checkpoint_files = os.listdir(checkpoints_dir)
    if not checkpoint_files:
        print("❌ checkpoints 目錄是空的")
        print("請下載 SadTalker 預訓練模型:")
        print("1. 前往 https://github.com/OpenTalker/SadTalker")
        print("2. 按照說明下載預訓練模型")
        print("3. 將模型檔案放入 ./checkpoints/ 目錄")
        return False
    else:
        print(f"✅ 找到 {len(checkpoint_files)} 個模型檔案")
        for file in checkpoint_files[:5]:  # 只顯示前5個
            print(f"   - {file}")
        if len(checkpoint_files) > 5:
            print(f"   ... 還有 {len(checkpoint_files) - 5} 個檔案")

    return True


def check_directories():
    """檢查必要目錄"""
    print("\n📁 檢查目錄結構...")

    required_dirs = ["temp", "output", "public/videos", "assets"]
    all_exist = True

    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✅ {dir_path}")
        else:
            print(f"❌ {dir_path}")
            all_exist = False

    return all_exist


def main():
    """主要檢查流程"""
    print("🔧 LINE LIFF AI AVATAR 設定檢查")
    print("=" * 50)

    checks = [
        ("環境變數", check_env_file),
        ("虛擬人圖片", check_avatar_image),
        ("SadTalker", check_sadtalker),
        ("目錄結構", check_directories),
    ]

    results = []
    for name, check_func in checks:
        result = check_func()
        results.append((name, result))

    print("\n" + "=" * 50)
    print("📊 檢查結果摘要:")

    all_passed = True
    for name, passed in results:
        status = "✅ 通過" if passed else "❌ 失敗"
        print(f"   {name}: {status}")
        if not passed:
            all_passed = False

    if all_passed:
        print("\n🎉 恭喜！所有設定都已完成")
        print("您可以執行以下命令啟動系統:")
        print("   python -m app.main")
    else:
        print("\n⚠️  請完成上述設定後再啟動系統")

    return all_passed


if __name__ == "__main__":
    main()

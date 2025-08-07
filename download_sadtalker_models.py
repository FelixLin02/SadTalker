import os
import requests
from tqdm import tqdm
import hashlib


def download_file(url, filepath, expected_hash=None):
    """下載檔案並顯示進度條"""
    print(f"正在下載: {os.path.basename(filepath)}")

    response = requests.get(url, stream=True)
    total_size = int(response.headers.get("content-length", 0))

    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    with open(filepath, "wb") as file, tqdm(
        desc=os.path.basename(filepath),
        total=total_size,
        unit="B",
        unit_scale=True,
        unit_divisor=1024,
    ) as bar:
        for data in response.iter_content(chunk_size=1024):
            size = file.write(data)
            bar.update(size)

    # 驗證檔案完整性
    if expected_hash:
        with open(filepath, "rb") as f:
            file_hash = hashlib.md5(f.read()).hexdigest()
        if file_hash != expected_hash:
            print(f"⚠️  檔案 {filepath} 的雜湊值不匹配!")
            return False

    print(f"✅ 成功下載: {filepath}")
    return True


def main():
    """下載 SadTalker 必要的模型檔案"""
    models = [
        {
            "url": "https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc/mapping_00109-model.pth.tar",
            "path": "./checkpoints/mapping_00109-model.pth.tar",
        },
        {
            "url": "https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc/mapping_00229-model.pth.tar",
            "path": "./checkpoints/mapping_00229-model.pth.tar",
        },
        {
            "url": "https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc/SadTalker_V0.0.2_256.safetensors",
            "path": "./checkpoints/SadTalker_V0.0.2_256.safetensors",
        },
        {
            "url": "https://github.com/OpenTalker/SadTalker/releases/download/v0.0.2-rc/SadTalker_V0.0.2_512.safetensors",
            "path": "./checkpoints/SadTalker_V0.0.2_512.safetensors",
        },
    ]

    print("🔧 開始下載 SadTalker 模型...")

    for model in models:
        if os.path.exists(model["path"]):
            print(f"⏭️  跳過已存在的檔案: {model['path']}")
            continue

        try:
            download_file(model["url"], model["path"])
        except Exception as e:
            print(f"❌ 下載失敗 {model['path']}: {e}")
            continue

    print("\n🎉 SadTalker 模型下載完成!")
    print("現在您可以使用完整的虛擬人生成功能了。")


if __name__ == "__main__":
    main()

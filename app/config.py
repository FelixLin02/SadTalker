from pydantic_settings import BaseSettings
from functools import lru_cache
import os
from dotenv import load_dotenv

# 載入環境變數
load_dotenv()


class Settings(BaseSettings):
    # OpenAI 設定
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")

    # AWS S3 設定
    aws_access_key_id: str = os.getenv("AWS_ACCESS_KEY_ID", "")
    aws_secret_access_key: str = os.getenv("AWS_SECRET_ACCESS_KEY", "")
    aws_region: str = os.getenv("AWS_REGION", "ap-southeast-1")
    s3_bucket_name: str = os.getenv("S3_BUCKET_NAME", "")

    # 應用程式設定
    debug: bool = os.getenv("DEBUG", "True").lower() == "true"
    host: str = os.getenv("HOST", "0.0.0.0")
    port: int = int(os.getenv("PORT", "8000"))

    # SadTalker 設定
    sadtalker_checkpoints_dir: str = os.getenv(
        "SADTALKER_CHECKPOINTS_DIR", "./checkpoints"
    )
    avatar_image_path: str = os.getenv("AVATAR_IMAGE_PATH", "./assets/avatar.jpg")

    # 檔案路徑設定
    temp_dir: str = os.getenv("TEMP_DIR", "./temp")
    output_dir: str = os.getenv("OUTPUT_DIR", "./output")

    # Edge TTS 設定
    tts_voice: str = "zh-CN-XiaoxiaoNeural"  # 高品質中文女聲
    tts_rate: str = "+0%"  # 語速
    tts_pitch: str = "+0Hz"  # 音調

    # OpenAI 對話設定
    system_prompt: str = """你是一位親切溫暖的健康陪伴助理，名字叫小愛。
你的任務是：
1. 用溫暖、鼓勵、正面的語氣回覆使用者
2. 針對健康相關問題提供簡單實用的建議
3. 傾聽使用者的心情分享，給予情感支持
4. 保持回覆簡潔，控制在50字以內，適合語音播放
5. 使用繁體中文回覆

請記住，你是一個陪伴者，不是醫生，避免給予專業醫療診斷。"""

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings():
    return Settings()

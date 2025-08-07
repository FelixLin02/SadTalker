from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
import tempfile
import asyncio
from datetime import datetime
import uuid

from .services.openai_service import OpenAIService
from .services.tts_service import TTSService
from .services.sadtalker_service import SadTalkerService
from .services.storage_service import StorageService
from .config import get_settings

# 初始化設定
settings = get_settings()

# 初始化 FastAPI 應用
app = FastAPI(
    title="LINE LIFF AI AVATAR API", description="虛擬人對話系統 API", version="1.0.0"
)

# CORS 設定
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生產環境中應該設定為特定域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 靜態檔案服務
app.mount("/static", StaticFiles(directory="frontend"), name="static")
app.mount("/public", StaticFiles(directory="public"), name="public")

# 初始化服務
openai_service = OpenAIService()
tts_service = TTSService()
sadtalker_service = SadTalkerService()
storage_service = StorageService()


# 請求模型
class ChatRequest(BaseModel):
    message: str
    user_id: str = None


class ChatResponse(BaseModel):
    success: bool
    video_url: str = None
    message: str = None
    error: str = None


@app.get("/")
async def root():
    return {"message": "LINE LIFF AI AVATAR API is running"}


@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}


@app.post("/test_api")
async def test_api(request: ChatRequest):
    """簡單的測試端點，不涉及 AI 模型"""
    try:
        return ChatResponse(
            success=True,
            video_url="https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/BigBuckBunny.mp4",
            message=f"收到您的訊息: {request.message}",
        )
    except Exception as e:
        return ChatResponse(success=False, error=str(e))


@app.post("/generate_video", response_model=ChatResponse)
async def generate_video(request: ChatRequest):
    """
    主要的影片生成端點
    處理流程：文字輸入 -> OpenAI -> Edge TTS -> SadTalker -> 雲端儲存
    """
    try:
        # 生成唯一的處理 ID
        process_id = str(uuid.uuid4())

        # 步驟 A: 呼叫 OpenAI API 生成回覆
        ai_response = await openai_service.generate_response(request.message)

        # 步驟 B: 將文字轉換為語音
        audio_file_path = await tts_service.text_to_speech(
            text=ai_response, output_path=f"{settings.temp_dir}/audio_{process_id}.wav"
        )

        # 步驟 C: 使用 SadTalker 生成虛擬人影片
        video_file_path = await sadtalker_service.generate_video(
            image_path=settings.avatar_image_path,
            audio_path=audio_file_path,
            output_path=f"{settings.output_dir}/video_{process_id}.mp4",
        )

        # 步驟 D: 上傳影片到雲端儲存並取得 URL
        video_url = await storage_service.upload_video(
            video_path=video_file_path, filename=f"avatar_video_{process_id}.mp4"
        )

        # 清理暫存檔案
        _cleanup_temp_files([audio_file_path, video_file_path])

        return ChatResponse(success=True, video_url=video_url, message=ai_response)

    except Exception as e:
        return ChatResponse(success=False, error=str(e))


def _cleanup_temp_files(file_paths: list):
    """清理暫存檔案"""
    for file_path in file_paths:
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
        except Exception as e:
            print(f"清理檔案失敗 {file_path}: {e}")


if __name__ == "__main__":
    import uvicorn

    if settings.debug:
        uvicorn.run("app.main:app", host=settings.host, port=settings.port, reload=True)
    else:
        uvicorn.run(app, host=settings.host, port=settings.port)

import edge_tts
import asyncio
import os
from ..config import get_settings
from typing import Optional


class TTSService:
    def __init__(self):
        self.settings = get_settings()

    async def text_to_speech(self, text: str, output_path: str) -> str:
        """
        將文字轉換為語音檔案

        Args:
            text: 要轉換的文字
            output_path: 輸出檔案路徑

        Returns:
            生成的音訊檔案路徑
        """
        try:
            # 確保輸出目錄存在
            os.makedirs(os.path.dirname(output_path), exist_ok=True)

            # 建立 TTS 通訊
            communicate = edge_tts.Communicate(
                text=text,
                voice=self.settings.tts_voice,
                rate=self.settings.tts_rate,
                pitch=self.settings.tts_pitch,
            )

            # 生成音訊檔案
            await communicate.save(output_path)

            if not os.path.exists(output_path):
                raise Exception(f"音訊檔案生成失敗: {output_path}")

            return output_path

        except Exception as e:
            print(f"TTS 生成錯誤: {e}")
            raise e

    async def get_available_voices(self) -> list:
        """取得可用的語音清單"""
        try:
            voices = await edge_tts.list_voices()
            # 篩選中文語音
            chinese_voices = [
                voice
                for voice in voices
                if "zh-" in voice["Locale"] or "Chinese" in voice["FriendlyName"]
            ]
            return chinese_voices
        except Exception as e:
            print(f"取得語音清單錯誤: {e}")
            return []

    def get_audio_duration(self, audio_path: str) -> float:
        """取得音訊檔案長度（秒）"""
        try:
            import librosa

            duration = librosa.get_duration(path=audio_path)
            return duration
        except Exception as e:
            print(f"取得音訊長度錯誤: {e}")
            return 0.0

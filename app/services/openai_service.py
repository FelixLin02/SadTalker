import openai
from ..config import get_settings
import asyncio
from typing import Optional


class OpenAIService:
    def __init__(self):
        self.settings = get_settings()
        openai.api_key = self.settings.openai_api_key
        self.client = openai.AsyncOpenAI(api_key=self.settings.openai_api_key)

    async def generate_response(
        self, user_message: str, user_id: Optional[str] = None
    ) -> str:
        """
        使用 OpenAI API 生成回覆

        Args:
            user_message: 使用者輸入的訊息
            user_id: 使用者 ID（用於未來的個人化功能）

        Returns:
            AI 生成的回覆文字
        """
        try:
            response = await self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": self.settings.system_prompt},
                    {"role": "user", "content": user_message},
                ],
                max_tokens=150,  # 控制回覆長度
                temperature=0.7,  # 適度的創造性
                frequency_penalty=0.1,  # 減少重複
                presence_penalty=0.1,
            )

            return response.choices[0].message.content.strip()

        except Exception as e:
            print(f"OpenAI API 錯誤: {e}")
            # 提供備用回覆
            return "很抱歉，我現在無法回覆您的訊息。請稍後再試。"

    async def validate_api_key(self) -> bool:
        """驗證 API 金鑰是否有效"""
        try:
            response = await self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": "test"}],
                max_tokens=1,
            )
            return True
        except Exception:
            return False

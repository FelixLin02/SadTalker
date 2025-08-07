import subprocess
import os
import asyncio
from typing import Optional
from ..config import get_settings


class SadTalkerService:
    def __init__(self):
        self.settings = get_settings()
        self.sadtalker_path = "./SadTalker"  # SadTalker 專案路徑
        self.checkpoints_dir = self.settings.sadtalker_checkpoints_dir

    async def generate_video(
        self, image_path: str, audio_path: str, output_path: str
    ) -> str:
        """
        使用 SadTalker 生成虛擬人影片

        Args:
            image_path: 虛擬人圖片路徑
            audio_path: 音訊檔案路徑
            output_path: 輸出影片路徑

        Returns:
            生成的影片檔案路徑
        """
        try:
            # 確保輸出目錄存在
            os.makedirs(os.path.dirname(output_path), exist_ok=True)

            # 檢查必要檔案是否存在
            if not os.path.exists(image_path):
                raise FileNotFoundError(f"虛擬人圖片不存在: {image_path}")

            if not os.path.exists(audio_path):
                raise FileNotFoundError(f"音訊檔案不存在: {audio_path}")

            # 建構 SadTalker 指令
            cmd = [
                "python",
                f"{self.sadtalker_path}/inference.py",
                "--driven_audio",
                audio_path,
                "--source_image",
                image_path,
                "--result_dir",
                os.path.dirname(output_path),
                "--checkpoint_dir",
                self.checkpoints_dir,
                "--size",
                "256",  # 輸出尺寸
                "--enhancer",
                "gfpgan",  # 臉部增強
                "--preprocess",
                "crop",  # 預處理模式
                "--ref_eyeblink",
                None,  # 不使用參考眨眼
                "--ref_pose",
                None,  # 不使用參考姿勢
            ]

            # 移除 None 值
            cmd = [str(arg) for arg in cmd if arg is not None]

            # 執行 SadTalker
            print(f"執行 SadTalker 指令: {' '.join(cmd)}")

            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                cwd=self.sadtalker_path,
            )

            stdout, stderr = await process.communicate()

            if process.returncode != 0:
                raise Exception(f"SadTalker 執行失敗: {stderr.decode()}")

            # 查找生成的影片檔案
            result_video = self._find_generated_video(os.path.dirname(output_path))

            if not result_video:
                raise Exception("找不到 SadTalker 生成的影片檔案")

            # 將檔案移動到指定位置
            if result_video != output_path:
                os.rename(result_video, output_path)

            return output_path

        except Exception as e:
            print(f"SadTalker 生成錯誤: {e}")
            raise e

    def _find_generated_video(self, result_dir: str) -> Optional[str]:
        """在結果目錄中查找生成的影片檔案"""
        try:
            for root, dirs, files in os.walk(result_dir):
                for file in files:
                    if file.endswith((".mp4", ".avi", ".mov")):
                        return os.path.join(root, file)
            return None
        except Exception:
            return None

    def check_dependencies(self) -> dict:
        """檢查 SadTalker 依賴項目"""
        status = {
            "sadtalker_path": os.path.exists(self.sadtalker_path),
            "checkpoints_dir": os.path.exists(self.checkpoints_dir),
            "python_available": True,
        }

        try:
            subprocess.run(["python", "--version"], check=True, capture_output=True)
        except:
            status["python_available"] = False

        return status

    async def setup_sadtalker(self):
        """設置 SadTalker 環境（如果需要）"""
        if not os.path.exists(self.sadtalker_path):
            print("正在設置 SadTalker...")
            # 這裡可以加入自動下載和設置 SadTalker 的邏輯
            # 目前需要手動設置
            raise Exception("請先手動設置 SadTalker 專案")

        if not os.path.exists(self.checkpoints_dir):
            print("正在設置 SadTalker 模型...")
            # 這裡可以加入自動下載模型的邏輯
            raise Exception("請先下載 SadTalker 預訓練模型")

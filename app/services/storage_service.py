import boto3
import os
from botocore.exceptions import ClientError
from typing import Optional
from ..config import get_settings
import mimetypes


class StorageService:
    def __init__(self):
        self.settings = get_settings()
        self.s3_client = None
        if self.settings.aws_access_key_id and self.settings.aws_secret_access_key:
            self.s3_client = boto3.client(
                "s3",
                aws_access_key_id=self.settings.aws_access_key_id,
                aws_secret_access_key=self.settings.aws_secret_access_key,
                region_name=self.settings.aws_region,
            )

    async def upload_video(self, video_path: str, filename: str) -> str:
        """
        上傳影片到雲端儲存

        Args:
            video_path: 本地影片檔案路徑
            filename: 雲端儲存的檔案名稱

        Returns:
            影片的公開 URL
        """
        try:
            if not self.s3_client:
                # 如果沒有設定 S3，使用本地儲存作為備用方案
                return await self._upload_to_local(video_path, filename)

            # 檢查檔案是否存在
            if not os.path.exists(video_path):
                raise FileNotFoundError(f"影片檔案不存在: {video_path}")

            # 取得檔案的 MIME 類型
            content_type, _ = mimetypes.guess_type(video_path)
            if not content_type:
                content_type = "video/mp4"

            # 上傳到 S3
            self.s3_client.upload_file(
                video_path,
                self.settings.s3_bucket_name,
                filename,
                ExtraArgs={
                    "ContentType": content_type,
                    "ACL": "public-read",  # 設為公開讀取
                },
            )

            # 建構公開 URL
            url = f"https://{self.settings.s3_bucket_name}.s3.{self.settings.aws_region}.amazonaws.com/{filename}"

            return url

        except ClientError as e:
            print(f"S3 上傳錯誤: {e}")
            # 如果 S3 失敗，嘗試本地儲存
            return await self._upload_to_local(video_path, filename)
        except Exception as e:
            print(f"檔案上傳錯誤: {e}")
            raise e

    async def _upload_to_local(self, video_path: str, filename: str) -> str:
        """
        備用方案：儲存到本地 public 目錄
        """
        try:
            # 建立 public 目錄
            public_dir = "./public/videos"
            os.makedirs(public_dir, exist_ok=True)

            # 複製檔案到 public 目錄
            local_path = os.path.join(public_dir, filename)

            import shutil

            shutil.copy2(video_path, local_path)

            # 回傳本地 URL（需要設定靜態檔案服務）
            return f"/public/videos/{filename}"

        except Exception as e:
            print(f"本地儲存錯誤: {e}")
            raise e

    def delete_file(self, filename: str) -> bool:
        """刪除雲端檔案"""
        try:
            if not self.s3_client:
                # 刪除本地檔案
                local_path = f"./public/videos/{filename}"
                if os.path.exists(local_path):
                    os.remove(local_path)
                return True

            self.s3_client.delete_object(
                Bucket=self.settings.s3_bucket_name, Key=filename
            )
            return True

        except Exception as e:
            print(f"檔案刪除錯誤: {e}")
            return False

    def check_bucket_exists(self) -> bool:
        """檢查 S3 bucket 是否存在"""
        try:
            if not self.s3_client:
                return False

            self.s3_client.head_bucket(Bucket=self.settings.s3_bucket_name)
            return True
        except:
            return False

    def get_file_url(self, filename: str) -> str:
        """取得檔案的公開 URL"""
        if self.s3_client and self.check_bucket_exists():
            return f"https://{self.settings.s3_bucket_name}.s3.{self.settings.aws_region}.amazonaws.com/{filename}"
        else:
            return f"/public/videos/{filename}"

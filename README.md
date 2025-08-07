# LINE LIFF AI AVATAR (MVP)

一個在 LINE LIFF 環境中運行的互動式虛擬人健康陪伴系統。使用者可以透過文字輸入健康相關問題或心情分享，虛擬人會以動態影片回覆，提供陪伴與支持。

## 技術架構

```
文字輸入 (LIFF) → OpenAI API (LLM) → Edge TTS (語音) → SadTalker (虛擬人) → 影片回覆 (LIFF)
```

## 主要功能

- 🤖 **智能對話**: 使用 OpenAI GPT 提供自然的中文對話
- 🎙️ **語音合成**: Edge TTS 生成高品質中文語音
- 👤 **虛擬人影片**: SadTalker 生成動態虛擬人影片
- 📱 **LINE 整合**: 完整的 LIFF 前端介面
- ☁️ **雲端儲存**: AWS S3 或本地儲存選項

## 系統需求

### 軟體需求
- Python 3.9+
- Node.js 16+ (如需本地開發前端)
- Docker & Docker Compose
- Git

### 硬體需求
- **開發環境**: 8GB RAM, 100GB 儲存空間
- **生產環境**: GPU 支援的雲端伺服器 (推薦 AWS EC2 G4dn 實例)

## 快速開始

### 1. 環境設置

```bash
# 克隆專案
git clone <your-repo-url>
cd SADTALKER

# 建立虛擬環境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 安裝依賴
pip install -r requirements.txt
```

### 2. 設置 SadTalker

```bash
# 下載 SadTalker 專案
git clone https://github.com/OpenTalker/SadTalker.git
cd SadTalker

# 下載預訓練模型
# 請參考 SadTalker 官方說明下載 checkpoints
mkdir checkpoints
# 將模型檔案放入 checkpoints 目錄

cd ..
```

### 3. 設定環境變數

```bash
# 複製環境變數範本
cp .env.example .env

# 編輯 .env 檔案，填入您的 API 金鑰
nano .env
```

必要的環境變數：
```env
OPENAI_API_KEY=your_openai_api_key
AWS_ACCESS_KEY_ID=your_aws_key (可選)
AWS_SECRET_ACCESS_KEY=your_aws_secret (可選)
S3_BUCKET_NAME=your_bucket_name (可選)
```

### 4. 準備虛擬人素材

```bash
# 建立 assets 目錄
mkdir -p assets

# 添加虛擬人圖片 (JPG/PNG 格式)
# 將您的虛擬人圖片命名為 avatar.jpg 並放入 assets 目錄
```

### 5. 啟動應用程式

#### 使用 Docker (推薦)

```bash
# 建立並啟動容器
docker-compose up --build

# 應用程式將運行在 http://localhost:8000
```

#### 本地開發

```bash
# 啟動後端
python -m app.main

# 前端檔案位於 frontend/index.html
# 可以使用任何靜態檔案伺服器提供服務
```

## LINE LIFF 設定

### 1. 建立 LINE Bot

1. 前往 [LINE Developers Console](https://developers.line.biz/)
2. 建立新的 Channel (Messaging API)
3. 取得 Channel Access Token

### 2. 建立 LIFF 應用

1. 在同一個 Channel 中新增 LIFF 應用
2. 設定 Endpoint URL 為您的前端網址
3. 取得 LIFF ID

### 3. 更新前端設定

編輯 `frontend/index.html`：

```javascript
// 更新 API 網址
this.apiUrl = 'https://your-api-domain.com';

// 更新 LIFF ID
await liff.init({ liffId: 'YOUR_LIFF_ID' });
```

## API 文件

### POST /generate_video

生成虛擬人回覆影片

**請求格式**:
```json
{
  "message": "您好，我今天感覺有點累",
  "user_id": "optional_user_id"
}
```

**回應格式**:
```json
{
  "success": true,
  "video_url": "https://your-storage.com/video.mp4",
  "message": "小愛的回覆文字"
}
```

### GET /health

健康檢查端點

## 部署指南

### AWS 部署 (推薦)

1. **啟動 GPU 實例**
   ```bash
   # 建議使用 AWS EC2 G4dn.xlarge 或更高規格
   # 安裝 Docker 和 NVIDIA Container Toolkit
   ```

2. **設定 S3 儲存**
   ```bash
   # 建立 S3 Bucket
   # 設定 IAM 權限
   ```

3. **部署應用程式**
   ```bash
   # 上傳程式碼到伺服器
   # 執行 docker-compose up -d
   ```

### 本地測試

```bash
# 啟動測試伺服器
uvicorn app.main:app --reload

# 測試 API
curl -X POST "http://localhost:8000/generate_video" \
  -H "Content-Type: application/json" \
  -d '{"message": "測試訊息"}'
```

## 故障排除

### 常見問題

1. **SadTalker 模型載入失敗**
   - 確認 checkpoints 目錄包含所有必要的模型檔案
   - 檢查檔案權限

2. **GPU 記憶體不足**
   - 調整 SadTalker 參數中的 size 設定
   - 使用較小的輸出解析度

3. **TTS 語音生成失敗**
   - 檢查網路連線
   - 確認輸入文字格式正確

4. **S3 上傳失敗**
   - 驗證 AWS 認證設定
   - 檢查 Bucket 權限設定

### 日誌檢查

```bash
# 查看應用程式日誌
docker-compose logs -f app

# 查看特定服務日誌
docker logs <container_id>
```

## 開發指南

### 專案結構

```
SADTALKER/
├── app/                    # 後端應用程式
│   ├── services/          # 服務模組
│   ├── main.py           # 主要應用程式
│   └── config.py         # 設定檔
├── frontend/              # LIFF 前端
├── assets/               # 虛擬人素材
├── temp/                 # 暫存檔案
├── output/               # 輸出檔案
├── checkpoints/          # AI 模型
├── SadTalker/           # SadTalker 專案
└── requirements.txt      # Python 依賴
```

### 加入新功能

1. **修改對話邏輯**: 編輯 `app/services/openai_service.py`
2. **調整語音設定**: 編輯 `app/config.py` 中的 TTS 參數
3. **更新前端介面**: 修改 `frontend/index.html`

## 授權

此專案僅供學習和研究用途。請遵守相關 AI 服務的使用條款。

## 貢獻

歡迎提交 Issue 和 Pull Request 來改善這個專案。

---

**注意**: 此為 MVP 版本，適合快速原型開發。生產環境使用請進行適當的安全性和效能優化。 
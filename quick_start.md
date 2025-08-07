# 🚀 LINE LIFF AI AVATAR 快速入門

這份指南將幫助您在 10 分鐘內啟動您的虛擬人專案！

## 📋 準備清單

在開始之前，請確保您有：

- [x] **OpenAI API 金鑰** - [取得金鑰](https://platform.openai.com/api-keys)
- [x] **虛擬人圖片** - 清晰的正面人像照片 (JPG/PNG)
- [x] **Python 3.9+** - [下載 Python](https://www.python.org/downloads/)
- [x] **Git** - [安裝 Git](https://git-scm.com/downloads)

## 🛠️ 快速設置 (5 分鐘)

### 步驟 1: 下載專案

```bash
# 克隆或下載專案到您的電腦
git clone <your-repo-url>
cd SADTALKER
```

### 步驟 2: 自動設置

**在 Windows 上：**
```cmd
python setup.py
```

**在 Linux/WSL/Mac 上：**
```bash
python3 setup.py
```

> 這會自動建立目錄、下載 SadTalker、建立虛擬環境並安裝依賴。

### 步驟 3: 設定 API 金鑰

編輯 `.env` 檔案，填入您的 OpenAI API 金鑰：

```env
OPENAI_API_KEY=sk-your-actual-api-key-here
```

### 步驟 4: 添加虛擬人圖片

將您的虛擬人圖片複製到 `assets/avatar.jpg`

> 💡 **建議**: 使用 512x512 或更高解析度的清晰正面照片

### 步驟 5: 下載 SadTalker 模型

1. 前往 [SadTalker GitHub](https://github.com/OpenTalker/SadTalker)
2. 按照說明下載預訓練模型
3. 將所有模型檔案放入 `./checkpoints/` 目錄

## 🚀 啟動系統 (2 分鐘)

### Windows 使用者

雙擊執行 `start.bat` 或在命令提示字元中執行：

```cmd
start.bat
```

### Linux/WSL/Mac 使用者

```bash
chmod +x start.sh
./start.sh
```

### 手動啟動 (所有系統)

```bash
# 啟動虛擬環境
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 啟動應用程式
python -m app.main
```

## 🌐 測試系統 (3 分鐘)

當您看到 "Application startup complete" 訊息時，系統已經啟動成功！

### 測試 API

開啟新的終端機視窗：

```bash
# 測試健康檢查
curl http://localhost:8000/health

# 測試虛擬人生成
curl -X POST "http://localhost:8000/generate_video" \
  -H "Content-Type: application/json" \
  -d '{"message": "你好，今天心情如何？"}'
```

### 測試前端

在瀏覽器中開啟：
```
http://localhost:8000/static/index.html
```

或直接開啟 `frontend/index.html` 檔案

## 🔧 LINE LIFF 整合

### 設定 LINE Bot

1. 前往 [LINE Developers](https://developers.line.biz/)
2. 建立新的 Channel (Messaging API)
3. 在同一個 Channel 中新增 LIFF 應用

### 設定前端

編輯 `frontend/index.html`：

```javascript
// 第 181 行：更新您的 API 網址
this.apiUrl = 'https://your-domain.com';

// 第 203 行：更新您的 LIFF ID
await liff.init({ liffId: 'YOUR_LIFF_ID' });
```

## 🐳 使用 Docker (可選)

如果您熟悉 Docker：

```bash
# 建立並啟動容器
docker-compose up --build

# 在背景執行
docker-compose up -d
```

## ❗ 常見問題

### Q: OpenAI API 錯誤

**A**: 檢查您的 API 金鑰是否正確，並確保帳戶有足夠的額度。

### Q: SadTalker 生成失敗

**A**: 
1. 確認 `checkpoints` 目錄包含所有必要模型
2. 檢查虛擬人圖片格式是否正確
3. 確保有足夠的記憶體空間

### Q: TTS 語音生成失敗

**A**: 檢查網路連線，Edge TTS 需要網路存取。

### Q: 前端無法連接 API

**A**: 
1. 確認後端正在運行 (`http://localhost:8000`)
2. 檢查防火牆設定
3. 檢查前端的 API 網址設定

## 📞 獲得幫助

- 📖 **詳細文檔**: 查看 `README.md`
- 🐛 **回報問題**: 建立 GitHub Issue
- 💬 **討論**: 參與 GitHub Discussions

## 🎉 恭喜！

您的 LINE LIFF AI AVATAR 系統現在已經可以運行了！

接下來您可以：
- 調整 AI 對話邏輯
- 自定義前端介面
- 部署到雲端伺服器
- 整合更多功能

祝您使用愉快！ 🎊 
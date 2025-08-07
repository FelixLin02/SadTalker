專案總覽 (Project Overview)
專案名稱
LINE LIFF AI AVATAR (MVP)

核心目標
打造一個在 LINE LIFF 環境中運行的互動式虛擬人。使用者透過文字輸入健康相關問題或心情分享，虛擬人會以一個客製化的動態影片進行回覆，提供陪伴與支持感。

技術流程
文字輸入 (LIFF) -> OpenAI API (LLM) -> Edge TTS (TTS) -> SadTalker (虛擬人影片生成) -> 影片回覆 (LIFF)

技術選型與理由 (Technology Stack & Rationale)
組件

選用技術

理由

前端介面

LINE LIFF

無縫整合 LINE 生態，使用者無需安裝額外 App，體驗流暢。

大型語言模型

OpenAI API (GPT系列)

提供強大且自然的中文語意理解與生成能力，API 穩定，能快速實現有深度的對話。

文字轉語音

Edge TTS

完全免費，且提供高品質、非常自然的中文語音（如 zh-CN-XiaoxiaoNeural），是開源專案中的最佳選擇。

虛擬人生成

SadTalker

效果均衡且自然。能僅從音訊生成自然的頭部擺動與眨眼，完美符合「讓 JPG 動起來」的需求。社群成熟，資源豐富。

後端伺服器

Python (FastAPI / Flask)

Python 是 AI 與機器學習的首選語言，擁有豐富的函式庫，能輕鬆串接上述所有 AI 模型與服務。

雲端儲存

AWS S3 / Google Cloud Storage

用於存放每次動態生成的 MP4 影片，並提供一個公開 URL 給 LIFF 前端播放，穩定可靠。

系統架構與流程圖 (System Architecture & Flowchart)
此架構為一個典型的非同步、批次處理流程。

sequenceDiagram
    participant User as 使用者 (在LIFF介面)
    participant LIFF_App as LIFF 前端
    participant Server as 後端伺服器
    participant OpenAI
    participant Edge_TTS
    participant SadTalker
    participant Cloud_Storage as 雲端儲存

    User->>LIFF_App: 輸入文字並點擊送出
    LIFF_App->>Server: 發送 API 請求 (包含文字內容)
    
    Server->>OpenAI: 傳送文字 Prompt
    OpenAI-->>Server: 回傳 LLM 生成的文字
    
    Server->>Edge_TTS: 傳送 LLM 文字
    Edge_TTS-->>Server: 回傳生成的 WAV 語音檔
    
    Server->>SadTalker: 輸入「角色JPG」與「WAV語音檔」
    SadTalker-->>Server: 回傳生成的 MP4 影片檔
    
    Server->>Cloud_Storage: 上傳 MP4 影片
    Cloud_Storage-->>Server: 回傳影片的公開 URL
    
    Server-->>LIFF_App: 回傳包含影片 URL 的 API 響應
    LIFF_App->>User: 在介面中播放虛擬人影片


前端介面設計 (Frontend UI Design)
介面佈局
為了達到最佳效果並隱藏身體的破綻，介面將採用極簡設計：

圓形影片播放器：核心介面是一個固定的圓形框架。所有虛擬人的影片（無論是閒置待機還是說話回覆）都將在這個圓形區域內播放。這種設計不僅能聚焦於虛擬人的臉部表情，也能完美隱藏 SadTalker 可能產生的身體與背景邊緣的瑕疵，確保視覺效果的精緻與統一，體驗類似 Chat D-ID。

狀態顯示：頭像下方會顯示目前的狀態，如「正在思考中...」、「正在為您生成影片...」。

文字輸入框：位於畫面下方，供使用者輸入文字。

發送按鈕：用於提交輸入的文字。

互動流程
使用者進入 LIFF 頁面，看到虛擬人處於自然的閒置擺動狀態。

使用者在輸入框打字，點擊發送。

發送按鈕變為不可點擊，虛擬人頭像下方顯示「正在處理中...」的提示。

後端處理完成後，LIFF 頁面會自動載入並播放回覆的影片。

播放完畢後，介面恢復到可輸入狀態。

後端開發步驟 (Backend Development Steps)
環境設置

建立 Python 虛擬環境。

安裝必要的函式庫：fastapi, uvicorn, openai, edge-tts。

依照 SadTalker 官方文件，完整安裝其環境與依賴項目，並下載預訓練模型。

API 端點設計

設計一個主要的 API 端點，例如 /generate_video。

此端點接收一個包含使用者輸入文字的 POST 請求。

核心邏輯實作 (在 /generate_video 函式中)

步驟 A - 呼叫 OpenAI：將收到的文字加上您的 Prompt（例如「你是一位親切的健康陪跑員，請用溫暖鼓勵的語氣回覆以下內容：」），發送給 OpenAI API。

步驟 B - 產生語音：將 OpenAI 回傳的文字，傳給 edge-tts 函式庫，設定好中文語音（如 zh-CN-XiaoxiaoNeural），生成一個暫存的 .wav 檔案。

步驟 C - 產生影片：使用 Python 的 subprocess 模組，呼叫 SadTalker 的執行腳本。將您的角色圖片路徑和上一步生成的 .wav 檔案路徑作為參數傳入。

步驟 D - 儲存與回傳：將 SadTalker 生成的 .mp4 影片上傳到您的雲端儲存空間，取得公開 URL，並將此 URL 作為 API 的響應回傳給前端。

部署與整合 (Deployment & Integration)
伺服器部署

強烈建議：使用具備 NVIDIA GPU 的雲端伺服器（如 AWS EC2 P2/G4dn 實例、Google Cloud A2 實例）。這將大幅縮短 SadTalker 的影片生成時間（從數分鐘縮短至數十秒）。

使用 Docker 將您的 Python 應用程式與 SadTalker 環境打包，簡化部署流程。

LINE Bot & LIFF 設定

在 LINE Developers 後台建立您的官方帳號 (Bot) 與 LIFF 應用。

將您的後端伺服器 URL 設定為 Bot 的 Webhook URL (用於未來可能的擴充)。

將 LIFF 應用程式的網址指向您部署好的前端頁面。

預算與成本考量 (Budget & Cost Considerations)
免費部分：

Edge TTS (文字轉語音)

SadTalker (虛擬人生成軟體)

LINE LIFF (平台使用)

付費部分：

OpenAI API Tokens：根據您的用量計費。

GPU 伺服器租用：這是最主要的開銷，是實現快速影片生成的必要投資。

雲端儲存與流量：存放與播放影片會產生費用，但初期用量通常很低。

這份計畫書涵蓋了從概念到執行的完整藍圖，您可以依此為基礎，開始打造您的 MVP。
# 🇹🇼 Taiwan Law Assistant (adk-tw-law)

## 繁體中文說明

這是一個基於 Google ADK 與 Gemini 模型開發的台灣法律諮詢助手。
它可以幫助您查詢台灣常見法律條文，如憲法、民法、刑法、勞基法等。

### 🌟 功能特色
*   **法律條文查詢**: 輸入法律名稱（如「勞基法」），即可獲取相關法條內容。
*   **智能問答**: 基於法律條文內容，回答您的法律疑問。
*   **即時更新**: 直接連結至全國法規資料庫 (law.moj.gov.tw) 獲取最新條文。

### 🚀 快速開始

#### 環境需求
*   Python 3.11+
*   Google Gemini API Key (`GOOGLE_API_KEY`)

#### 安裝與執行 (Local)
1.  複製專案並進入目錄：
    ```bash
    git clone https://github.com/simonliu-moltbot/adk-tw-law.git
    cd adk-tw-law
    ```
2.  建立 `.env` 檔案並填入 API Key：
    ```bash
    echo "GOOGLE_API_KEY=your_api_key_here" > .env
    ```
3.  安裝依賴：
    ```bash
    make install
    ```
4.  啟動 ADK Web UI：
    ```bash
    make dev
    ```

#### Docker 執行
```bash
make build
make run
```

---

## English Description

This is a Taiwan Legal Assistant built with Google ADK and Gemini models.
It helps users query common laws in Taiwan, such as the Constitution, Civil Code, Criminal Code, and Labor Standards Act.

### 🌟 Features
*   **Law Lookup**: Fetch content of specific laws by name (e.g., "Labor Standards Act").
*   **Intelligent Q&A**: Answer legal questions based on the retrieved law content.
*   **Real-time Data**: Fetches the latest laws directly from the Laws & Regulations Database of The Republic of China (law.moj.gov.tw).

### 🚀 Quick Start

#### Requirements
*   Python 3.11+
*   Google Gemini API Key (`GOOGLE_API_KEY`)

#### Installation & Run (Local)
1.  Clone the repository:
    ```bash
    git clone https://github.com/simonliu-moltbot/adk-tw-law.git
    cd adk-tw-law
    ```
2.  Create `.env` file with your API Key:
    ```bash
    echo "GOOGLE_API_KEY=your_api_key_here" > .env
    ```
3.  Install dependencies:
    ```bash
    make install
    ```
4.  Start ADK Web UI:
    ```bash
    make dev
    ```

#### Docker Run
```bash
make build
make run
```

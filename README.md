# 🦜🔗 LangChain RAG & Vector Search Demo

這是一個使用 **LangChain** 框架建構的 AI 知識庫問答系統範例。

本專案展示了如何將外部資料（CSV 表格、TXT 文件）轉換為向量（Embedding），存入 **FAISS** 向量資料庫，並結合 **Google Gemini** 與 **Ollama (Local LLM)** 實現檢索增強生成 (RAG) 的應用。

## 📂 檔案功能介紹

本專案包含三個主要的 Python 腳本，分別對應不同的 RAG 開發階段：

### 1. `app.py` - 建立與儲存向量資料庫 (Vector Store Builder)
這是一個「資料前處理」腳本。
- **功能**：讀取動物冷知識的 CSV 檔案 (`animal-fun-facts-dataset.csv`)。
- **處理**：使用 HuggingFace (`all-MiniLM-L6-v2`) 將文字轉換為向量。
- **輸出**：建立 FAISS 索引並**儲存至本地**資料夾 `faiss_db`，供後續查詢使用。

### 2. `qna-bot.py` - 載入向量庫進行問答 (Search Only)
這是一個「純檢索」腳本，不經過 LLM 生成，直接找相似文件。
- **功能**：載入 `app.py` 產生的 `faiss_db`。
- **特色**：包含**信心分數門檻 (Threshold)** 機制。如果搜尋結果的距離分數 > 1 (代表不相似)，系統會回答「無法從知識庫中找到答案」，避免產生幻覺。

### 3. `app-article.py` - 完整 RAG 流程 (Retrieval + LLM Generation)
這是一個「檢索 + 生成」的完整應用。
- **功能**：讀取國情咨文 (`state_of_the_union.txt`) 並進行文本切塊 (Chunking)。
- **混合模型**：
    - **Cloud LLM**: 串接 Google **Gemini 2.5 Flash** (需 API Key)。
    - **Local LLM**: 串接地端 **Ollama (Gemma 3)** 模型。
- **流程**：使用者提問 -> 系統搜尋相關文章片段 -> 將問題與片段丟給 LLM -> LLM 生成最終答案。

## 🛠️ 技術棧 (Tech Stack)

- **Language**: Python 3.8+
- **Framework**: [LangChain](https://www.langchain.com/)
- **Vector Store**: [FAISS](https://github.com/facebookresearch/faiss)
- **Embeddings**: HuggingFace (`sentence-transformers/all-MiniLM-L6-v2`)
- **LLMs**:
  - Google Gemini (via `langchain-google-genai`)
  - Ollama (via `langchain-ollama`)

## 📦 安裝與設定

### 1. 安裝套件
請確保已安裝 Python，並執行以下指令安裝所需套件：
```bash
pip install -r requirements.txt
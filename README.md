# 宿舍食譜助手

使用 Streamlit 和 OpenAI API，依照現有食材、調味料、廚具與料理偏好產生食譜，並生成完成料理的圖片。

## 安裝與啟動

在專案資料夾的 PowerShell 執行：

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:OPENAI_API_KEY = "你的 OpenAI API 金鑰"
streamlit run app.py
```

食譜文字模型預設為 `gpt-4o-mini`，可選擇用 `OPENAI_MODEL` 環境變數指定其他支援的模型。料理圖片使用 OpenAI Images API；每次成功產生食譜都會另外呼叫圖片 API，可能產生額外費用。若圖片生成失敗，食譜仍會正常顯示。

執行測試：

```powershell
python -m unittest discover -v
```

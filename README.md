# 宿舍食譜助手

使用 Streamlit 與 OpenAI API 生成食譜和成品料理圖片。

生成食譜後會切換到獨立的結果畫面，可重新生成，或返回食材選擇；返回時會保留原本選項。
食材選擇畫面右上方的「隨機食材挑戰」會隨機選出 6～10 種食材或調味料，其中至少 4 種為食材。
食譜結果會分區呈現食材用量、料理步驟與注意事項；液體項目會同時標示克重與毫升。

## 安裝與執行

### Windows 一鍵啓動（建議）

在檔案總管中雙擊 `start_app.vbs`。啓動器會隱藏終端，並以獨立的 Edge App 視窗開啓程式；關閉該視窗後，伺服器會自動結束。

首次啓動會：
1. 建立 `.venv` 虛擬環境。
2. 安裝 `requirements.txt` 中的套件。
3. 以密碼欄位詢問 OpenAI API 金鑰。
4. 啓動 App 並開啓獨立瀏覽器視窗。

金鑰只保存在啓動器的程序環境中，不會寫入專案檔案。關閉視窗後，下次啓動會再次詢問；若已設定 `OPENAI_API_KEY` 環境變數，啓動器會直接使用該值。

也可以雙擊 `start_app.bat` 啓動；它會呼叫相同的隱藏式啓動器。

也可在終端機執行：

```powershell
wscript.exe .\start_app.vbs
```

### 手動執行

手動執行時伺服器會持續執行，需在終端機按 `Ctrl+C` 停止；只有使用上方的啓動器才會在關閉 Edge App 視窗時自動結束。

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:OPENAI_API_KEY="你的 OpenAI API 金鑰"
.\.venv\Scripts\python.exe -m streamlit run app.py
```

食譜文字模型預設為 `gpt-4o-mini`，可透過 `OPENAI_MODEL` 環境變數更換。每次生成食譜也會呼叫 OpenAI 圖片 API，可能產生額外費用；圖片生成失敗時，食譜仍會正常顯示。
選單資料放在 `menu.json`。肉類可先選肉種再勾選型態；也可手動輸入食材。

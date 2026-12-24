# 開發說明

單一畫布的 2D 遊戲，純 JavaScript，沒有函式庫。所有指令都在 `src/` 執行。

```bash
cd src && ./setup.sh            # 第一次：從 docs/ 還原素材與錄音，並建置
python3 core.py && python3 build.py   # 改完程式後建置，產生 game/index.html
./release.sh 106 "這版改了什麼"   # 上線：建置 → 舊存檔測試 → 產生 docs/ → 網站測試 → 推到 main 與 gh-pages
```

## 建置流程

- `game_v7.html` 是引擎，`core.py` 逐條修補成 `base.html`（每個舊字串都必須存在，否則會報錯）
- `build.py` 把 `isl/*.js`、`princess.js`、`wear.js`、`scenes.js`、`map.js`、`clinic.js`、`castle.js`、`code.js` 併進去
- `split.py` 把錄音切成 `v00.js`（共用）、`v01–v20.js`（每座島）、`v21.js`（診所、城堡）
- `icon.py` 用遊戲裡的小羽畫主畫面圖示，存到 `web/`；`icon.py try` 只畫樣本到 `shots/`
- `web.py` 產生 `docs/`：加上主畫面圖示、離線快取，檔名帶內容指紋，改版只重抓有變的檔案

| 檔案 | 內容 |
|---|---|
| `isl/NN_*.js` | 每座島的動物、冰品、做法 |
| `princess.js`、`wear.js` | 存檔裡的公主資料、換裝、舞會、寶石；57 套衣服 |
| `clinic.js` | 八種小傷、診所工具與步驟 |
| `castle.js`、`map.js`、`scenes.js` | 首頁與城堡、地圖、遊樂園 |
| `code.js` | 進度代碼、QR code、進度卡、讀回進度；格式見 `CODE.md` |

## 上線

GitHub Pages 讀的是 `gh-pages` 分支，內容等於 `docs/`，只由 `release.sh` 更新，不要直接改。每一版是 `main` 上的一個 commit，標題開頭寫版本號。定版時把那個 commit 推成 `release/v<版本>` 分支（例如 `release/v110`），之後不再改它。退回舊版：`git checkout <舊 commit> -- docs`，再推一次 `gh-pages`。

## 存檔規則（一定要遵守）

1. 欄位只能增加，不能改名、改意思或刪除；不認得的欄位原樣保留
2. 改到存檔時，先把目前版本的存檔樣本放進 `tests/saves/`，並讓 `saves.py` 全部通過
3. `VERSION` 每版加一，換版本時遊戲會自動備份舊存檔
4. 新增會收集的東西時，同時加進進度代碼的完整區（新標籤，見 `CODE.md`）。關卡、口味、衣服的順序只能往後加；`tcode.py` 必須全部通過

## 設計規則

- 玩家兩歲：沒有失敗、按鈕越少越好、手指直接操作；每個動作也能用連點完成；新動作要有手指教學
- 小孩要點的東西，摸得到的範圍至少 2 公分（iPad mini 約 128 點），點在旁邊就算最近的那一個；只有給大人的按鈕（進度卡、全螢幕）維持小顆
- 手掌壓在螢幕上不能打斷拖曳；畫面出錯要自己回首頁，不能卡住
- 旁白會講完，點出來的英文排在後面；不要直接播放聲音繞過 `say()`、`en()`
- 能點的東西都用女聲說英文；旁白是台灣國語，會用喔、囉、耶
- 全螢幕靠「加入主畫面」。Safari 的網頁全螢幕往下滑就會退出，網頁關不掉，不要改成自動進入
- iPadOS 26 的狀態列會疊在網頁上並把下面的畫面弄糊，網頁關不掉。網站版的畫布從狀態列下面開始畫，狀態列的底色由 `web.py` 的 `.rim` 決定；不要改回 `black-translucent`（網頁會少一條，底部畫不到）
- 每座島三套衣服，借一套穿著過完五關、看完診、開完舞會才會變成小羽的

## 測試

`saves.py` 舊存檔、`tcode.py` 進度代碼與舊截圖、`tcard.py` 進度卡讀回流程、`ut.py 0 100 L` 逐關、`tall20.py L 0 20` 每座島完整流程、`tmonk3.py L 7 1 6` 亂點、`tweb.py` 離線與更新、`thome.py` 回首頁鈕、`tbar.py` iPad 狀態列會不會蓋到畫面、`trx.py 0` 動物受傷時的動作、`tclip.py` 圖有沒有被切邊、`ttouch.py` 小孩的手（手掌、滑開、按鈕大小）和出錯自動復原。`L` 是橫向，`P` 是直向。

## 錄音

只改程式不需要這一段。新增或修改中文句子時：

```bash
./voice-setup.sh                       # 下載模型，約 1.5 GB
python3 build.py && python3 lines2.py  # 列出所有句子
python3 rec_tw.py && python3 qa_tw.py  # 錄新句子並檢查
python3 rec_tw.py pack                 # 併入 data/voice-zh.js
python3 rec_en.py                      # extra_en.json 裡的新英文
```

- `spk.py` 決定實際念的句子（台灣口語），`twg2p.py` 是教育部讀音
- `rec_tw.py pack` 需要全部句子的 wav；只補少數幾句時，直接把新句子的 mp3 併進 `data/voice-zh.js`，不要整批重打包

## 隱私

這是公開 repo。不要放繪本原檔、家人照片或任何就醫資訊。

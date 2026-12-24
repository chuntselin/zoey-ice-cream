# 小羽的冰淇淋車

給兩歲小孩玩的網頁遊戲。小羽推著冰淇淋車去 20 座島，做冰給受傷的動物吃，再帶牠們回診所治療，最後開公主舞會。

**玩遊戲：** https://chuntselin.github.io/zoey-ice-cream/

## 在 iPad 全螢幕玩

1. 用 Safari 打開上面的網址
2. 按「分享」→「加入主畫面」
3. 之後都從主畫面的圖示打開

這樣沒有網址列，往下滑也不會跳出。載入過一次之後，沒有網路也能玩。

## 存檔

進度自動存在這台裝置裡，不用登入。改版不會清掉：

- 存檔欄位只能增加，不能改名或刪除
- 每次打開會先備份上一次的存檔（三份），換版本時一定會備份
- `src/tests/saves` 放了每個舊版本的真實存檔，上線前每一份都要讀得回來

刪掉主畫面圖示或清除網站資料時，進度會一起刪掉。

## 版本

`main` 上每一版是一個 commit，標題開頭是版本號（`v105 …`）。網站本身在 `gh-pages` 分支。要退回舊版，把 `docs/` 換回那個 commit 的內容再上線一次。

## 資料夾

| 位置 | 內容 |
|---|---|
| `docs/` | 上線的網站，上線時同步到 `gh-pages` |
| `src/` | 程式、關卡、測試、語音工具 |

開發方式寫在 [CLAUDE.md](CLAUDE.md)。

## 來源

- 中文旁白：[ZipVoice](https://github.com/k2-fsa/ZipVoice)（Apache 2.0），參考音取自聯發科創新基地 [BreezyVoice](https://github.com/mtkresearch/BreezyVoice) 官方範例（Apache 2.0）
- 英文單字：[Kokoro](https://github.com/hexgrad/kokoro)（Apache 2.0）
- 字型：jf open 粉圓 Huninn（OFL）
- 背景音樂：公有領域英文兒歌

插圖與角色請勿轉作他用。

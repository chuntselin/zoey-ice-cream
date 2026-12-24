# 精緻版美術（試畫，還沒接進遊戲）

`./run.sh` 會用遊戲自己的資料畫出一張舞會示意圖 `/tmp/art/after.png`，約六分鐘。

| 檔案 | 做什麼 |
|---|---|
| `cap.py` | 錄下遊戲畫每隻動物時的形狀和顏色（100 隻都能錄） |
| `lib/strokes.c`、`lib/paint.py`、`beast.py` | 把那些形狀自動變成有光影、有毛的圖；`mkbeasts.py` 決定畫哪幾隻 |
| `lib/cloth.py`、`gown.py`、`crown.py` | 緞面、蕾絲、珍珠、寶石、花；禮服、皇冠、魔法棒 |
| `zoey.py` | 書裡的臉加上新衣服 |
| `room.py`、`final.py` | 舞廳、地板、燈籠、按鈕、光線，合成最後一張 |
| `now.py` | 同一個場景現在的樣子，用來對照 |
| `sheet.py 輸出.jpg` | 100 隻動物各試轉一次，排成一張（先跑過 `run.sh`，約兩分鐘） |

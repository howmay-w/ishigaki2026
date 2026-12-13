# 石垣島 12/16–19 行程

手機用行程網站，可加到主畫面當 App 使用。

- `index.html`：網站本體（由 `template.html` ＋ `trip.json` 產生）
- `build_data.py`：行程資料與路線，修改後執行 `python3 build_data.py`，再把 `trip.json` 填入 `template.html` 產生 `index.html`
- `sw.js`、`manifest.webmanifest`：離線與加到主畫面

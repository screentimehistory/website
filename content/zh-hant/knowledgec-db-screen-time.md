---
title: knowledgeC.db 是什麼？如何讀取 Mac 螢幕使用時間資料？
description: knowledgeC.db 是 macOS 記錄 App 使用活動的 SQLite 資料庫，也是螢幕使用時間的資料來源之一。授予「終端機」「完全取用磁碟」權限後，可用內建 sqlite3 讀取副本，但它不是長期備份，通常只保留約四週。新版 macOS 的許多資料已移到 Biome，因此查詢結果未必與畫面報告完全一致。
question: knowledgeC.db 是什麼？如何從中讀取螢幕使用時間？
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db 是 macOS 用來記錄活動的 SQLite 資料庫，例如什麼時間正在使用哪個 App。** 各使用者的檔案位於 `~/Library/Application Support/Knowledge/knowledgeC.db`，是螢幕使用時間的資料來源之一。授予「終端機」「完全取用磁碟」權限後，就能用內建的 `sqlite3` 工具讀取，最好先製作副本再操作。Apple 沒有公開它的規格；它與螢幕使用時間報告一樣，只涵蓋約四週，而且新版 macOS 已將許多使用資料移到稱為 Biome 的新儲存區。

## 檔案在哪裡？裡面有什麼？

檔案位於使用者的「資源庫」，旁邊以 `-wal`、`-shm` 結尾的附屬檔案保存近期寫入內容。主要資料表是 `ZOBJECT`。每一列代表一個事件，有開始時間、結束時間，以及表示事件類型的「stream」名稱。與螢幕使用時間有關的包括：

- `/app/usage`：哪個 App 在前景執行，`ZVALUESTRING` 儲存套件識別碼，例如 `com.apple.Safari`。
- `/app/webUsage`：瀏覽器記錄的網站使用時間。

`ZSTARTDATE` 與 `ZENDDATE` 使用 Mac 絕對時間，也就是從 2001 年 1 月 1 日起算的秒數。加上 978307200 即可得到 Unix 時間。`ZSOURCE` 欄位指向 `ZSOURCE` 資料表，其中包含裝置識別碼，因此能區分從其他裝置同步來的紀錄。

在 `/private/var/db/CoreDuet/Knowledge/` 下也有全系統共用的資料庫，保護更嚴格。要看自己的使用情況，查看使用者「資源庫」中的檔案即可。

## 如何安全讀取？

1. 打開**「蘋果」選單 > 系統設定 > 隱私權與安全性 > 完全取用磁碟**，為**終端機**開啟權限。結束並重新打開「終端機」。
2. 將資料庫與附屬檔案複製到自己的資料夾：`mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. 開啟副本：`sqlite3 ~/kc/knowledgeC.db`
4. 列出 Mac 記錄的 stream：`SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. 查看日期範圍：`SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. 完成後輸入 `.quit`；若不再需要，關閉「終端機」的「完全取用磁碟」權限。

為什麼要先複製？原始檔案正由系統使用。讀取副本不會干擾系統，也不會不小心變更原始資料。記得一併複製 `-wal` 檔案，否則可能缺少最新紀錄。

如果要直接使用現成查詢，將每天各 App 的資料寫入試算表檔案，請看[螢幕使用時間 CSV 匯出教學](/screen-time-csv-export/)。

## 需要注意的限制

- **保存期間同樣短。** 紀錄大致按與螢幕使用時間相同的時程清除，約四週。這不是隱藏的長期資料庫，無法從中找回已刪除的日期。
- **Biome。** 從 macOS 13 與 iOS 16 起，Apple 將許多使用資料記錄在 `~/Library/Biome`，格式沒有公開。依版本不同，`knowledgeC.db` 可能比報告顯示的內容少，部分 stream 也可能是空的。
- **規格未公開，而且會改變。** Apple 可在任何更新中變更資料表和 stream 名稱。今天能用的查詢，更新後可能查不到任何資料。
- **加總結果不一定吻合。** 螢幕使用時間對重疊和極短的使用時段有自己的計算規則，因此你的加總可能不同於 Apple 報告。
- **iPhone 資料。** 只有開啟「在所有裝置上共享」，iPhone 使用資料才會到達 Mac；儲存位置也取決於 macOS 版本。

## 常見問題

### 沒有「完全取用磁碟」權限也能開啟 knowledgeC.db 嗎？

不行。macOS 會保護 Knowledge 資料夾，未取得「完全取用磁碟」權限前，「終端機」或任何 App 都會收到「Operation not permitted」錯誤。這是 macOS 允許讀取螢幕使用時間資料的唯一方式。

### knowledgeC.db 會有比「系統設定」更早的紀錄嗎？

實際上不會。清除時程大致相同，通常只能看到幾週，而不是幾個月。

### iPhone 也有 knowledgeC.db 嗎？

iOS 有類似資料庫，但一般 iPhone 無法存取。App 和使用者都不能開啟，因此 Mac 才是讀取這類資料的實際可行選擇。

### 可以刪除或編輯它嗎？

不要這麼做。編輯系統資料庫可能破壞螢幕使用時間或其他功能，也沒有好處。請只操作副本。

## Screen Time History 能幫上什麼忙？

[Screen Time History](/) 是一款 Mac App，透過「完全取用磁碟」權限讀取螢幕使用時間資料，讓你不必自行寫查詢或追蹤格式變化。它從安裝當天起保存每天的紀錄，開啟「在所有裝置上共享」後也包含 iPhone，但無法找回系統已移除的日期。

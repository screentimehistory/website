---
title: Mac 螢幕使用時間歷史紀錄怎麼看？
description: 在 Mac 打開「系統設定 > 螢幕使用時間 > App 與網站活動」，用日期旁的箭頭或「日期」彈出式選單，就能查看過去每天或每週的使用情況，也能選擇單一裝置或所有裝置。不過歷史紀錄只保留約四週，更早的日期會由 macOS 刪除，沒有設定、匯出選項或 iCloud 副本能延長保存。
question: 如何查看 Mac 過去的螢幕使用時間紀錄？
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**打開「系統設定 > 螢幕使用時間 > App 與網站活動」，再用箭頭或「日期」彈出式選單往回查看。** 你可以看單日或整週，只看 Mac，或合併所有裝置。歷史紀錄只到約四週前：更早的日期會被 macOS 刪除，沒有設定、匯出功能或 iCloud 副本能替你保留更久。

## 在 Mac 查看過去每天與每週的紀錄

1. 選擇**「蘋果」選單** > **系統設定**，按側邊欄的**螢幕使用時間**。
2. 按**App 與網站活動**。
3. 從**裝置**彈出式選單選擇這部 Mac、iPhone，或**所有裝置**。
4. 用**左右箭頭**逐日切換，或打開**日期彈出式選單**選擇某一週，例如**上週**。
5. 用圖表下方的**顯示**彈出式選單切換 App 與類別，再按某個 App，查看它在該期間的使用時間。
6. 按**今天**回到當天。

要看拿起頻率和通知的歷史紀錄，回到螢幕使用時間面板，打開**拿起頻率**或**通知**；它們也有類似的日期控制項。

如果**裝置**彈出式選單沒有 iPhone，請在 iPhone 和 Mac 都開啟**在所有裝置上共享**。設定方式見 [Mac 上的螢幕使用時間](/screen-time-on-mac/)。

## 能查到多久以前？為什麼？

Apple 沒有公布明確數字，但 Mac 報告大致和 iPhone 一樣，只保留約四週。某一天超出期限後，就會從「系統設定」及底層資料庫中消失。沒有每月或每年檢視，因此「我三月用了多久 Mac？」這類問題，無法只靠 Apple 的報告回答。詳見[螢幕使用時間能查到多久以前](/see-screen-time-from-months-ago/)。

## 歷史紀錄存放在哪裡？

Mac 的螢幕使用時間資料存放在系統資料庫，而不是能直接打開查看的檔案。過去主要是 `~/Library/Application Support/Knowledge/` 中的 `knowledgeC.db`；App 使用紀錄在 `ZOBJECT` 資料表內，以 `/app/usage` 等 stream 名稱儲存。從 macOS 13 起，Apple 也將許多資料記錄在 Biome（`~/Library/Biome`），格式未公開，且會隨版本變更。

讀取這些檔案需要授予「終端機」或其他工具「完全取用磁碟」權限。如果要嘗試，請先複製檔案，再查詢副本。這些紀錄也只有同樣短的保存範圍，因此不會找到更早的歷史。詳見 [knowledgeC.db 與螢幕使用時間](/knowledgec-db-screen-time/)。

## 常見問題

### 可以從 Mac 匯出螢幕使用時間歷史紀錄嗎？

「系統設定」不行，因為沒有匯出按鈕。可用的方式是截圖、手動抄下數字、自行查詢資料庫，或使用能讀取它的 App。詳見[在 Mac 匯出螢幕使用時間](/export-screen-time-data-mac/)。

### 為什麼 Mac 顯示的天數比 iPhone 少？

每部裝置都從開啟螢幕使用時間時開始保留自己的近期紀錄。如果 Mac 最近才開啟螢幕使用時間或「在所有裝置上共享」，或曾重置、改登入其他 Apple 帳號，能顯示的資料就比較少。

### Time Machine 備份會保留舊的螢幕使用時間嗎？

Time Machine 備份可能包含這些系統資料庫的副本，但 Apple 沒有提供從中還原螢幕使用時間紀錄的方法，手動替換系統資料庫也可能造成問題。不要把它當成可靠的歷史紀錄。

## Screen Time History 能幫上什麼忙？

[Screen Time History](/) 是一款 Mac App，取得你的授權（「完全取用磁碟」權限）後，讀取相同資料，從安裝當天起保存每天的紀錄，提供每月與每年檢視、每日平均、各 App 使用時間，以及整段紀錄的匯出。開啟「在所有裝置上共享」後也包含 iPhone。它無法還原安裝前 macOS 已刪除的日期。

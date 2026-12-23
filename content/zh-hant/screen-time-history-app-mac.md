---
title: Mac 版 Screen Time History 功能與設定教學
description: Screen Time History 是一款 Mac App，從安裝當天起每天保存螢幕使用時間，不受 Apple 約四週的保存期限限制。開啟「在所有裝置上共享」後也能保留 iPhone 資料，提供每月、每年檢視、比較與匯出。設定需幾分鐘，需 macOS 14 或以上版本及「完全取用磁碟」權限，但無法找回已刪除的日期。
question: 有能保存螢幕使用時間歷史紀錄的 Mac App 嗎？
updated: 2026-12-01
related: keep-screen-time-history-forever, screen-time-history-vs-apple-screen-time, mac-screen-time-history, share-across-devices-not-working, export-screen-time-data-mac
schema: howto
faq: true
---
**有，Screen Time History 是一款每天保存螢幕使用時間的 Mac App，避免資料在 Apple 約四週的期限後消失。** 它讀取 Mac 原本就會記錄的螢幕使用時間，開啟「在所有裝置上共享」後也包含 iPhone。需要 macOS 14 或以上版本，以及「完全取用磁碟」權限。歷史紀錄從安裝當天開始，無法找回 Apple 已刪除的日期。

## 設定方式

1. 從[下載頁面](/)取得 App，打開 DMG。
2. 將 **Screen Time History** 拖到**應用程式**檔案夾，再從該處開啟。
3. 打開**「蘋果」選單** > **系統設定** > **隱私權與安全性** > **完全取用磁碟**。
4. 開啟 **Screen Time History** 旁的開關。如果未列出，按新增（+），從「應用程式」選取它。若 App 要求重新開啟，照提示操作。
5. 在 iPhone 打開**設定** > **螢幕使用時間** > **管理螢幕使用時間**，開啟**在所有裝置上共享**（iOS 26 或更早版本直接位於**設定** > **螢幕使用時間**）。
6. 在 Mac 打開**系統設定** > **螢幕使用時間**，也開啟**在所有裝置上共享**。兩部裝置必須使用同一個 Apple 帳號。

這款 App 已通過 Apple 公證，並會自行更新。如果 iPhone 資料沒有立刻出現，請讓 iCloud 有時間同步，或參閱[「在所有裝置上共享」無法同步](/share-across-devices-not-working/)。

## 可以查看哪些內容？

- 任一天、週、月或年的**總時間與每日平均**，以及和上一個期間相比的變化。
- 每天或每個期間的**類別**與**最常使用的 App**。
- **時段熱圖**，包含夜間、上午、下午和晚上的總時間。
- **拿起頻率**與**每次拿起後最先使用的 App**。
- **並列顯示 iPhone 與 Mac**，看出時間來自哪部裝置。
- **匯出**整段已保存紀錄中每天各 App 的使用時間。

## 為什麼需要「完全取用磁碟」權限？

macOS 將螢幕使用時間存放在受保護的系統資料庫。「完全取用磁碟」權限是 macOS 允許 App 讀取它們的唯一方式。這款 App 使用該權限讀取螢幕使用時間資料，不需要註冊帳號。

## 隱私權

不需要帳號，也沒有使用分析。保存的紀錄會備份到你自己 iCloud 中的 App 資料夾，不會傳送任何資料給開發者。

## 使用前要了解的限制

- **紀錄從安裝當天開始。** 安裝前 Apple 已刪除的日期，這款 App 或任何人都無法找回。越早安裝，留下的紀錄越多。
- **需要 Mac。** 它在 macOS 14 或以上版本的 Mac 執行。
- **iPhone 資料依賴 Apple 同步。** 兩部裝置都必須開啟「在所有裝置上共享」並使用同一個 Apple 帳號，否則只會包含 Mac。Apple 系統同步延遲時，App 裡的 iPhone 資料也會延遲。
- **顯示的是 Apple 記錄的數字。** 如果螢幕使用時間算錯，這款 App 也會顯示相同數字。詳見[螢幕使用時間為什麼不準](/screen-time-wrong/)。
- **不會封鎖 App。** 沒有「使用時限」或「螢幕使用時間排程」（iOS 26 或更早版本為「停用時間」與「App 限制」），也沒有分級保護控制。這些功能請繼續使用 Apple 的螢幕使用時間；兩者可以一起使用。並列比較見 [Screen Time History 與 Apple 螢幕使用時間](/screen-time-history-vs-apple-screen-time/)。

## 常見問題

### 沒有 Mac 也能用嗎？

不能。它在 Mac 執行並讀取 Mac 上的螢幕使用時間資料。iPhone 資料透過「在所有裝置上共享」傳來。

### 它會改動螢幕使用時間設定嗎？

不會。它只讀取螢幕使用時間，不封鎖或限制 App，也不取代 Apple 的控制功能。Apple 的螢幕使用時間會照常運作。

### 如果重裝 macOS 或換新 Mac 呢？

保存的紀錄會備份到你自己 iCloud 中的 App 資料夾，不是只存在單一 Mac 的磁碟上。

## Screen Time History 能幫上什麼忙？

這篇介紹的就是 [Screen Time History](/) 本身。簡單說：盡早安裝，在 iPhone 和 Mac 都開啟「在所有裝置上共享」，之後每天的螢幕使用時間就會保留下來，用於每月與每年檢視、比較及匯出，不再受 Apple 四週範圍限制。

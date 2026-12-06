---
title: Screen Time History 與 Apple 螢幕使用時間有什麼不同？
description: Apple 的螢幕使用時間會記錄使用情況，提供使用限制與分級保護控制，但只保留約四週。Screen Time History 則是讀取相同資料的 Mac App，從安裝當天起長期保存，提供每月、每年檢視、比較和匯出，不會封鎖或限制 App。兩者用途不同，可以一起使用；後者需要前者持續開啟，也不能找回已刪除日期。
question: Screen Time History 和 Apple 內建螢幕使用時間差在哪裡？
updated: 2026-12-01
related: screen-time-history-app-mac, keep-screen-time-history-forever, see-screen-time-from-months-ago, export-screen-time-data-mac, mac-screen-time-history
faq: true
---
**用途不同，而且可以一起使用。** Apple 的螢幕使用時間會測量使用情況，也能進行控制：「使用時限」與「螢幕使用時間排程」（iOS 26 或更早版本為「App 限制」與「停用時間」）、通訊限制及分級保護控制，但只顯示最近約四週。Screen Time History 是讀取並保存相同資料的 Mac App，讓你日後回顧幾個月或幾年的紀錄；它本身沒有控制功能。多數使用者會繼續開啟 Apple 的螢幕使用時間，因為 Screen Time History 依賴它運作。

## 功能比較

| | Apple 螢幕使用時間 | Screen Time History |
|---|---|---|
| 歷史紀錄 | 約四週，之後刪除 | 從安裝當天起的每一天 |
| 檢視範圍 | 每天、每週 | 每天、每週、每月、每年 |
| 平均值與變化 | 每日平均、與上週相比的百分比 | 每日平均，以及與上一個期間相比的變化 |
| 各 App 時間 | 有，涵蓋近期日期與週次 | 有，可查看整段歷史中每天或各期間的資料 |
| 拿起頻率 | 有，也包含拿起後最先使用的 App | 有，也包含每次拿起後最先使用的 App |
| 使用時段 | 單日每小時長條圖 | 熱圖，以及夜間、上午、下午與晚上總時間 |
| 通知報告 | 有 | 無 |
| iPhone 與 Mac | 分裝置查看或合併所有裝置 | 並列顯示，透過「在所有裝置上共享」包含 iPhone |
| 使用時限、螢幕使用時間排程（iOS 26 或更早版本為 App 限制、停用時間）、通訊限制 | 有 | 無 |
| 內容與隱私權限制、家人共享控制 | 有 | 無 |
| 匯出 | 無 | 整段歷史中每天各 App 的使用時間 |
| 運作裝置 | iPhone、iPad、Mac 等 | Mac（macOS 14 或以上版本）；iPhone App 即將推出 |
| 找回已刪除日期 | 無法 | 無法（紀錄從安裝當天開始） |

## Apple 螢幕使用時間能做、Screen Time History 不能做的事

Apple 的螢幕使用時間不只是報告，也是控制工具。它能在指定時段以外封鎖 App、限制 App 或類別每天可用多久、限制誰能聯絡你或孩子、過濾網頁內容與購買項目，以及透過「家人共享」管理孩子的裝置。Apple 的 [Mac「App 與網站活動」指南](https://support.apple.com/guide/mac-help/view-app-website-activity-settings-screen-mchle37ec855/mac)示範了如何直接從報告新增限制。各功能的確切名稱會因 iOS 與 macOS 版本而異。

Screen Time History 沒有上述功能。它不會封鎖、限制或過濾任何內容，也不是分級保護控制 App。如果需要限制功能，請繼續使用 Apple 的設定。

## Screen Time History 增加了什麼？

主要差別在保存時間。Apple 約四週後就會刪除舊日期，因此像「今年春天比去年春天少用手機嗎？」這類問題，無法在「設定」中找到答案。Screen Time History 每天保存當天的紀錄，讓你打開安裝後任一天、週、月或年，查看各 App 時間、類別、拿起頻率與使用時段模式，也能匯出所有已保存紀錄中每天各 App 的時間。

## 兩者如何搭配？

Screen Time History 讀取 Apple 螢幕使用時間記錄的資料，不會自行追蹤使用情況。因此：

- Apple 的 **App 與網站活動**必須保持開啟。關閉後會停止產生新資料，並刪除 Apple 在該裝置保存的紀錄。
- 要包含 iPhone，iPhone 與 Mac 都必須開啟**在所有裝置上共享**，並使用同一個 Apple 帳號，讓 iPhone 使用資料同步到 Mac。
- App 需要**完全取用磁碟**權限，因為這是 macOS 允許 App 讀取螢幕使用時間資料的唯一方式。
- 兩者讀取相同紀錄，因此近期日期應與「系統設定」顯示的數字十分接近。

## 常見問題

### 兩個都需要嗎？

如果想保留長期紀錄，是的。Screen Time History 需要 Apple 螢幕使用時間保持開啟。不使用 Apple 的限制功能也沒關係，仍可使用它的追蹤功能。

### Screen Time History 能取代分級保護控制嗎？

不能。它沒有「使用時限」、「螢幕使用時間排程」（「App 限制」、「停用時間」）、內容過濾或「家人共享」控制。這些請使用 Apple 的螢幕使用時間。

### Screen Time History 能看到比 Apple 報告更多的資料嗎？

不能。它讀取相同資料，差別是 Apple 刪除後它仍保留，並能顯示更長的期間。

### 保存的紀錄放在哪裡？

資料留在你的 Mac，並備份到你自己 iCloud 中的 App 資料夾。不需要帳號，沒有使用分析，也不會傳送任何資料給開發者。

## Screen Time History 能幫上什麼忙？

如果你想了解過去，例如上個月、去年，或習慣隨時間的變化，[Screen Time History](/) 能從安裝當天起，補上 Apple 四週範圍以外的空缺。如果你想限制或封鎖使用，它就幫不上忙；Apple 的螢幕使用時間才是適合的工具。

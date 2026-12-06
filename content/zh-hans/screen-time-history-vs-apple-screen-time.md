---
title: Screen Time History 和 Apple 屏幕使用时间有什么区别？
description: Apple 的屏幕使用时间负责统计用量、设置限额和家长控制，但只显示约四周历史。Screen Time History 是配合它使用的 Mac App，从安装当天起保存每天记录，支持按月、按年回顾和导出，却不阻止或限制 App。两者读取相同数据，需要保持 Apple 的活动统计开启，也都无法恢复已经删除的日期。
question: Screen Time History 与 Apple 自带的屏幕使用时间有何不同？
updated: 2026-12-01
related: screen-time-history-app-mac, keep-screen-time-history-forever, see-screen-time-from-months-ago, export-screen-time-data-mac, mac-screen-time-history
faq: true
---
**两者分工不同，可以配合使用。** Apple 的屏幕使用时间既统计用量，也能控制使用：提供“时间额度”和“屏幕时间安排”（iOS 26 及更早版本为“App 限额”和“停用时间”）、通信限制及家长控制，但只显示最近约四周。Screen Time History 是一款 Mac App，读取并保存相同的屏幕使用时间数据，让你之后按月、按年回顾；它自己没有控制功能。使用它时通常仍需开启 Apple 的屏幕使用时间，因为它依赖后者。

## 功能对比

| | Apple 屏幕使用时间 | Screen Time History |
|---|---|---|
| 历史记录 | 约四周，之后删除 | 安装当天起的每一天 |
| 查看范围 | 天、周 | 天、周、月、年 |
| 平均值和变化 | 日均时长、相较上周的百分比 | 日均时长及相较上一周期的变化 |
| 各 App 时长 | 有，限近期日期和周 | 有，可按天或按时段查看整个历史 |
| 拿起次数 | 有，含拿起后首先使用的 App | 有，含每次拿起后首先使用的 App |
| 一天中的时段 | 单日逐小时柱状图 | 热力图及夜间、上午、下午和晚间总时长 |
| 通知报告 | 有 | 无 |
| iPhone 和 Mac | 单台或所有设备合并 | 并排显示，通过“在设备之间共享”包含 iPhone |
| 时间额度、屏幕时间安排（iOS 26 及更早版本为 App 限额、停用时间）、通信限制 | 有 | 无 |
| 内容和隐私访问限制、家人共享控制 | 有 | 无 |
| 导出 | 无 | 整个历史中的每日各 App 时长 |
| 运行平台 | iPhone、iPad、Mac 等 | Mac（macOS 14 或更高版本）；iPhone 版即将推出 |
| 恢复已删除日期 | 不可能 | 不可能（历史从安装时开始） |

## Apple 的屏幕使用时间有哪些独有功能

Apple 的屏幕使用时间不只是报告，也是控制工具。它可以在规定时段之外阻止 App 使用、为某个 App 或类别设置每日额度、限制哪些人能联系你或孩子、过滤网页内容和购买，并通过“家人共享”管理孩子的设备。Apple 的 [Mac“App 与网站活动”指南](https://support.apple.com/guide/mac-help/view-app-website-activity-settings-screen-mchle37ec855/mac)展示了如何直接在报告中添加限额。这些功能的具体名称会随 iOS 和 macOS 版本而异。

Screen Time History 没有这些功能。它不阻止、限制或过滤任何内容，也不是家长控制 App。如果需要限额，请继续使用 Apple 的设置。

## Screen Time History 增加了什么

主要区别在于时间跨度。Apple 大约四周后就删除旧日期，因此“今年春天是不是比去年春天少用手机了”这类问题，无法在“设置”中得到答案。Screen Time History 随每天的数据产生而保存，让你打开安装之后任意一天、一周、一个月或一年，查看各 App 时长、类别、拿起次数和一天中的使用规律，也能导出所有已保存记录中的每日各 App 时长。

## 两者怎么配合

Screen Time History 读取 Apple 屏幕使用时间记录的数据，不自行追踪使用情况。这意味着：

- 必须保持 Apple 的 **App 与网站活动**开启。关闭会停止产生新数据，并删除 Apple 在这台设备上保留的记录。
- 要获取 iPhone 数据，iPhone 和 Mac 都必须开启**在设备之间共享**并登录同一 Apple 账户，让 iPhone 的使用情况同步到 Mac。
- App 需要**完全磁盘访问权限**，因为这是 macOS 允许 App 读取屏幕使用时间数据的唯一方式。
- 两者读取相同记录，所以近期日期应与“系统设置”中的数字很接近。

## 常见问题

### 两个都需要吗？

如果要长期历史，就都需要。Screen Time History 依赖 Apple 的屏幕使用时间保持开启。你可以完全不用 Apple 的限额功能，只使用它的统计。

### Screen Time History 能代替家长控制吗？

不能。它没有“时间额度”“屏幕时间安排”（App 限额、停用时间）、内容过滤或家人共享控制。请使用 Apple 的屏幕使用时间来完成这些事。

### Screen Time History 能看到比 Apple 报告更多的数据吗？

不能。它读取的是同样的数据，区别是会在 Apple 删除之后继续保留，并显示更长的时间范围。

### 保存的历史存在哪里？

保留在你的 Mac 上，并备份到你自己 iCloud 中的 App 文件夹。无需账户，没有分析追踪，也不会向开发者发送任何内容。

## Screen Time History 能帮上什么忙

如果你想了解过去，例如上个月、去年，或自己的习惯如何随时间变化，[Screen Time History](/) 会从安装当天起补足 Apple 四周范围的不足。如果你需要限制或阻止使用，它帮不上忙；Apple 的屏幕使用时间才是合适工具。

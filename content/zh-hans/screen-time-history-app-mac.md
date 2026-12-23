---
title: Screen Time History Mac 版有什么用，怎么设置？
description: Screen Time History 是一款 Mac App，从安装当天起保存每天的屏幕使用时间，避免记录在 Apple 约四周的保留期后消失。需要 macOS 14 或更高版本及完全磁盘访问权限；iPhone 与 Mac 开启“在设备之间共享”后也能包含手机数据。设置只需几分钟，但无法恢复安装前已被删除的日期。
question: 有没有能长期保存屏幕使用时间历史的 Mac App？
updated: 2026-12-01
related: keep-screen-time-history-forever, screen-time-history-vs-apple-screen-time, mac-screen-time-history, share-across-devices-not-working, export-screen-time-data-mac
schema: howto
faq: true
---
**有，Screen Time History 是一款每天保存屏幕使用时间的 Mac App，让记录不会在 Apple 约四周的保留期后丢失。** 它读取 Mac 已记录的相同数据，开启“在设备之间共享”后也包含 iPhone。需要 macOS 14 或更高版本及完全磁盘访问权限。历史从安装当天开始，无法找回 Apple 已经删除的日期。

## 设置步骤

1. 从[下载页面](/)获取 App，打开 DMG。
2. 将 **Screen Time History** 拖入**应用程序**文件夹，再从那里打开。
3. 打开**苹果菜单** > **系统设置** > **隐私与安全性** > **完全磁盘访问权限**。
4. 开启 **Screen Time History** 旁的开关。如果列表中没有，点按添加（+）按钮，从“应用程序”中选取。App 提示时，请重新打开它。
5. 在 iPhone 打开**设置** > **屏幕使用时间** > **管理屏幕使用时间**，开启**在设备之间共享**（iOS 26 及更早版本直接位于**设置** > **屏幕使用时间**）。
6. 在 Mac 打开**系统设置** > **屏幕使用时间**，同样开启**在设备之间共享**。两台设备必须使用同一 Apple 账户。

App 已通过 Apple 公证，并支持自动更新。如果 iPhone 数据没有立即出现，请给 iCloud 一些时间同步，或参见[“在设备之间共享”无法使用](/share-across-devices-not-working/)。

## 可以查看什么

- 任意一天、一周、一个月或一年的**总时长和日均时长**，以及相较上一周期的变化。
- 每天或每个时段的**类别**与**最常用 App**。
- **按时段的热力图**，以及夜间、上午、下午和晚间的总时长。
- **拿起次数**及**每次拿起后首先使用的 App**。
- **并排查看 iPhone 和 Mac**，分清时长来自哪台设备。
- **导出**整个已保存历史中的每日各 App 时长。

## 为什么需要完全磁盘访问权限

macOS 将屏幕使用时间存放在受保护的系统数据库中。完全磁盘访问权限是 macOS 允许 App 读取这些数据库的唯一方式。App 用此权限读取屏幕使用时间，不需要注册账户。

## 隐私

无需账户，没有分析追踪。保存的历史会备份到你自己 iCloud 中的 App 文件夹内，不会向开发者发送任何内容。

## 需要了解的限制

- **历史从安装当天开始。** 安装前被 Apple 删除的日期，无论这款 App 还是其他人都无法恢复。越早安装，能保留的就越多。
- **需要 Mac。** 运行于 macOS 14 或更高版本的 Mac。
- **iPhone 数据依赖 Apple 的同步。** 两台设备都必须开启“在设备之间共享”并使用同一 Apple 账户，否则只包含 Mac 的使用情况。Apple 系统的同步延迟，也会让 App 中的 iPhone 数据延迟。
- **显示的是 Apple 记录的内容。** 如果屏幕使用时间统计有误，App 显示的数字也相同。参见[屏幕使用时间为什么会不准确](/screen-time-wrong/)。
- **不会阻止使用 App。** 它没有“时间额度”或“屏幕时间安排”（iOS 26 及更早版本为“停用时间”和“App 限额”），也没有家长控制。这些功能请继续用 Apple 的屏幕使用时间；本 App 与它配合使用。详细对比见[Screen Time History 与 Apple 屏幕使用时间](/screen-time-history-vs-apple-screen-time/)。

## 常见问题

### 没有 Mac 能用吗？

不能。App 在 Mac 上运行并读取数据，iPhone 数据通过“在设备之间共享”传过来。

### 会更改我的屏幕使用时间设置吗？

不会。它只读取屏幕使用时间，不阻止或限制 App，也不替代 Apple 的控制功能。Apple 的屏幕使用时间仍照常运行。

### 重装 macOS 或更换 Mac 后怎么办？

已保存历史会备份到你自己 iCloud 中的 App 文件夹，不是只存放在某台 Mac 的磁盘上。

## Screen Time History 能帮上什么忙

这篇介绍的就是 [Screen Time History](/) 本身。简单说，尽早安装，在 iPhone 和 Mac 开启“在设备之间共享”，此后每天的屏幕使用时间就能保留下来，用于按月、按年查看、对比和导出，不再受 Apple 四周保留范围限制。

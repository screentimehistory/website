---
title: Mac 的 knowledgeC.db 是什么？怎么读取屏幕使用时间？
description: knowledgeC.db 是 macOS 记录 App 使用活动的 SQLite 数据库，也是屏幕使用时间的数据来源之一。给终端完全磁盘访问权限后，可以复制数据库并用 sqlite3 查询。它没有公开文档，通常也只保留约四周，不是旧记录的隐藏存档；较新系统还把大量使用数据存放在 Biome 中，结果可能不完整。
question: knowledgeC.db 是什么，怎么用它读取屏幕使用时间？
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db 是 macOS 用来记录活动的 SQLite 数据库，例如哪个 App 在什么时间被使用。** 每位用户的副本位于 `~/Library/Application Support/Knowledge/knowledgeC.db`，它是屏幕使用时间的数据来源之一。给“终端”完全磁盘访问权限后，可以用自带的 `sqlite3` 工具读取，最好只查询副本。它没有公开文档，覆盖范围也与屏幕使用时间报告相近，约四周；较新的 macOS 已将大量使用数据转移到名为 Biome 的新存储中。

## 文件在哪里，里面有什么

文件位于用户“资源库”中，旁边名称以 `-wal` 和 `-shm` 结尾的配套文件存有最近写入的数据。主表是 `ZOBJECT`，每行是一条事件，包含开始时间、结束时间，以及说明事件类型的“流”名称。与屏幕使用时间相关的有：

- `/app/usage`：前台使用的是哪个 App，`ZVALUESTRING` 保存软件包标识符（例如 `com.apple.Safari`）。
- `/app/webUsage`：浏览器记录的网站使用时长。

`ZSTARTDATE` 和 `ZENDDATE` 使用 Mac 绝对时间，即从 2001 年 1 月 1 日起经过的秒数。加上 978307200 即可转换为 Unix 时间。`ZSOURCE` 列指向 `ZSOURCE` 表，其中包含设备标识符，可以据此区分从其他设备同步过来的记录。

`/private/var/db/CoreDuet/Knowledge/` 下还有系统级副本，保护更严格。要查看自己的使用情况，看用户“资源库”里的那份即可。

## 如何安全读取

1. 打开**苹果菜单 > 系统设置 > 隐私与安全性 > 完全磁盘访问权限**，为**终端**开启权限。退出并重新打开“终端”。
2. 把数据库及配套文件复制到自己的文件夹：`mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. 打开副本：`sqlite3 ~/kc/knowledgeC.db`
4. 列出这台 Mac 记录的流：`SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. 查看日期范围：`SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. 完成后输入 `.quit`；不再需要权限时，关闭“终端”的完全磁盘访问权限。

为什么先复制：原文件正在被系统使用。读取副本不会干扰系统，也不会意外修改数据。`-wal` 文件也要一起复制，否则可能缺少最新记录。

要直接使用按 App、按天汇总并输出电子表格文件的查询，见[导出屏幕使用时间 CSV](/screen-time-csv-export/)。

## 需要了解的局限

- **保留范围同样很短。** 记录的清理周期与屏幕使用时间大致相同，约四周。数据库不是隐藏的长期存档，无法从中找回已删除日期。
- **Biome。** 自 macOS 13 和 iOS 16 起，Apple 把大量使用数据记录到 `~/Library/Biome` 下的 Biome 中，格式没有公开。不同系统版本下，`knowledgeC.db` 可能比报告少一些内容，部分流也可能为空。
- **没有文档，且会变化。** Apple 可在任何更新中更改表名和流名称。今天有效的查询，更新后可能查不到任何结果。
- **总数不一定一致。** 屏幕使用时间会对重叠及极短的使用片段应用自己的规则，所以自行求和可能与 Apple 报告不同。
- **iPhone 数据。** 只有开启“在设备之间共享”，iPhone 使用情况才会到达 Mac；具体存储位置取决于 macOS 版本。

## 常见问题

### 没有完全磁盘访问权限能打开 knowledgeC.db 吗？

不能。macOS 保护着 Knowledge 文件夹，未获完全磁盘访问权限时，“终端”（或任何 App）会提示“Operation not permitted”。这是 macOS 允许读取屏幕使用时间数据的唯一方式。

### knowledgeC.db 的数据会比“系统设置”更早吗？

实际通常不会。它们的清理周期相近，所以一般只能看到几周，而不是几个月。

### iPhone 上有 knowledgeC.db 吗？

iOS 有类似数据库，但普通 iPhone 无法访问。App 和用户都不能直接打开，因此读取这类数据，Mac 才是实际可行的平台。

### 可以删除或修改它吗？

不要这样做。编辑系统数据库可能破坏屏幕使用时间或其他功能，也没有好处。只操作副本。

## Screen Time History 能帮上什么忙

[Screen Time History](/) 是一款 Mac App，通过完全磁盘访问权限读取屏幕使用时间，省去自己写查询和跟进格式变化的麻烦。它从安装当天起保存每天的数据，开启“在设备之间共享”后包含 iPhone，但无法恢复系统已经删除的日期。

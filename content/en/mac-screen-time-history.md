---
title: How to see Screen Time history on a Mac
description: On a Mac, Screen Time history is in System Settings > Screen Time > App & Website Activity, using the Date pop-up menu. It goes back about four weeks.
question: How do I see my Screen Time history on Mac?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Open System Settings > Screen Time > App & Website Activity, then step back with the arrows or the Date pop-up menu.** You can view single days or whole weeks, for the Mac alone or for all your devices. The history only goes back about four weeks: older days are deleted by macOS, and there's no setting, export or iCloud copy that keeps them longer.

## View past days and weeks on Mac

1. Choose **Apple menu** > **System Settings** and click **Screen Time** in the sidebar.
2. Click **App & Website Activity**.
3. Use the **Device** pop-up menu to pick this Mac, your iPhone, or **All Devices**.
4. Use the **left and right arrows** to move one day at a time, or open the **Date pop-up menu** and choose a week such as **Last Week**.
5. Under the chart, use the **Show** pop-up menu to switch between apps and categories, and click an app to see its time for that period.
6. Click **Today** to jump back to the current day.

For pickups and notifications history, go back to the Screen Time pane and open **Pickups** or **Notifications**; they have similar date controls.

If your iPhone isn't in the **Device** pop-up menu, turn on **Share Across Devices** on both the iPhone and the Mac. See [Screen Time on Mac](/screen-time-on-mac/) for setup.

## How far back it goes, and why

Apple doesn't publish a number, but the Mac report keeps roughly the same four weeks as iPhone. Once a day ages out it's gone from System Settings and from the underlying database. There's no month or year view, so questions like "how much did I use my Mac in March?" can't be answered from Apple's report alone. More detail: [how far back Screen Time goes](/see-screen-time-from-months-ago/).

## Where the history lives on disk

Screen Time data on a Mac is stored in system databases, not in a file you can open. Historically the main one is `knowledgeC.db` in `~/Library/Application Support/Knowledge/`, with app usage in the `ZOBJECT` table under stream names like `/app/usage`. Since macOS 13 Apple also records much of this in Biome (`~/Library/Biome`), whose formats are undocumented and change between versions.

Reading these files requires granting Full Disk Access to Terminal or another tool. If you try it, copy the file first and query the copy. The records cover the same short window, so this doesn't uncover older history. See [knowledgeC.db and Screen Time](/knowledgec-db-screen-time/).

## Common questions

### Can I export Screen Time history from my Mac?

Not from System Settings; there's no export button. The options are screenshots, copying numbers by hand, querying the database yourself, or using an app that reads it. See [export Screen Time data on Mac](/export-screen-time-data-mac/).

### Why does my Mac show fewer days than my iPhone?

Each device keeps its own window from when Screen Time was turned on there. If Screen Time or Share Across Devices was turned on recently on the Mac, or the Mac was reset or signed in to a different Apple Account, it has less to show.

### Does a Time Machine backup keep old Screen Time?

A Time Machine backup may include copies of these system databases, but Apple doesn't offer any way to restore Screen Time history from one, and swapping system databases by hand can cause problems. Don't rely on it as a history.

## Where Screen Time History helps

[Screen Time History](/) is a FREE Mac app that reads this same data with your permission (Full Disk Access) and keeps every day from the day you install it, so you get month and year views, daily averages, per-app time and an export of your whole history. With Share Across Devices on, your iPhone is included. It can't restore days macOS deleted before it was installed.

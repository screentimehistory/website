---
title: Can you back up Screen Time history? What actually works
description: iCloud and iPhone backups don't preserve old Screen Time reports, and sync isn't an archive. How to keep your own copy with screenshots, a log or a Mac app.
question: How do I back up my Screen Time history?
updated: 2026-12-02
related: keep-screen-time-history-forever, screen-time-new-iphone, export-screen-time-data-mac, screen-time-history-privacy-local, see-screen-time-from-months-ago
faq: true
---
**Apple gives you no way to back up Screen Time history.** The report keeps about four weeks and deletes older days, and restoring an iPhone backup or setting up a new device doesn't bring old reports back. iCloud's Share Across Devices syncs the same short window between your devices; it isn't an archive. To keep a copy, you have to save it yourself, by hand or with an app that records each day.

## What doesn't work as a backup

- **iCloud Backup or a computer backup of your iPhone.** Old Screen Time reports generally don't come back after a restore; see [Screen Time on a new iPhone](/screen-time-new-iphone/).
- **Share Across Devices.** It shows the same recent weeks on every device signed in to your Apple Account, and deletes old days on the same schedule. If the history is wiped on one device, it isn't kept somewhere else.
- **Time Machine on a Mac.** It copies your files, but Screen Time lives in protected system databases that macOS manages and prunes, and restoring old databases isn't a supported way to see old reports.
- **Asking Apple Support.** Apple can't retrieve deleted usage data.

Why Apple's data disappears in the first place: [why Screen Time history disappears](/keep-screen-time-history-forever/).

## Ways to keep your own copy

### 1. Weekly screenshots (iPhone or Mac)

1. Every Sunday or Monday, open **Settings > Screen Time > Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**) and tap **Week**.
2. Take a screenshot of the chart, then scroll and screenshot the app list.
3. On a Mac, open **System Settings > Screen Time > App & Website Activity**, choose **Last Week**, and press **Shift-Command-4** to capture the window.
4. Put them in one album or folder.

Free and simple, but it's only pictures: you can't add them up or chart them later without retyping.

### 2. A weekly log

Copy the week's total, daily average, pickups and your top apps into a spreadsheet or note. It takes a few minutes and gives you numbers you can compare over months. Templates and formulas: [screen time spreadsheet](/screen-time-spreadsheet/).

### 3. Export the raw data on a Mac

The Mac's Screen Time databases can be read and exported with Terminal and Full Disk Access. It's the most detailed option but technical, and it only contains the last few weeks, so you have to repeat it regularly. See [export Screen Time data on Mac](/export-screen-time-data-mac/).

### 4. An app that saves every day automatically

A Mac app with Full Disk Access can read Screen Time each day and keep it, which removes the "remember every week" step. Comparison of the approaches: [keep Screen Time history forever](/keep-screen-time-history-forever/).

## Before something wipes your history

If you're about to do any of these, save what you have first:

- turning **App & Website Activity** off and on,
- signing out of your Apple Account or switching accounts,
- erasing a device or setting up a new one,
- a major iOS or macOS update, if you've had trouble before (see [Screen Time reset after an iOS update](/screen-time-reset-after-ios-update/)).

A screenshot of each week still in the report takes a couple of minutes and covers you for up to about four weeks back.

## Common questions

### Does iCloud back up Screen Time?

iCloud syncs your recent Screen Time between devices when Share Across Devices is on, and Apple says that sync is end-to-end encrypted. It doesn't keep a history beyond Apple's roughly four-week window, so it isn't a backup in the usual sense.

### Will my Screen Time transfer to a new iPhone?

Settings like limits can carry over with your Apple Account, but the old usage history generally doesn't. Save it before you switch; see [Screen Time on a new iPhone](/screen-time-new-iphone/).

### Can I back up Screen Time from months ago?

Only what's still in the report, about the last four weeks. Older days are already gone; see [how far back Screen Time goes](/see-screen-time-from-months-ago/).

## Where Screen Time History helps

[Screen Time History](/) is a Mac app that saves every day of Screen Time from the day you install it, including your iPhone when Share Across Devices is on, and backs up that saved history to your own iCloud. There's no account and no analytics. It can't back up days that Apple deleted before you installed it.

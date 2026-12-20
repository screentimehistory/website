---
title: Screen Time History for Mac: what it does and how to set it up
description: Screen Time History is a free Mac app that keeps your Screen Time past Apple's four weeks, iPhone included via Share Across Devices. Setup takes a few minutes.
question: Is there a Mac app that keeps Screen Time history?
updated: 2026-12-19
related: keep-screen-time-history-forever, screen-time-history-vs-apple-screen-time, screen-time-on-mac, screen-time-not-syncing, export-screen-time-data-mac
schema: howto
---
**Yes: Screen Time History is a FREE Mac app that saves your Screen Time every day so it isn't lost after Apple's roughly four-week limit.** It reads the same Screen Time data your Mac already records, and with Share Across Devices on it includes your iPhone too. It needs macOS 14 or later and Full Disk Access. It keeps history from the day you install it; it can't bring back days Apple already deleted.

## Set it up

1. Get the app from the [download page](/) and open the DMG.
2. Drag **Screen Time History** into your **Applications** folder, then open it from there.
3. Open **Apple menu** > **System Settings** > **Privacy & Security** > **Full Disk Access**.
4. Turn on the switch next to **Screen Time History**. If it isn't listed, click the add (+) button and choose it from Applications. Reopen the app if it asks you to.
5. On your iPhone, open **Settings** > **Screen Time** > **Manage Screen Time** and turn on **Share Across Devices** (on iOS 26 and earlier it is directly in **Settings** > **Screen Time**).
6. On the Mac, open **System Settings** > **Screen Time** and turn on **Share Across Devices** as well. Both devices must use the same Apple Account.

The app is notarized by Apple and updates itself. If your iPhone's data doesn't appear right away, give iCloud time to sync, or see [Share Across Devices not working](/screen-time-not-syncing/).

## What it shows

- **Totals and daily averages** for any day, week, month or year, with the change from the previous period.
- **Categories** and **most-used apps** per day or per period.
- **A time-of-day heat map**, with totals for night, morning, afternoon and evening.
- **Pickups** and the **first app used after each pickup**.
- **iPhone and Mac side by side**, so you can see which device the time came from.
- **Export** of daily per-app time for your whole saved history.

## Why it needs Full Disk Access

macOS stores Screen Time in protected system databases. Full Disk Access is the only way macOS lets an app read them. The app uses that access to read Screen Time data; it doesn't need an account.

## Privacy

There's no account and no analytics. Your saved history is backed up to your own iCloud, in the app's folder, and nothing is sent to the developer.

## Limits, honestly

- **History starts on install day.** Days Apple deleted before you installed it can't be recovered, by this app or anyone else. The sooner it's installed, the more you keep.
- **Mac required.** It runs on a Mac with macOS 14 or later. An iPhone app is coming soon on the App Store.
- **iPhone data depends on Apple's sync.** Without Share Across Devices on both devices and the same Apple Account, only the Mac's usage is included. Sync delays in Apple's system also delay iPhone data in the app.
- **It shows what Apple records.** If Screen Time miscounts something, the app shows the same number. See [why Screen Time can be wrong](/screen-time-not-adding-up/).
- **It doesn't block apps.** There are no Time Allowances or Screen Time Schedule (Downtime and App Limits on iOS 26 and earlier) and no parental controls. Keep using Apple's Screen Time for those; this app sits alongside it. For a side-by-side comparison, see [Screen Time History vs Apple Screen Time](/screen-time-history-vs-apple-screen-time/).

## Choose a tracker for the gap you have

| What you need | What fits |
|---|---|
| Recent app usage and limits | Apple's built-in Screen Time |
| Projects, clients or billable hours | A desktop work-time tracker |
| Stricter blocking | A blocking app |
| Months and years of Apple Screen Time | Screen Time History |

Desktop trackers can log active windows and use idle detection, so their totals can differ from Apple's screen-on time. Screen Time History doesn't track window titles. For a manual archive, screenshot the weekly report or copy its totals before Apple deletes them; see [exporting Screen Time data on Mac](/export-screen-time-data-mac/).

Before installing a tracker, check its iPhone coverage, where it stores data, why it needs permissions and whether it offers export. Running two blockers on the same apps can cause overlapping prompts. A history reader can run alongside Apple's limits without changing them.

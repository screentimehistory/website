---
title: How to export Screen Time data from your iPhone
description: iPhone has no Screen Time export. You can screenshot or log the report by hand, or sync it to a Mac with Share Across Devices and save the data from there.
question: How do I export Screen Time data from my iPhone?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, screen-time-not-syncing, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**There is no export option on iPhone.** Apple's Screen Time on iOS has no export, share or download button, and apps can't read its raw data on the phone. You have two practical routes: copy the report by hand (screenshots or a log), or turn on **Share Across Devices** so the iPhone's usage syncs to a Mac, and get the data out on the Mac. Either way you only get the last four weeks or so, because that's all Apple keeps.

## Route 1: copy the report by hand

1. Open **Settings > Screen Time** and tap **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**).
2. Tap **Week** (or **Day** for single days).
3. Screenshot the chart with the total and the daily average.
4. Scroll and screenshot **Most Used**, **Pickups**, **First Used after Pickup** and **Notifications** as needed. Tap **Show More** under Most Used to see the full app list first.
5. Swipe back to earlier weeks and repeat for each week you want.
6. If you need numbers in a spreadsheet, type them in from the screenshots. Live Text lets you select and copy text in a screenshot, which speeds this up.

This works on any iPhone, needs no computer, and you can share the screenshots straight from Photos. It's slow if you want per-app detail for many days.

## Route 2: sync to a Mac and export there

If you have a Mac signed in to the same Apple Account, your iPhone's Screen Time can appear on it:

1. On iPhone, open **Settings > Screen Time > Manage Screen Time** and turn on **Share Across Devices** (on iOS 26 and earlier it is directly in **Settings > Screen Time**).
2. On the Mac, open **Apple menu > System Settings > Screen Time** and turn on **Share Across Devices** in the lower part of the pane.
3. Give it some time to sync, then on the Mac open **App & Website Activity** and pick your iPhone from the **Device** pop-up menu.

Once the iPhone's data is on the Mac, you have more options: read it from the system database with `sqlite3`, or use a Mac app that reads Screen Time data. See [export Screen Time data on Mac](/export-screen-time-data-mac/) and the step-by-step [Screen Time CSV export](/screen-time-csv-export/).

If the iPhone never shows up in the Devices menu, see [Share Across Devices not working](/screen-time-not-syncing/).

## What doesn't work

- **iPhone backups.** A Finder or iCloud backup isn't a readable Screen Time export, and restoring one doesn't bring back old reports.
- **Apps from the App Store.** Apple's Screen Time APIs let apps set limits and show some usage inside their own screens, but they don't hand raw usage history to the app for export.

## Common questions

### Can I export Screen Time to a CSV file from iPhone?

No. There's no CSV or any other file export in iOS Screen Time. The closest you can get on the phone is typing the numbers into a spreadsheet from screenshots.

### How far back can I export?

Only as far back as Screen Time still shows, which is about four weeks. Older days are deleted and no method can export them.

### Do I need a Mac?

Only for route 2. Screenshots and a manual log work on the iPhone alone.

### Will my child's iPhone data sync to my Mac?

Not reliably. Share Across Devices syncs devices signed in to the same Apple Account, and a child uses their own. Family Sharing lets you view a child's report, but for keeping their numbers, screenshots of that report are the dependable route.

## Where Screen Time History helps

[Screen Time History](/) is a Mac app, so it follows route 2: with Share Across Devices on, it reads the iPhone's Screen Time data that syncs to the Mac, keeps every day from install onward, and can export daily per-app time for the whole history. An iPhone app is coming soon on the App Store. It can't export days Apple deleted before it was installed.

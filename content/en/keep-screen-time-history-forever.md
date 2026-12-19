---
title: How to keep your Screen Time history forever
description: Screen Time deletes days after about four weeks. To keep it forever, save each week before it goes: a screenshot, a simple log, or an app that stores it daily.
question: How do I keep my Screen Time history forever?
updated: 2026-12-19
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac
schema: howto
---
**Save it before Apple deletes it.** Apple's Screen Time keeps only about four weeks, and there is no setting to make it keep more. So "forever" means copying the data somewhere else at least once every few weeks: by screenshot, by writing it down, or with an app that stores it automatically. Nothing can save days that are already gone, so the earlier you start, the longer your history.

## A weekly routine that works without any app

1. Pick a fixed day, for example every Monday, and set a repeating reminder.
2. On iPhone, open **Settings > Screen Time > Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**).
3. Tap **Week** and swipe back to the week that just ended.
4. Take a screenshot of the chart with the total and daily average.
5. Scroll down and screenshot **Most Used**, and if you care about them, **Pickups** and **Notifications**.
6. Copy the week's total and daily average into a spreadsheet or note: one row per week.
7. Move the screenshots into a Photos album named "Screen Time" so they don't get lost.

On a Mac, the same report is in **Apple menu > System Settings > Screen Time > App & Website Activity**. Pick the device from the **Device** pop-up menu so your log is consistent.

Because Apple keeps roughly four weeks, missing one Monday is fine. Missing a whole month leaves a permanent gap.

## Your options, compared

### Screenshots

Fast and complete for what's on screen, but hard to search or add up later. Good as a backup to a log.

### A manual log

A spreadsheet with date, weekly total, daily average and your top three apps. Easy to total by month and year and to chart. It only holds what you type, so per-app detail is usually limited.

### Reading the database yourself (Mac, advanced)

On a Mac, Screen Time data sits in system databases such as [knowledgeC.db](/knowledgec-db-screen-time/). With Full Disk Access for Terminal you can copy it and query it with `sqlite3`, then save the results. It holds only the same few weeks, so you have to repeat it regularly, and Apple changes the storage between macOS versions without notice. [Export Screen Time data on Mac](/export-screen-time-data-mac/) walks through it.

### An app that saves every day

A Mac app with Full Disk Access can read the same Screen Time data and store each day as it happens. This removes the "remember every Monday" problem and keeps per-app detail.

## Things that can break your history

- **Turning off Screen Time.** **Turn Off App & Website Activity** clears the history on that device and stops reporting, Screen Time Schedule and Time Allowances (on iOS 26 and earlier: Downtime and App Limits). Turning it back on starts an empty report. Someone with your Screen Time passcode, or a family organizer, can also turn it off. Save what you need first.
- **A new device.** A new iPhone or Mac usually starts Screen Time from zero, even after a restore.
- **Changing Apple Account.** Signing out, or using Screen Time under a different account, can reset the report.
- **Share Across Devices off.** Without it, your Mac can't see your iPhone's usage, so any Mac-based saving only covers the Mac.

iCloud sync of Screen Time is not a backup. It shares the same recent window between devices and deletes old days on the same schedule.

## What a device backup won't preserve

An iCloud or computer backup of your iPhone doesn't reliably restore old reports, even when limits transfer to a new phone. Time Machine copies Mac files, but restoring protected Screen Time databases isn't a supported way to reopen old reports. Save the visible weeks before erasing a device, switching accounts or installing a major update if you've had trouble before. See [Screen Time on a new iPhone](/screen-time-new-iphone/).

## Add a journal and a measurable goal

Apple has no goal-tracking feature. For a baseline, save two complete weeks of daily averages, top apps and pickups using the same device selection. Choose one or two targets, such as social apps under 45 minutes/day, 30 minutes below your current average, or fewer than 60 pickups. These are examples, not health thresholds.

Copy this weekly entry into a note or notebook:

```
Week of: ____
Device(s): iPhone / Mac / All Devices
Daily average: ____   Previous week: ____
Top 3 apps and time: ____
Pickups/day: ____   First app after pickup: ____
Heaviest time of day: ____
What happened this week: ____
Best use of screen time: ____
Time I'd rather have spent differently: ____
One thing to try next week: ____
Goal met: ____
```

Keep it short. If testing a change, add a daily total and a word such as “travel” or “deadline”. Review four entries monthly: did the average move, did time shift between apps, and did the change help? If the goal is usually missed, make it smaller or change the method. Don't backfill forgotten weeks from memory; leave gaps when Apple no longer has them. [Screen Time stats explained](/screen-time-stats-explained/) helps with the numbers; the [30-day challenge](/screen-time-30-day-challenge/) provides a structure.

## If your history has already disappeared

Open **Settings > Screen Time > Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**), or **System Settings > Screen Time > App & Website Activity** on Mac. Choose **Week** and step back through the dates.

- **Only older weeks are missing:** normal expiry. If everything before one date is missing, Screen Time may have reset on that date.
- **Today or this week is empty or stuck:** this may be a reporting or sync problem rather than deleted history. On Mac, an iPhone missing from the **Device** menu points to sharing. Check **Share Across Devices** on every device and use the same Apple Account.
- **The report went blank after an update:** some people report this after major iOS or macOS updates, though Apple doesn't document it. It often fills in over the next day; truly deleted days stay gone.
- **Days shifted after travel or a clock change:** usage may be under a different day rather than missing. Use **Settings > General > Date & Time > Set Automatically** to avoid manual clock changes.

Apple Support has no separate copy of deleted usage to restore, and an old backup is not a reliable way to recover it.

## What "forever" can't include

You can't add days from before you started saving. If you need older numbers, check your Photos and Messages for old screenshots. For what can and can't be recovered, see [Screen Time from months ago](/see-screen-time-from-months-ago/).

## Where Screen Time History helps

[Screen Time History](/) is a Mac app (macOS 14 or later) that reads the same Screen Time data and keeps every day from the day you install it, including your iPhone when Share Across Devices is on. The history is backed up to your own iCloud, and you can export daily per-app time for the whole period. It needs Full Disk Access, and it can't recover days deleted before installation.

![Screen Time History showing every saved day across October and November, with a day count of 45 and a total of 246h 3m](/assets/shot-all-light.webp "Every saved day in one view: 45 days so far, with the daily average and total.")

---
title: Does Screen Time show deleted apps?
description: Usually yes. Time from an app you deleted often stays in Screen Time for the days it was used, sometimes without its icon or under Recently Deleted Apps.
question: Does Screen Time show apps that have been deleted?
updated: 2026-12-19
related: screen-time-not-showing-apps, hidden-apps-screen-time, screen-time-by-app, delete-screen-time-history
---
**Usually yes: deleting an app stops new time being recorded, but the time it already logged tends to stay in Screen Time for the days it was used.** The deleted app may appear without its icon, under its bundle name, or grouped as **Recently Deleted Apps** depending on the iOS version. Apple doesn't document this, and some users report the time disappearing after deletion instead, so don't rely on either behaviour. The old entries age out with the rest of the report after about four weeks.

## What you'll typically see

Based on user reports in Apple Community and how the report is organised:

- **The app's name with a blank or generic icon** on the days before you deleted it.
- **A "Recently Deleted Apps" style row** on some versions, collecting time from apps that were removed. An Apple Community moderator described it as usage from apps recently removed from the device ([thread](https://discussions.apple.com/thread/251973223)).
- **A technical name** such as a reverse-domain bundle ID instead of a friendly name.
- **Nothing,** on some versions and in some reports, especially after the app is gone for a while.
- **Websites it loaded.** In-app web content can stay listed by domain, for example ad domains like [imasdk.googleapis.com](/imasdk-googleapis-screen-time/).

The day's **total** normally doesn't drop when you delete an app, since the time was screen time either way. If the app's entry disappears, as some users report, the total may change too.

## How to check for a deleted app

1. Open **Settings > Screen Time** and tap **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**).
2. Choose **Day** and go back to a day when the app was used.
3. Scroll **Most Used** and tap **Show More** until the list ends.
4. Look for the app's name, a blank icon, or a **Recently Deleted** entry.

On a Mac: **System Settings > Screen Time > App & Website Activity**, choose the day, and look through **Apps**.

## Does reinstalling bring the history back?

Time recorded before deletion may or may not reattach to the app after you reinstall it; reports differ. New use is recorded normally from the moment it's back.

## Can you remove a deleted app's time?

Not on its own. Screen Time can't delete one app's history. The options are waiting until those days age out, or turning **App & Website Activity** off and on, which deletes all Screen Time history on that device. To reset on iPhone, use **Settings > Screen Time > Manage Screen Time > Turn Off App & Website Activity** (on iOS 26 and earlier, the off option is directly in Screen Time), confirm, then turn it back on. On Mac, use **System Settings > Screen Time > App & Website Activity**. This also disables schedules and allowances; set them up again afterward. On a managed child's account, the parent's passcode is required. See [delete Screen Time history](/delete-screen-time-history/).

## Settings that don't erase an app's history

| Action | What it changes |
|---|---|
| Add to **Always Allowed** | Exempts limits and schedules; usage is still shown |
| Remove from Home Screen, hide or lock with Face ID | Changes app access or visibility; doesn't remove usage |
| Use Safari Private Browsing | Safari time still counts |
| Turn off **Share Across Devices** | Stops future sync; doesn't delete each device's existing records |

An app can drop out of the short **Most Used** list when others pass it without its old days being deleted. If the entry is unfamiliar, check the device filter and websites opened inside other apps. Totals themselves have no editing option.

## For parents

A blank-icon entry or Recently Deleted row in a child's report means an app was used on that day and later removed. Screen Time doesn't tell you which day it was deleted or by whom. Hidden apps are a different case: they stay installed and still appear by name; see [do hidden apps show up in Screen Time?](/hidden-apps-screen-time/)

## Common questions

### Why is a deleted app still in my App Limits list?

Users report limits for deleted apps sometimes linger. Open the limit, remove it or delete the limit entirely; reinstalling the app first can make it easier to edit.

## Where Screen Time History helps

[Screen Time History](/) is a FREE Mac app that saves each day's per-app Screen Time from your Mac, and your iPhone with Share Across Devices on, from the day you install it. It needs macOS 14 or later and Full Disk Access. It reads Apple's own data, so if Apple drops an app's time, it can't add it back, and it can't recover days from before it was installed.

---
title: Screen Time not updating? Why totals get stuck and how to fix it
description: Screen Time can stop updating after a software update, in Low Power Mode or when sync is slow. Restart, update and check Share Across Devices to fix it.
question: Why is my Screen Time not updating?
updated: 2026-12-01
related: screen-time-not-showing-apps, screen-time-not-syncing, screen-time-not-adding-up, screen-time-reset, screen-time-on-mac
schema: howto
---
**It's usually a delay, not lost data.** Screen Time on the device itself normally updates within minutes, but the report can freeze after a software update, while the device is short on power, or when usage from another device hasn't synced yet. A restart fixes most cases on a single device. If the stuck numbers are for another device (your iPhone viewed on a Mac, or a child's phone viewed on a parent's), the cause is almost always sync, which can lag by hours.

## Get Screen Time updating again

1. Close Settings (or System Settings on Mac) completely and open it again. The report doesn't always refresh while it's already open.
2. Check that **App & Website Activity** is still on in **Settings** > **Screen Time**.
3. Restart the device.
4. Install pending updates in **Settings** > **General** > **Software Update** (Mac: **System Settings** > **General** > **Software Update**).
5. Make sure the date and time are right: turn on **Set Automatically** in **Settings** > **General** > **Date & Time**.
6. For another device's data, connect both devices to Wi-Fi, unlock them, and leave them for a while. Check **Share Across Devices** is on in Screen Time settings on both.

## Why Screen Time stops updating

### Sync between devices is slow

Usage from other devices travels through iCloud. Apple doesn't promise a timing, and in practice it can take minutes to many hours. A device that's asleep, offline, or low on battery may not send its data until later. This is the most common reason a Mac shows your iPhone's total from hours ago.

### Low Power Mode and background limits

Low Power Mode reduces background activity, including some syncing. Community reports suggest Screen Time sync can be slower while it's on. Apple doesn't document this for Screen Time specifically, so treat it as a likely factor rather than a confirmed one.

### Right after an iOS or macOS update

People often report a frozen or blank report for a day or so after a major update. A restart, and sometimes just time, usually brings it back. If a fix exists, it tends to arrive in a later point update, so keep installing them.

### Date, time or time zone changes

If the clock jumped, Screen Time can file usage under the wrong day, which looks like today isn't moving. Travel across time zones has the same effect for a day.

### A stuck child report

For Family Sharing, the child's device has to be online and signed in to the child's Apple Account for the parent to see new numbers. Restarting the child's device is the first thing to try.

## Last resorts

If the report hasn't moved for days:

- Sign out of your Apple Account and back in (Settings > your name > **Sign Out**). This can reset Screen Time on that device.
- Turn **App & Website Activity** off and on. This is commonly suggested in Apple's community forums and does restart reporting, but it deletes the history on that device.
- Contact Apple Support if neither helps.

Save screenshots of anything you want to keep before trying these. For a report that's empty rather than frozen, see [Screen Time not showing](/screen-time-not-showing-apps/).

## Where Screen Time History helps

[Screen Time History](/) reads the Screen Time data on your Mac, so it shows what Apple has recorded and synced, and the same delays apply: iPhone days appear once they've synced to the Mac. What it adds is that days, once recorded, are kept from install day on, so a last-resort reset on your Mac doesn't erase the history already saved.

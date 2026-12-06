---
title: Screen Time not resetting at midnight? Why and what to do
description: If today still shows last night's usage or app limits stay locked in the morning, check the clock and time zone, wait for sync, then restart and update.
question: Why is my Screen Time not resetting at midnight?
updated: 2026-12-02
related: screen-time-reset, screen-time-not-updating, screen-time-not-adding-up, screen-time-not-working
schema: howto
---
**Screen Time is supposed to start a new day at midnight, local time on the device.** When it doesn't seem to, there are usually three causes. The device's clock or time zone is off, so "midnight" comes at the wrong hour. You're looking at another device's usage that hasn't synced yet. Or Time Allowances (App Limits on iOS 26 and earlier) are stuck from the previous day, a bug Apple users have reported repeatedly. A restart usually clears it for the day, and a software update often clears it for good.

## Two different problems

### The report still shows yesterday's time

- **Check the day you're looking at.** In the report, the **Day** view shows today by default, but after tapping back it stays on the earlier day. Tap forward to today.
- **Usage after midnight goes on the new day.** If you were on your phone from 11 pm to 1 am, the first hour counts for yesterday and the second for today. A big number early in the morning is often just that.
- **Another device's day can arrive late.** On a Mac or iPad showing your iPhone, the previous day's total can keep changing in the morning as the last usage syncs. See [Screen Time not updating](/screen-time-not-updating/).

### Limits are still reached in the morning

Parents often describe this: apps are greyed out at breakfast with "time limit reached", even though the counters should have reset. The [Apple Community has many such threads](https://discussions.apple.com/thread/255001133). In some of them, the usage report shows the correct time since midnight while the limit still blocks the app, so the report and the limit can disagree.

## Fixes to try

1. **Turn on automatic time.** Go to **Settings > General > Date & Time** and turn on **Set Automatically**. Check that the time zone shown is where you actually are.
2. **Restart the device** in the morning if limits are stuck. On a child's device, restart that device, not the parent's.
3. **Update iOS** on every device involved: **Settings > General > Software Update**. Apple has fixed Screen Time limit bugs in point updates before ([TechRadar](https://www.techradar.com/phones/ios/apple-admits-bug-is-breaking-screen-time-parental-controls-on-ios-devices-but-a-fix-is-coming)).
4. **Remove and re-add the limit.** Delete the time allowance for the affected app or category, restart, then add it again.
5. **Check Screen Time Schedule** (Downtime on iOS 26 and earlier). If a schedule runs past midnight, apps stay blocked until it ends. That's a schedule, not a reset problem.

## Travel and time zones

Screen Time follows the device's time zone. After a flight, midnight comes at the new local time, so the day you crossed can look too long or too short. When automatic time is off, the device keeps using the old zone, and the day keeps ending at the wrong hour until you fix it.

## If it keeps happening

These are community suggestions, not official Apple steps:

- **Reset the Screen Time passcode** and set the limits up again.
- **Reset All Settings** (**Settings > General > Transfer or Reset iPhone > Reset > Reset All Settings**). Apps and data stay, settings go back to defaults.
- **Turn App & Website Activity off and on.** This deletes that device's Screen Time history and your limits; see [Why did my Screen Time reset?](/screen-time-reset/) first.

## Common questions

### When exactly does Screen Time reset?

At midnight in the device's current time zone, every day. The week view starts a new week on the first day of the week in your region's calendar.

### Can I make the day end at a different time, like 4 am?

No. Apple doesn't offer a custom day boundary for Screen Time.

### Why is my morning total already an hour?

Usually late-night use after midnight. Check **Day** view and scroll the hourly chart to the early hours.

## Where Screen Time History helps

[Screen Time History](/) shows Screen Time by hour of the day as a heat map, so you can see whether "this morning's" time was really late-night use. It reads Apple's own data on your Mac, keeps every day from the day you install it, and doesn't set or reset any limits.

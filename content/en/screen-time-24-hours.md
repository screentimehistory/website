---
title: Why does my Screen Time say 24 hours on Settings? (and how to fix it)
description: When Screen Time shows Settings or "Other" at nearly 24 hours a day, it's a known glitch, not your usage. How to confirm it and the fixes users report, from a restart to resetting the history.
question: Why does my Screen Time say 24 hours on Settings?
updated: 2026-12-08
related: screen-time-not-adding-up, is-screen-time-accurate, screen-time-not-working, user-authentication-screen-time, delete-screen-time-history
faq: true
---
**If Screen Time says you used Settings (or "Other") for 24 hours, or close to it, that's a counting glitch, not your real use.** Many users in Apple Community threads describe the same thing: one system row logs almost a full hour every hour, even overnight or with the phone switched off, and the daily total climbs with it. It has been reported on several iOS versions and Apple hasn't published a cause. A restart and an iOS update fix it for many people; resetting Screen Time's history is the last resort.

## Confirm it's the glitch

1. Open **Settings > Screen Time** and tap **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**).
2. Choose **Day** and tap the **Settings** (or **Other**) row in **Most Used**.
3. Look at the hourly chart for that row. Even bars through the night, or hours when the phone was off, mean the row is stuck.
4. Cross-check **Settings > Battery**. If Settings barely appears there, Screen Time's figure is probably wrong.

Also check you're not looking at a combined report: with **Share Across Devices** on, a stuck row on your iPad or Mac shows up in an all-devices view.

## Fixes, in order

1. **Restart the iPhone.** Turn it off fully and on again. Some users report the row stops growing right away (the hours already logged stay).
2. **Update iOS** in **Settings > General > Software Update**. Several threads say the glitch started after an update and stopped after the next one.
3. **Check the date and time.** Turn on **Settings > General > Date & Time > Set Automatically**.
4. **Update your other devices.** If an iPad or Mac on the same Apple Account shows the same row, restart and update it too.
5. **Last resort: turn App & Website Activity off and on.** In **Settings > Screen Time**, turn off **App & Website Activity**, restart, and turn it back on. This deletes the Screen Time history on that device, so save screenshots of anything you want to keep first. See [delete Screen Time history](/delete-screen-time-history/).

If nothing works, report it to Apple at [apple.com/feedback](https://www.apple.com/feedback/) or through Apple Support.

## Why it happens

Apple hasn't explained it. The pattern in reports is that a system process stays marked as "in use" in the background, so Screen Time keeps adding its time. Settings, "Other" and sometimes [User Authentication](/user-authentication-screen-time/) are the rows people mention most. It's not a sign of a virus or someone else using your phone; nothing in the threads points that way.

## What to do with the wrong numbers

The hours already logged stay in that day's report and in the weekly average. You can't remove one row or one day (see [delete Screen Time for one app](/delete-screen-time-one-app/)), so either live with a few bad days or reset the history. When you compare weeks later, mentally subtract the stuck row.

## Where Screen Time History helps

[Screen Time History](/) is a FREE Mac app that keeps every day of your Screen Time from the day you install it, per app, so you can see when a stuck row started and stopped and compare the days around it. It reads Apple's data as recorded, so it won't hide a stuck row on the day itself, and it can't bring back days you erased by resetting. It needs macOS 14 or later and Full Disk Access; iPhone data comes through Share Across Devices.

## Common questions

### Can Screen Time really show 24 hours for one app?

Only through a glitch or a screen that never turned off. A row at 23–24 hours on a day you slept points to the glitch.

### Why does my total say more than 24 hours?

That's usually several devices combined in one report, or a stuck row on top of normal use.

### Will the glitch fix itself?

Sometimes it stops after a restart or update. Days already recorded don't correct themselves.

---
title: Screen Time reset after an iOS update? What happened
description: An iOS update shouldn't erase Screen Time, but people do report empty or wrong reports afterward. How to tell a display glitch from real data loss, and what to try.
question: Why did my Screen Time reset after updating iOS?
updated: 2026-12-19
related: keep-screen-time-history-forever, screen-time-not-updating, screen-time-not-adding-up, screen-time-not-syncing
faq: true
---
**An iOS update isn't supposed to clear Screen Time, but after major updates some people do find the report empty, partly missing or showing odd totals.** Often it's temporary: the report rebuilds or catches up within a day once the phone has finished its post-update work. Sometimes the earlier days really are gone. Apple doesn't document either case, so start by checking which one you have.

## First: glitch or real loss?

1. Open **Settings > Screen Time > Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**).
2. Tap **Week** and swipe back to the weeks before the update.
3. Look at the **Day** view for yesterday and the update day.

- **Older weeks are still there, only today looks empty or wrong:** a display or catch-up issue. Wait, then follow the steps below.
- **Everything before the update is blank:** if it stays that way for more than a day, the history on this device was probably cleared. Check whether another device still has it (see below).
- **Totals look impossibly high,** such as a full hour logged every hour: a known kind of post-update reporting bug that users report on Apple's forums. It usually stops on its own or after a later update.

## What to try

1. **Restart the iPhone.** Updates finish background indexing after the first reboot, and Screen Time often fills in after it.
2. **Keep it on Wi-Fi and charging for a while,** with Low Power Mode off, so it can finish post-update tasks and iCloud sync.
3. **Check the date and time.** In **Settings > General > Date & Time**, **Set Automatically** should be on. A wrong clock or time zone moves usage to the wrong day.
4. **Check the Apple Account.** If the update asked you to sign in again or accept new terms, finish that in **Settings > [your name]**. An incomplete sign-in can stall Screen Time sync.
5. **Install the next minor update** when it arrives. If the problem is a bug in the new version, that's where a fix would arrive.

Avoid turning App & Website Activity off and on as a "fix": that deletes whatever history remains on the device and switches off schedules, allowances and Always Allowed.

## Check your other devices

With **Share Across Devices** on, your iPhone's earlier usage may still be visible on a Mac or iPad that wasn't updated at the same time. On Mac: **System Settings > Screen Time > App & Website Activity**, then pick the iPhone from the **Device** pop-up menu. That copy follows the same four-week window, so screenshot anything you want to keep.

If the devices are on very different versions (say, an iPhone on iOS 27 and a Mac on an older macOS), sync between them can be inconsistent until both are current. More in [Share Across Devices not working](/screen-time-not-syncing/).

## Other resets that can happen around an update

| What changed | What it means |
|---|---|
| Today's total returned to zero at midnight | Normal rollover; yesterday remains in Day view |
| Week view started again | Normal new week, following your region's calendar |
| Only days older than about four weeks vanished | Apple's retention limit |
| Apple Account was signed out or changed | The device's history can reset |
| Device was erased or replaced | Old usage generally doesn't return from a backup |

### Reset deliberately only if you accept losing history

Save screenshots first. On iOS 27, open **Settings > Screen Time > Manage Screen Time > Turn Off App & Website Activity**, confirm with the passcode if asked, then use **App & Website Activity > Turn On App & Website Activity** to start again. On iOS 26 and earlier, the turn-off button is directly in Screen Time. On Mac, turn activity off and on in **System Settings > Screen Time > App & Website Activity**.

This clears the whole report, not one day or app. Set your limits up again afterwards and check other devices with Share Across Devices enabled.

## Why this happens

Apple doesn't explain it, but a few things change during a major update: the system's usage database may be updated, settings screens get reorganised (iOS 27, for example, renamed Downtime and App Limits to Screen Time Schedule and Time Allowances), and iCloud sync restarts. Any of these can leave the report temporarily blank or misattributed. Real loss is less common but has no recovery path once it happens.

## Before your next update

- Screenshot your **Week** view and **Most Used** list.
- Make sure you know your Screen Time passcode, in case the update asks for it.
- Update your iPhone and Mac around the same time, so Share Across Devices keeps working between them.

## Common questions

### Does downgrading iOS bring it back?
No, and downgrading normally means erasing the device, which clears Screen Time anyway.

### My limits stopped working after the update. Is that the same problem?
Related but separate. Check that your Screen Time Schedule and Time Allowances (on iOS 26 and earlier: Downtime and App Limits) are still set, and see [Screen Time not working](/screen-time-not-updating/).

## Where Screen Time History helps

[Screen Time History](/) is a FREE Mac app that keeps every day of Screen Time from the day it's installed, including iPhone usage that syncs through Share Across Devices, with a backup in your own iCloud. If a later update empties Apple's report, the days the app already saved are still there. It can't recover days lost before it was installed.

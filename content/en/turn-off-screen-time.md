---
title: How to turn off Screen Time on iPhone and Mac (and what you lose)
description: Turn off Screen Time in Settings > Screen Time > Manage Screen Time > Turn Off App & Website Activity. What it deletes, and how to switch off only limits instead.
question: How do I turn off Screen Time?
updated: 2026-12-19
related: screen-time-reset-after-ios-update, screen-time-weekly-report-notification, forgot-screen-time-passcode, keep-screen-time-history-forever, screen-time-on-mac
schema: howto
---
**On iOS 27, go to Settings > Screen Time > Manage Screen Time and tap Turn Off App & Website Activity** (on iOS 26 and earlier: scroll to the bottom of Settings > Screen Time and tap the same option). This stops the usage report and switches off your Screen Time Schedule, Time Allowances and Always Allowed list. It's widely reported to erase the usage history stored on that device too, so if you only want the limits gone, turn those off one by one instead.

## Before you turn it off: save what you want to keep

Apple's help pages don't spell out what happens to past data, but users consistently report that turning off App & Website Activity clears that device's usage history, and turning it back on starts from zero. Our [Screen Time reset](/screen-time-reset-after-ios-update/) page describes the same effect. So first:

- Take screenshots of the **Week** view and the app list for the weeks you care about. See [how to check Screen Time on iPhone](/how-to-check-screen-time-iphone/).
- Or export what you can; see [export Screen Time data from iPhone](/export-screen-time-data-iphone/).
- Note any schedule and allowance settings you may want to recreate.

Deleted days can't be brought back later, by Apple or anyone else.

## Turn off Screen Time completely on iPhone or iPad

Apple's [iOS 27 guide](https://support.apple.com/guide/iphone/set-up-screen-time-for-yourself-iphbfa595995/27/ios/27):

1. Open **Settings** and tap **Screen Time**.
2. Tap **Manage Screen Time**.
3. Tap **Turn Off App & Website Activity** and confirm. Enter your Screen Time passcode if asked.

On iOS 26 and earlier: **Settings > Screen Time**, scroll down, tap **Turn Off App & Website Activity**, and confirm.

With **Share Across Devices** on, Screen Time settings are shared between your devices, so check your iPad and Mac afterward.

## Turn off Screen Time on Mac

1. Choose **Apple menu > System Settings** and click **Screen Time**.
2. Click **App & Website Activity** and turn it off (on macOS 27 the option may sit under **Manage Screen Time**, matching the iPhone).
3. Enter the Screen Time passcode if asked.

See [change Screen Time settings on Mac](/screen-time-on-mac/) for the rest of the Mac options.

## Turn off only the limits, keep the report

If what bothers you is being blocked, not the tracking, leave App & Website Activity on and switch off just the part you don't want:

- **Schedule:** Settings > Screen Time > Screen Time Schedule, turn off **Schedule** (on iOS 26 and earlier: **Downtime**, turn off **Scheduled**).
- **A category allowance:** Settings > Screen Time > Time Allowances > **Manage Categories**, tap the category, then **Delete [category] Category** (on iOS 26 and earlier: **App Limits**, tap the limit, **Delete Limit**).
- **The passcode:** Settings > Screen Time > **Passcode & Management** > **Change Screen Time Passcode** > **Turn Off Screen Time Passcode** (from Apple's [passcode guide](https://support.apple.com/guide/iphone/create-change-remove-a-screen-time-passcode-iph272b4c4bd/27/ios/27)).
- **The weekly notification:** see [turn off the weekly Screen Time report](/screen-time-weekly-report-notification/).

Your history stays intact with any of these.

## Pause limits temporarily without losing history

For today only, use **Ignore Limit > Ignore Limit for Today**. With a passcode, use **Ask For More Time > Enter Screen Time Passcode > Approve All Day**. The allowance starts again at midnight.

For a longer break, turn off **Schedule**; its time windows stay saved. On iOS 26 and earlier, turn off **App Limits** or an individual **App Limit** to keep its settings for later. On iOS 27, raise the overall or category allowance, or remove categories under **Manage Categories**; note the old values first. Switched-off schedules and limits stay off until you enable them again.

There is no pause for tracking itself that preserves the device's history. Always Allowed exempts apps from limits, not recording.

### The parent's Pause button does something different

On iOS 27, **Settings > Family > child's name** has a **Pause** control that blocks the child's device apart from Always Allowed apps and contacts. It doesn't pause tracking. The parent lifts it from the same screen; see [Screen Time changes in iOS 27](/screen-time-ios-27-changes/).

## If it asks for a passcode you don't know

- **Your own device:** reset the passcode with the Apple Account you used to set it up. See [forgot Screen Time passcode](/forgot-screen-time-passcode/).
- **A child's device in Family Sharing:** the parent or organizer turns Screen Time off or changes settings from their own device: on iOS 27, **Settings > Family**, child's name, **Screen Time** (on iOS 26 and earlier, **Settings > Screen Time**, child's name). A child can't turn off parental controls without the parent's passcode, and this page doesn't cover ways around that.

## Common questions

### Will turning it off save battery?
Any difference is small. Screen Time's tracking isn't a significant battery user; see [battery usage vs Screen Time](/battery-usage-vs-screen-time/).

## Where Screen Time History helps

If you want Apple's limits gone but still want a record, keep App & Website Activity on and only turn off the limits. [Screen Time History](/) is a Mac app that saves every day of your Screen Time, including your iPhone via Share Across Devices, from the day it's installed, so a later reset on the device doesn't take the saved days with it. It can't restore days erased before it was installed.

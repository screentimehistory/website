---
title: iPad Screen Time not working? Fixes for reports and limits
description: iPad Screen Time not working, not updating or not blocking apps? iPad-specific causes: shared iPads, Wi-Fi only sync, a child's account and Split View. Fixes in order.
question: Why is Screen Time not working on my iPad?
updated: 2026-12-02
related: screen-time-not-working, screen-time-not-syncing, screen-time-not-updating, screen-time-not-available-7-days, screen-time-not-adding-up
schema: howto
---
**Most iPad Screen Time problems come from how iPads are used, not from a fault.** An iPad is often shared, often Wi-Fi only and often a child's device, and each of those affects what Screen Time shows and blocks. First check that **App & Website Activity** is on and that the iPad is signed in to the Apple Account you expect. Then restart it and update iPadOS. Usage that doesn't reach another device is an iCloud sync problem; see [Screen Time not syncing](/screen-time-not-syncing/).

## Quick fixes

1. **Restart the iPad.** Turn it fully off and on again.
2. **Update iPadOS.** Go to **Settings > General > Software Update**.
3. **Check reporting is on.** Open **Settings > Screen Time**. If it offers **Turn On App & Website Activity**, nothing has been recorded.
4. **Check the Apple Account.** Tap your name at the top of **Settings**. Screen Time belongs to that account.
5. **Check the date and time.** Go to **Settings > General > Date & Time** and turn on **Set Automatically**.
6. **Connect to Wi-Fi and leave it unlocked for a while.** A Wi-Fi only iPad can only sync when it's on a network.

## Causes that are specific to iPad

### Several people share the iPad

iPadOS has one Screen Time per Apple Account on the device, not per person. If the whole family uses one iPad signed in to a parent's account, everyone's time lands in the parent's report, and limits apply to everyone. Limits set for a child only work if the child has their own Apple Account through Family Sharing and the iPad is signed in with it.

### The iPad shows your iPhone's time too

With **Share Across Devices** on, Screen Time on the iPad can show a total for all your devices. Tap **Devices** at the top of the activity screen and choose the iPad to see it alone. To see the activity screen, tap **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**). If the totals still don't match, see [Is Screen Time wrong?](/screen-time-not-adding-up/).

### Two apps on screen at once

Split View, Slide Over and Stage Manager can keep two or more apps on screen together. Each app's time is counted, so the app list can add up to more than the iPad's total. See [Screen Time not adding up](/screen-time-not-adding-up/).

### The iPad sits offline

A Wi-Fi only iPad that's rarely online keeps recording but uploads late. A parent may then see stale numbers or the "[has not been available for 7 days](/screen-time-not-available-7-days/)" message. Connect it to Wi-Fi and leave it unlocked.

## Limits don't block apps on a child's iPad

- **The child knows the passcode, or there isn't one.** Without a Screen Time passcode, **Ignore Limit** works for anyone. Set a code the child doesn't know.
- **Limits are set on the wrong account.** Check that the iPad is signed in with the child's Apple Account, not a parent's.
- **Older iPads and new controls.** Screen Time Schedule and Time Allowances replaced Downtime and App Limits in iOS 27. Apple says the new controls need every device in the family on version 27, and devices that can't update keep the older settings ([Apple: what's new in Screen Time and Family Sharing](https://support.apple.com/guide/child-safety/k6zl0kw9zbgr/web)). An older iPad may therefore not follow limits set the new way.
- **The app is Always Allowed**, or loads websites inside the app. Check the always-allowed list and **Content & Privacy Restrictions**.

## If nothing helps

These come from Apple's community forums rather than official steps. The last ones cost data:

- Turn **Share Across Devices** off, restart, and turn it on again.
- Sign out of the Apple Account on the iPad and back in. This can reset Screen Time on the iPad.
- **Reset All Settings** under **Settings > General > Transfer or Reset iPad > Reset**. Apps and files stay; settings go back to defaults.
- Turn **App & Website Activity** off and on. This deletes the iPad's usage history and limits, so take screenshots first. See [why Screen Time resets](/screen-time-reset/).

For problems that aren't iPad-specific, see the general guide: [Screen Time not working](/screen-time-not-working/).

## Common questions

### Why is my iPad Screen Time not updating?

Usually it's a sync delay or the report is set to another device. Check **Devices** at the top and see [Screen Time not updating](/screen-time-not-updating/).

### Can I see my iPad's Screen Time on my iPhone?

Yes, if both use the same Apple Account and **Share Across Devices** is on on both. Then choose the iPad under **Devices**.

## Where Screen Time History helps

[Screen Time History](/) is a Mac app. It keeps every day of the Mac's Screen Time from the day you install it, and your iPhone's when Share Across Devices syncs it to the Mac. It doesn't fix iPad limits, isn't a parental control and doesn't show a child's devices.

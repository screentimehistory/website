---
title: Screen Time not syncing between devices? How to fix it
description: Screen Time not syncing between iPhone, iPad and Mac, or from a child's device to a parent's? Find which sync is broken, then fix the account, the toggle or iCloud.
question: Why is Screen Time not syncing across my devices?
updated: 2026-12-06
related: screen-time-not-available-7-days, screen-time-not-updating, screen-time-not-working, screen-time-not-working-mac, ipad-screen-time-not-working
schema: howto
---
**Screen Time syncs in two separate ways, and each breaks for different reasons.** Your own iPhone, iPad and Mac are combined by **Share Across Devices**, which needs the same Apple Account and the toggle on each device. A child's usage reaches a parent through **Family Sharing**, which needs the child's device online and signed in to iCloud. Both go through iCloud with no fixed schedule, so a delay of a few hours is normal; data that never arrives usually points to an account or setting mismatch.

## Step 1: Find out which sync is broken

- **Your own devices don't combine.** For example, your Mac doesn't list your iPhone, or your iPad total ignores your phone. That's Share Across Devices.
- **A child's usage doesn't show on the parent's device.** That's Family Sharing. If you see "has not been available for 7 days", read [that message explained](/screen-time-not-available-7-days/).
- **The other device appears, but with old numbers.** That's usually a sync delay rather than a broken setting. Look at when it last updated before changing anything.

## Step 2: Fix your own devices

1. On each device, check the Apple Account at the top of **Settings** (iPhone, iPad) or **System Settings** (Mac). The email must be the same everywhere. Check under your name for pending iCloud sign-in alerts or terms updates too: these can stall Screen Time sync.
2. On iPhone and iPad, go to **Settings > Screen Time > Manage Screen Time** and turn on **Share Across Devices** (on iOS 26 and earlier, the toggle is directly in **Settings > Screen Time**).
3. On Mac, go to **System Settings > Screen Time** and turn on **Share Across Devices**.
4. Make sure **App & Website Activity** is on on every device. A device that doesn't record has nothing to share.
5. Connect all devices to Wi-Fi, unlock them and leave them for an hour or so.
6. Check the **Devices** menu at the top of the activity screen on iPhone, or the **Device** pop-up menu in **App & Website Activity** on Mac.

The full checklist, with the mistakes people make most, is on [Share Across Devices not working](/screen-time-not-syncing/).

## Step 3: Fix a child's device in Family Sharing

1. On the child's device, open **Settings** and tap their name. Check that they're signed in with their own Apple Account and that there's no pending iCloud alert or terms update.
2. Check that the child's device is connected to the internet and not stuck in Low Power Mode for days.
3. Update both the parent's and the child's devices. Apple notes that the new Screen Time controls in iOS 27 need every device in the family on version 27; devices that can't update stay on the older Screen Time settings ([Apple: what's new in Screen Time and Family Sharing](https://support.apple.com/guide/child-safety/k6zl0kw9zbgr/web)).
4. Restart both devices.
5. On the parent's device, open **Settings > Screen Time**, tap the child's name and check whether today's usage arrives after a while.

## Why sync is slow even when everything is right

Apple doesn't publish a sync schedule. Usage is collected on each device and uploaded through iCloud when the device has a connection, so:

- **Asleep or locked devices sync later.** A Mac with the lid closed or an iPhone left in a drawer may report hours late.
- **Low Power Mode holds back background work.** Community reports link it to slower Screen Time updates.
- **Totals can change after the fact.** Yesterday's number on the Mac can grow this morning when the iPhone finally uploads.

If numbers only look a bit behind, wait before resetting anything. Several of the fixes below delete data.

## If it still won't sync

These come from Apple's community forums rather than Apple's official steps. Start at the top:

- Turn **Share Across Devices** off on all devices, restart them, then turn it on again.
- Update every device to the latest iOS, iPadOS and macOS. Versions far apart behave inconsistently.
- Sign out of your Apple Account on the device that doesn't sync, then sign back in. This can reset Screen Time on that device.
- As a last resort, turn **App & Website Activity** off and on. It deletes that device's usage history and limits, so take screenshots first. See [why Screen Time resets](/screen-time-reset/).

If the problem is on one device only, see [Screen Time not working on Mac](/screen-time-not-working-mac/) or [iPad Screen Time not working](/ipad-screen-time-not-working/).

## Common questions

### How long does Screen Time take to sync?

There's no fixed time. Usually minutes to a few hours when both devices are online and awake. A day or more without new data usually means a setting or account problem.

### Does Screen Time sync without Wi-Fi?

It needs an internet connection, and cellular can work too. A device that stays offline keeps recording locally and uploads later.

### Does syncing keep my history longer?

No. Synced data follows the same roughly four-week window as everything else in Screen Time. See [how far back Screen Time goes](/see-screen-time-from-months-ago/).

## Where Screen Time History helps

[Screen Time History](/) is a Mac app that reads the Screen Time data on your Mac, including your iPhone's usage once Share Across Devices syncs it there. It needs sync to work first and doesn't fix it. Once sync works, it keeps every day from the day you install it, iPhone and Mac side by side, so later sync trouble or Apple's four-week cutoff doesn't erase the days already saved. It doesn't show a child's devices.

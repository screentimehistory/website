---
title: "Share Across Devices greyed out in Screen Time? Causes and fixes"
description: If the Share Across Devices switch in Screen Time is greyed out or won't stay on, it's usually iCloud sign-in, Content & Privacy Restrictions, Family Sharing or device management. How to check each one.
question: Why is Share Across Devices greyed out in Screen Time?
updated: 2026-12-12
related: share-across-devices-screen-time, screen-time-not-syncing, total-screen-time-all-devices, content-privacy-restrictions-iphone, screen-time-has-been-restricted, iphone-vs-mac-screen-time
faq: true
---
**Share Across Devices is usually greyed out because the device isn't signed in to iCloud with your Apple Account, because Content & Privacy Restrictions block account changes, because a parent manages Screen Time through Family Sharing, or because a school or work profile controls the device.** Apple doesn't document a "greyed out" state for this switch, so the causes below come from how the feature works and from user reports. Check them in order; the first two fix most cases. If the switch turns on and then flips back off, see the last section.

## 1. Check you're signed in to iCloud

Share Across Devices syncs your report and limits through iCloud between devices on the same Apple Account ([what Share Across Devices does](/share-across-devices-screen-time/)). Without an iCloud sign-in there's nothing to sync to.

1. Open **Settings** and tap your name at the top. If you see **Sign in**, sign in with your Apple Account.
2. On a Mac: **System Settings >** your name.
3. Make sure every device uses the **same** Apple Account.

## 2. Check Content & Privacy Restrictions

If **Account Changes** is set to not allowed, your Apple Account settings are greyed out, and users report that Screen Time's account-linked switches can be locked too. Apple's fix for a greyed-out Apple Account is to allow account changes ([Apple](https://support.apple.com/101973)):

1. Open **Settings > Screen Time > Content & Privacy Restrictions**.
2. Find **Account Changes** (under Allow Changes) and set it to **Allow**.
3. Go back to Screen Time and try Share Across Devices again.

You'll need the Screen Time passcode if one is set. More on these settings: [Content & Privacy Restrictions](/content-privacy-restrictions-iphone/).

## 3. Is Screen Time managed by someone else?

- **Family Sharing:** on a child's device, Screen Time is managed from the parent's device, so the switch may not be changeable on the child's phone. The parent changes it from their own Screen Time settings.
- **Work or school:** a device management profile can control Screen Time. Check **Settings > General > VPN & Device Management**. If a profile is there, ask your IT department.

If you see "Screen Time has been restricted" or a passcode prompt you don't know, see [Screen Time has been restricted](/screen-time-has-been-restricted/).

## 4. Update every device

On iOS 27, Apple says every device needs version 27 of its system for sharing to work ([Apple](https://support.apple.com/guide/iphone/set-up-screen-time-for-yourself-iphbfa595995/27/ios/27)). Update the iPhone, iPad and Mac to the same major version, then try again.

## If it turns on and immediately turns off

Users report the switch flipping back off a moment after they turn it on, usually when the sync with iCloud is stuck. Fixes people report working, from least to most disruptive:

1. Turn Share Across Devices off, wait about 30 seconds, and turn it on again.
2. Restart the device and try again.
3. Sign out of iCloud and back in.
4. Last resort: turn Screen Time off and on again. On that device, turning off **App & Website Activity** deletes its existing history, so note anything you want to keep first ([what turning off Screen Time deletes](/turn-off-screen-time/)).

If sharing is on but the numbers don't match between devices, that's a sync problem rather than a locked switch: see [Screen Time not syncing](/screen-time-not-syncing/).

## Where to find the switch

- **iOS 27:** **Settings > Screen Time > Manage Screen Time > Share Across Devices**
- **iOS 26 and earlier:** **Settings > Screen Time**, scroll to **Share Across Devices**
- **Mac:** **System Settings > Screen Time**, **Share Across Devices**

## Common questions

### Do I lose data if I turn Share Across Devices off?

Turning it off stops sharing; each device keeps its own report. Turning off App & Website Activity is what deletes history.

### Why is Share Across Devices missing completely?

Check that Screen Time itself is on, with App & Website Activity turned on; the switch is part of those settings. On a child's device managed through Family Sharing, the parent controls it.

### Does Share Across Devices need the same Apple Account?

Yes. Devices only share Screen Time with others signed in to the same Apple Account.

## Where Screen Time History helps

Share Across Devices is also how your iPhone's usage reaches your Mac. [Screen Time History](/) is a FREE Mac app that reads Screen Time on your Mac, including your iPhone's data once Share Across Devices is working, and saves each day past Apple's four weeks so a later reset doesn't erase it. It needs macOS 14 or later and Full Disk Access, and it can't recover days from before it was installed.

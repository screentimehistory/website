---
title: "No \"Forgot Passcode\" option in Screen Time? Why it's missing and what to do"
description: No Forgot Passcode or Change Screen Time Passcode option on iPhone? It's usually iOS 27's new flow, a child account managed by a parent, or a passcode set up without recovery. Here's how to tell which.
question: Why is there no "Forgot Passcode" option for my Screen Time passcode?
updated: 2026-12-10
related: forgot-screen-time-passcode, change-screen-time-passcode, screen-time-passcode, turn-off-screen-time-passcode, screen-time-family-sharing, screen-time-passcode-failed-attempts
faq: true
---
**On iOS 27 there's no separate "Forgot Passcode?" button any more: go to Settings > Screen Time > Passcode & Management > Change Screen Time Passcode, tap it again, and iOS asks for Face ID or your device passcode and, if needed, the Apple Account that was used to set up recovery.** If even that isn't offered, the passcode is usually managed by a parent through Family Sharing, or it was created without Screen Time Passcode Recovery. In those cases the reset has to come from the parent's device or from Apple Support. This page covers the owner's options only; it isn't a way around someone else's passcode.

## 1. You're on iOS 27 (the button moved)

Apple's current reset article, [If you forgot your Screen Time passcode](https://support.apple.com/HT211021), applies to iOS 27 and iPadOS 27, and its steps never mention a "Forgot Passcode?" link:

1. Open **Settings** > **Screen Time**.
2. Tap **Passcode & Management**.
3. Tap **Change Screen Time Passcode**, then **Change Screen Time Passcode** again.
4. Authenticate with Face ID or the passcode you use to unlock the iPhone. If asked, enter the Apple Account email and password used when the Screen Time passcode was set up.
5. Enter a new passcode twice.

If you were looking for the old link, this is the replacement. Full walkthrough: [forgot your Screen Time passcode](/forgot-screen-time-passcode/).

## 2. You're on iOS 26 or earlier

On older versions the link appears only after you tap **Change Screen Time Passcode** in **Settings > Screen Time**; it shows on the screen that asks for the old code. Users on Apple Community report the link didn't show until they tapped that option, and that very old versions (before iOS 13.4) don't have Apple Account recovery at all. Update the iPhone first if you can.

## 3. "Change Screen Time Passcode" itself isn't there

- **On iOS 27,** it lives inside **Passcode & Management**, not on the main Screen Time screen.
- **No passcode is set.** If you see **Lock Screen Time Settings** instead, there's nothing to change or recover; that button creates a new passcode.
- **A parent manages the device.** If your Apple Account is a child account in Family Sharing, Apple says the organizer or a parent or guardian resets the passcode "on their own device, not the child's device." The option is deliberately missing on the child's iPhone. Ask them: on their iPhone it's **Settings > Family > your name > Passcode & Management**.
- **A school or work profile** under **Settings > General > VPN & Device Management** can control Screen Time and hide these settings. Ask the organisation's IT team.

## 4. The passcode was set without recovery

Apple recommends you "don't skip adding a Screen Time Passcode Recovery". If it was skipped, or if recovery was set with a different Apple Account (a partner's, a parent's, an old account), iOS may offer no way to confirm who you are. Apple says you "must use the same account you entered when you first set up the Screen Time Passcode Recovery."

What to do:

1. Think about which Apple Account was signed in when the passcode was created. Try that one.
2. Make sure all your devices are on the latest software, as Apple recommends before changing Screen Time settings.
3. Contact [Apple Support](https://getsupport.apple.com/) and say the recovery option doesn't appear.

## The last resort: erase the iPhone

Users report that erasing the iPhone and setting it up as new removes the Screen Time passcode, but restoring a backup can bring the passcode back. Erasing also deletes everything on the device, including its Screen Time history. Only do this on a device you own, after a backup, and only after Apple Support can't help. Don't try passcode "finder" or "unlock" tools: they ask for full access to your phone or computer, and repeated guesses only trigger longer waits ([what happens after failed attempts](/screen-time-passcode-failed-attempts/)).

## Common questions

### Why does my friend's iPhone show the option and mine doesn't?

Different iOS versions, or one of you is a child account in Family Sharing. Compare **Settings > General > About > iOS Version**, and check **Settings > Family**.

### Can Apple tell me the old passcode?

No. Apple's process lets you set a new one; it doesn't reveal the old code.

### Does resetting the passcode delete my Screen Time data?

No. Only turning off App & Website Activity or erasing the device does.

## Where Screen Time History helps

If you do end up erasing a device, its Screen Time history goes with it. [Screen Time History](/) is a FREE Mac app that saves each day of Screen Time from your Mac, and from your iPhone when Share Across Devices is on, so days already saved stay after an erase. It can't bring back days from before it was installed.

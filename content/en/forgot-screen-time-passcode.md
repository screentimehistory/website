---
title: "Forgot your Screen Time passcode? How to reset it with your Apple Account"
description: Reset a forgotten Screen Time passcode the official way with your Apple Account on iPhone, iPad and Mac, how parents reset a child's, and what if it fails.
question: How do I reset my Screen Time passcode if I forgot it?
updated: 2026-12-19
related: app-limits-iphone, screen-time-ipad, see-child-screen-time-history, screen-time-privacy-who-can-see
schema: howto
---
**If you set up the Screen Time passcode yourself, reset it in Settings > Screen Time > Passcode & Management > Change Screen Time Passcode, then sign in with the Apple Account email and password you used when you created the passcode** (on iOS 26 and earlier, the option is in Screen Time under Change Screen Time Passcode). If it's a child's device in Family Sharing, the parent or organizer changes it from their own device. This page covers only Apple's official reset for the passcode owner; it isn't a way around a parent's passcode.

## Reset on iPhone or iPad (iOS 27 / iPadOS 27)

From Apple's support article [If you forgot the Screen Time passcode for an iPhone or iPad](https://support.apple.com/HT211021):

1. Open **Settings** and tap **Screen Time**.
2. Tap **Passcode & Management**.
3. Tap **Change Screen Time Passcode**, then tap **Change Screen Time Passcode** again.
4. Authenticate with Face ID or your device passcode. If asked, enter the **Apple Account email and password** you used when you set up the Screen Time passcode.
5. Enter a new Screen Time passcode and enter it again to confirm.

Apple recommends updating all devices in a Family Sharing group to the latest software first, so the change syncs.

## Reset on iOS 26 and earlier

Apple has a separate version of the article for older software. The flow is similar:

1. Open **Settings** > **Screen Time**.
2. Tap **Change Screen Time Passcode**, then **Change Screen Time Passcode** again.
3. Tap **Forgot Passcode?** and enter the Apple Account email and password used to set up the passcode.
4. Choose a new passcode.

## Reset on Mac

On Mac, open **System Settings** > **Screen Time**. Older versions of Apple's Mac guide describe clicking **Change Passcode**, then **Forgot Passcode**, and entering the Apple Account used to set it up. Apple's current [Mac User Guide](https://support.apple.com/guide/mac-help/mchl336af525) points to the iPhone and iPad article above for resets.

## Reset a child's Screen Time passcode (for parents)

If your child's Apple Account is in your Family Sharing group, do this on **your** device, not the child's:

1. Open **Settings** and tap **Family**, then your child's name.
2. Tap **Passcode & Management**.
3. Tap **Change Screen Time Passcode**, then tap it again, and follow the steps.

If your child's name doesn't appear, check that you're both signed in with your own Apple Accounts and that the child is in the Family Sharing group. Apple's article doesn't describe a separate path if a parent has forgotten the child's passcode beyond Apple Account recovery, so contact Apple Support if the steps don't work.

If you're the child: only the parent or guardian who set the passcode can change it. Ask them.

## If the reset doesn't work

- **Wrong Apple Account.** Apple says the reset only works with the Apple Account used when the passcode was first set up. That may not be the account signed in on the device; in a family it might be a parent's, a partner's or the child's account.
- **No recovery option.** Screen Time Passcode Recovery is optional during setup. If it was skipped, the Apple Account route may not appear. Contact [Apple Support](https://support.apple.com/contact) before trying anything drastic.
- **Erasing is a last resort.** Erasing and setting up a device as new removes the passcode but also all of its data, including Screen Time history. Back up first, and only do this on a device you own.
- **Too many attempts.** Users report that repeated wrong entries trigger a waiting period, so stop guessing and use the Apple Account reset.

## When the recovery button is missing

| What you see | What to do |
|---|---|
| No **Forgot Passcode?** on iOS 27 | This version uses the Face ID/device-passcode flow under **Passcode & Management** above; there is no separate link. |
| Older iOS without the link | Tap **Change Screen Time Passcode** again. Versions before iOS 13.4 lack Apple Account recovery; update if possible. |
| **Lock Screen Time Settings** instead | No Screen Time passcode is set; this creates one. |
| A managed child's account | The parent resets it on their own device. |
| Work or school device | Check **Settings > General > VPN & Device Management** and ask IT. |
| Recovery wasn't set up | Use the original recovery account, or contact [Apple Support](https://getsupport.apple.com/). |

Restoring a backup after an erase can bring the passcode back. Avoid passcode “finder” tools that demand access to the phone or its backups.

## Wrong attempts and waiting periods

Apple publishes no Screen Time lockout table. User reports describe about 1 minute after the sixth wrong entry, 5 after the seventh, 15 after the eighth and 60 after the ninth and later; versions vary. Stop guessing and use account recovery.

The device-unlock code has separate rules ([Apple Platform Security](https://support.apple.com/guide/security/sec20230a10d/web)). Its **Face ID & Passcode > Erase Data** option doesn't count Screen Time guesses, and no erase is reported after ten wrong Screen Time entries.

Parents can see **Last used** in **Settings > Family >** child's name **> Passcode & Management** ([Apple](https://support.apple.com/guide/child-safety/ty3v2rlzjie5/web)); iOS 27 also notifies them when the passcode is used ([Apple](https://support.apple.com/126533)). Apple doesn't document a separate alert for wrong attempts alone.

## Avoid this next time

- When you create a Screen Time passcode, don't skip **Screen Time Passcode Recovery**.
- Store the passcode in a password manager or with someone you trust.
- If you set limits for yourself and want them firm, let a friend choose the passcode, but make sure the recovery account is yours. See [App Limits on iPhone](/app-limits-iphone/).

## Common questions

### Will resetting the passcode delete my Screen Time history?

No. Changing the passcode doesn't clear usage data. Turning off App & Website Activity does.

### Is the Screen Time passcode the same as my iPhone passcode?

No. It's a separate 4-digit code that protects Screen Time settings, so it's worth choosing one that differs from your device passcode.

### Can Apple tell me my old passcode?

No. Apple's process lets you set a new one; it doesn't reveal the old code.

## Where Screen Time History helps

A passcode reset doesn't affect your history, but erasing a device does. [Screen Time History](/) is a Mac app that keeps every day of Screen Time from install, including your iPhone when Share Across Devices is on, with a backup in your own iCloud, so days already saved stay even if a device is later erased.

---
title: Why is my Mac Screen Time so high? When Apple counts time you weren't there
description: Mac Screen Time can count hours while the Mac sits locked, asleep or idle with an app open. Here's where the extra time comes from and how to check your real number.
question: Why is my Screen Time on Mac higher than I actually used it?
updated: 2026-12-19
related: screen-time-not-adding-up, screen-time-not-working-mac, screen-time-on-mac, screen-time-history-vs-apple-screen-time
---
**Mac Screen Time often counts time you weren't at the computer.** Many Mac users report hours added while the Mac was locked, asleep with the lid closed, or idle with a browser or video left open. Apple doesn't document exactly what counts on a Mac, so there is no official fix. The result is a daily total that can be hours above what you really used, even a full day of "use" overnight.

## Where the extra hours come from

- **The Lock Screen.** Locking the Mac and letting the display turn off doesn't always stop the count. Open apps can keep collecting time behind the Lock Screen, a pattern reported again and again in Apple Community threads.
- **Sleep and a closed lid.** Some people find seven or eight hours already logged in the morning after putting the Mac to sleep. Background wake-ups (mail, updates, **Wake for network access**) are a common suspect.
- **An app left in front.** A video, a browser tab or a document left open on an awake Mac counts as use, even if you walked away.
- **A total that doesn't match its own app list.** After some macOS updates, users have seen the total jump to many hours while the per-app rows add up to far less. See [why Screen Time doesn't add up](/screen-time-not-adding-up/).
- **All devices mixed in.** With **Share Across Devices** on, the **All Devices** view adds your iPhone and iPad to the Mac. Pick the Mac in the **Device** menu before you compare.

## How to check your real Mac number

1. Open **System Settings > Screen Time > App & Website Activity** and choose your Mac in the **Device** pop-up menu, not **All Devices**.
2. Switch to **Day** and look at the hourly bars. Bars at night or while you were away point to locked or sleep time.
3. Compare the total with the app list below it. A big gap means the total includes time no app explains.
4. To reduce sleep-time counting, turn off **Wake for network access** in **System Settings > Battery** (on a desktop Mac, **Energy**), then watch the next few nights.

## Compare the Mac and iPhone separately

On Mac, choose **This Mac**, note the total, then choose your iPhone for the same day or finished week. The **Device** menu appears only when another device shares data ([Apple Mac Help](https://support.apple.com/guide/mac-help/mchle37ec855/mac)). On iPhone, use **Settings > Screen Time > Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**), tap **Devices**, and pick the phone or Mac.

| Pattern | How to read it |
|---|---|
| Mac higher on weekdays | A workday can account for long foreground-app sessions. Check **Show Categories** before treating it as leisure. |
| Phone has less time but many pickups | Short checks can be frequent without adding many hours; compare [pickups](/iphone-pickups/). |
| Same service on both | Each device records its own usage. Compare them separately to see where the time went. |
| Mac apps appear in the phone report | **All Devices** is selected; choose the iPhone alone. |

Turning off **Share Across Devices** in **System Settings > Screen Time** separates the reports, but the Mac then loses the iPhone view and limits stop syncing. Apple's report requires switching devices rather than showing them side by side.

## A cleaner number with Screen Time History

[Screen Time History](/) is a FREE Mac app that reads the same Screen Time data your Mac records, but leaves out the time your Mac spends on the Lock Screen. A Mac left locked doesn't add hours, so your daily Mac total is closer to the time you actually sat at it. It also keeps every day from the day you install it, past Apple's roughly four weeks, and shows your iPhone next to the Mac with Share Across Devices on. It needs macOS 14 or later and Full Disk Access.

### Is Screen Time on iPhone more accurate than on Mac?

The iPhone counts time with the screen on, so a phone in your pocket adds little. A Mac stays awake with apps open much longer, so idle and locked time is a bigger problem there.

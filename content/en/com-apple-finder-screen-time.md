---
title: "com.apple.finder in Screen Time: why Finder shows up (even on iPhone)"
description: Finder or com.apple.finder in Screen Time is the Mac's file manager. Why it appears in your iPhone report, why it can show hours on a Mac, and how to read it.
question: What is com.apple.finder in Screen Time?
updated: 2026-12-11
related: iphone-vs-mac-screen-time, share-across-devices-screen-time, mac-screen-time-too-high, total-screen-time-all-devices, mac-screen-time-by-app, screen-time-not-adding-up
faq: true
---
**com.apple.finder is Finder, the Mac's file manager and desktop. If it appears in your iPhone's Screen Time, the time almost certainly came from your Mac: with Share Across Devices on, Screen Time combines usage from every device signed in to the same Apple Account, and a Mac app can show up under its bundle name (com.apple.finder) instead of its normal name.** It isn't something running on your iPhone. On the Mac itself, Finder collects time whenever it's the active app, including when you're just looking at the desktop.

## Why it appears on your iPhone

Screen Time on iPhone can show **All Devices** or one device. In the combined view, apps from your Mac are listed alongside iPhone apps. Users report Mac-only apps such as Finder, Disk Utility and Console appearing on their iPhone this way, and reports describe it as a sync side effect of using the same Apple Account on both ([Apple Community](https://discussions.apple.com/thread/256097001)). The raw name, com.apple.finder, appears when the iPhone has no app icon or display name for a Mac app.

To check:

1. Open **Settings > Screen Time** on the iPhone.
2. Open the full report: **Daily Average** on iOS 27, **See All App & Website Activity** on iOS 26 and earlier.
3. Tap **Devices** at the top and pick your **iPhone**. If com.apple.finder disappears, it came from the Mac.

More on how the two devices combine: [iPhone vs Mac Screen Time](/iphone-vs-mac-screen-time/) and [Share Across Devices](/share-across-devices-screen-time/).

## Why Finder can show hours on a Mac

On a Mac, Screen Time counts the app that's in front. Finder is in front more often than you'd think:

- **Clicking the desktop** makes Finder the active app.
- **Closing the last window** of another app often leaves Finder in front.
- **Moving or copying files** and browsing folders.
- **Leaving the Mac awake** with Finder in front. If the display doesn't sleep, Screen Time can keep counting.

Some users report Finder at 18 to 24 hours a day on a Mac they used for a few hours ([Apple Community](https://discussions.apple.com/thread/255946296)). That points to a stuck count or a Mac that never went idle, not real use. See [Mac Screen Time too high](/mac-screen-time-too-high/) for the full checklist.

## What to do if Finder looks wrong

1. **Let the display sleep.** Set a shorter display timer in System Settings > Lock Screen; see [Mac screen timeout](/mac-screen-timeout/).
2. **Restart the Mac** and update macOS.
3. **Check for apps that keep the Mac awake** in Activity Monitor > Energy > Preventing Sleep.
4. **Look at one device at a time** on both iPhone and Mac before comparing totals.

There is no way to remove Finder from the report or exclude it from tracking. If you want the iPhone report to show only iPhone time, use the device filter; turning Share Across Devices off also stops the Mac's apps from appearing, but then you lose the combined view.

## Common questions

### Is com.apple.finder spyware or a hidden app?

No. It's Apple's own Finder. Seeing it on an iPhone means Mac usage is being shared into the report.

### Why does it say com.apple.finder instead of Finder?

The iPhone doesn't have Finder installed, so it may show the identifier instead of a friendly name and icon. Other Mac apps can appear the same way.

### Does Finder time count toward my iPhone total?

Only in the All Devices view. The iPhone-only view excludes it.

## Where Screen Time History helps

Because Screen Time History runs on the Mac, it keeps Mac and iPhone side by side, so a big Finder number is easy to place on the right device. [Screen Time History](/) is a FREE Mac app that saves each day of Screen Time from your Mac, and your iPhone with Share Across Devices on, from the day you install it, and keeps it past Apple's four weeks. It needs macOS 14 or later and Full Disk Access.

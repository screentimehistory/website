---
title: Screen Time not working on Mac? Fixes for zero data and limits
description: Screen Time on Mac showing zero, missing your iPhone, or not enforcing limits? Check App & Website Activity, the Device menu and your Apple Account, then try these fixes.
question: Why is Screen Time not working on my Mac?
updated: 2026-12-02
related: screen-time-on-mac, how-to-check-screen-time-on-mac, screen-time-not-syncing, screen-time-not-working, mac-screen-time-history
schema: howto
---
**On a Mac, Screen Time usually "stops working" in one of three ways: the report shows zero, your iPhone is missing, or limits don't block anything.** Start by checking that **App & Website Activity** is turned on in **System Settings > Screen Time** and that you're looking at the right device in the **Device** pop-up menu. If both are right, a restart and a macOS update fix most cases. Missing iPhone data is a sync problem with Share Across Devices, not a Mac problem.

## Quick checks

1. Choose Apple menu > **System Settings**, then click **Screen Time** in the sidebar.
2. If you see **Turn On App & Website Activity**, reporting is off and nothing has been recorded. Turn it on; data starts from that moment.
3. Click **App & Website Activity** and look at the **Device** pop-up menu at the top. **All Devices** mixes in your iPhone and iPad; choose **This Mac** to see the Mac alone.
4. Check the date controls. You may be looking at a day or week with no use.
5. Check the account. If several people use the Mac, Screen Time is per macOS user. You only see the user you're logged in as.
6. Restart the Mac, then choose Apple menu > **System Settings > General > Software Update** and install any update.

## Screen Time shows zero or no data

- **Reporting was just turned on.** Screen Time doesn't fill in the past. You'll see data from today onward.
- **The Mac was idle.** Screen Time is meant to record use while the Mac is awake and unlocked, so a quiet day can really be low. (The opposite problem, hours counted while the Mac sat locked or asleep, is covered in [why Mac Screen Time is so high](/mac-screen-time-too-high/).)
- **After a macOS update.** Users in Apple's community forums have reported Mac Screen Time showing zero after point updates (for example, [this thread about macOS Sequoia 15.4.1](https://discussions.apple.com/thread/256056586)). Usually the fix is the next update, or turning App & Website Activity off and on.
- **Only websites show.** If the list shows websites but few apps, check that you're in the app view and not filtered to one category.

If only some apps are missing, see [Screen Time not showing apps](/screen-time-not-showing-apps/).

## Your iPhone doesn't show on the Mac

The Mac only lists your iPhone when both are signed in to the same Apple Account and **Share Across Devices** is turned on on both. On iPhone it's in **Settings > Screen Time > Manage Screen Time** (on iOS 26 and earlier, directly in **Settings > Screen Time**); on Mac it's at the bottom of **System Settings > Screen Time**. Then give it time: iPhone usage arrives through iCloud and can lag by hours. Full steps: [Screen Time not syncing](/screen-time-not-syncing/).

## Limits don't work on the Mac

- **The limit is set for the wrong user.** On a Mac, limits apply to the macOS user they were set for. A child with an admin account, or a second user account, can avoid them.
- **No Screen Time passcode.** Without one, the user can extend or ignore the limit. Set it under **System Settings > Screen Time > Lock Screen Time Settings**. The passcode wording can vary by macOS version.
- **The app is always allowed.** Apps on the always-allowed list keep working during Screen Time Schedule (Downtime on version 26 and earlier).
- **A browser other than Safari.** Website limits work best in Safari. Other browsers may not report each website separately.

## If nothing helps

These come from Apple's community forums, not Apple's official steps. The last ones cost data:

- Turn **Share Across Devices** off, restart, and turn it on again.
- Sign out of your Apple Account in **System Settings**, restart, and sign back in. This can reset Screen Time on the Mac.
- Turn **App & Website Activity** off, restart, and turn it on again. This deletes the Mac's Screen Time history, so take screenshots of anything you want to keep first. See [why Screen Time resets](/screen-time-reset/).

If the report works again but older days are gone, that's expected: macOS keeps only about four weeks. See [Mac Screen Time history](/mac-screen-time-history/).

## Common questions

### Does Screen Time work on all Macs?

It's in System Settings on current macOS versions; on older ones it's in System Preferences. If you can't find it at all, see [how to check Screen Time on Mac](/how-to-check-screen-time-on-mac/).

### Why is my Mac's Screen Time higher than I expected?

Check whether **All Devices** is selected. That adds your iPhone and iPad to the Mac's total. See [Is Screen Time wrong?](/screen-time-not-adding-up/).

## Where Screen Time History helps

[Screen Time History](/) is a Mac app that reads the same Screen Time data macOS collects, so it can't record anything macOS didn't. What it adds is memory: it keeps every day from the day you install it, for the Mac and for your iPhone when Share Across Devices is on, shown side by side. A later reset or one of the fixes above then doesn't erase the days already saved. It needs Full Disk Access, which is the only way to read Screen Time data on macOS.

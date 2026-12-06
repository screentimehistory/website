---
title: Screen Time not working on iPhone? Find the cause and fix it
description: Why is Screen Time not working? First work out which part is broken: the usage report, the limits, or sync between devices. Then use the fix for that part.
question: Why is my Screen Time not working?
updated: 2026-12-02
related: screen-time-not-showing-apps, screen-time-not-updating, screen-time-not-syncing, screen-time-not-adding-up, ipad-screen-time-not-working, screen-time-not-working-mac
schema: howto
---
**"Screen Time not working" can mean three different problems, and each has its own fix.** The report may be empty or frozen. The limits may not block anything (Screen Time Schedule and Time Allowances; on iOS 26 and earlier, Downtime and App Limits). Or one device's usage may not reach another. On a single device, restarting it and updating iOS fixes most cases. Usage that doesn't reach another device is nearly always an iCloud sync problem, not a problem with the device itself.

## Quick fixes that solve most cases

Try these in order and check Screen Time after each one:

1. **Restart the device.** Turn it fully off and on again. This clears most stuck reports and limits that don't kick in.
2. **Update iOS.** Go to **Settings > General > Software Update**. Screen Time bugs are often fixed in point releases.
3. **Check that App & Website Activity is on.** Go to **Settings > Screen Time**. If it offers **Turn On App & Website Activity**, reporting was off and nothing was recorded.
4. **Check the date and time.** Go to **Settings > General > Date & Time** and turn on **Set Automatically**. A wrong clock files usage under the wrong day.
5. **Turn off Low Power Mode** for a while. Background work, including Screen Time sync, is held back while it's on.

## Work out what isn't working

### The report is blank or frozen

If Screen Time shows no data or shows zero, see [Screen Time not showing](/screen-time-not-showing-apps/). If it shows numbers that stopped changing hours ago, see [Screen Time not updating](/screen-time-not-updating/). If only some apps are missing, see [Screen Time not showing apps](/screen-time-not-showing-apps/).

### The numbers look wrong

A total that seems too high often comes from several devices added together, or from an app that stayed on screen. That's counting, not a bug. [Is Screen Time wrong?](/screen-time-not-adding-up/) explains how to check, and [Screen Time not adding up](/screen-time-not-adding-up/) covers app times that don't add up to the total.

### Limits don't block apps

This is the most common complaint from parents.

- **Check the time allowance on the right device.** Limits apply to the account that set them. A limit set on your iPhone also applies to your iPad only when Share Across Devices is on on both.
- **"Ignore Limit" was tapped.** Without a Screen Time passcode, the user can tap **Ignore Limit** and keep going. Set a passcode under **Settings > Screen Time > Lock Screen Time Settings** (the wording can vary by iOS version). Use a code the child doesn't know.
- **The app is Always Allowed.** Apps on the Always Allowed list ignore Screen Time Schedule (Downtime on iOS 26 and earlier).
- **The app opens web content.** Some apps load websites inside the app. Use **Content & Privacy Restrictions** for web limits.
- **A known bug.** Apple has acknowledged Screen Time bugs that broke parental controls in some releases ([TechRadar report](https://www.techradar.com/phones/ios/apple-admits-bug-is-breaking-screen-time-parental-controls-on-ios-devices-but-a-fix-is-coming)). Update both the parent's and the child's device.

### Another device's usage doesn't show up

Your iPhone on your Mac or iPad, or a child's phone on a parent's phone: both depend on iCloud. See [Screen Time not syncing](/screen-time-not-syncing/). A parent who sees "has not been available for 7 days" should read [that message explained](/screen-time-not-available-7-days/).

### It's broken on a specific device

- iPad: [iPad Screen Time not working](/ipad-screen-time-not-working/)
- Mac: [Screen Time not working on Mac](/screen-time-not-working-mac/)

## If nothing helps

These come from Apple's community forums. Apple doesn't list them as official steps, and the last ones cost you data:

- **Turn Share Across Devices off, restart, then turn it on again.**
- **Sign out of your Apple Account and sign back in.** This can reset Screen Time on that device.
- **Reset All Settings** (**Settings > General > Transfer or Reset iPhone > Reset > Reset All Settings**). Your apps and files stay, but settings such as Wi-Fi passwords go back to defaults.
- **Turn App & Website Activity off and on.** This deletes that device's Screen Time history and turns off your limits. Take screenshots first. [Why did my Screen Time reset?](/screen-time-reset/) explains what it clears.

If none of this works, contact Apple Support. Tell them your iOS version and exactly which part fails.

## Where Screen Time History helps

[Screen Time History](/) doesn't fix Apple's limits and doesn't block apps. If what you need is a usage record that survives these fixes, it helps. The Mac app keeps every day of Screen Time from the day you install it, including your iPhone when Share Across Devices is on. A later reset or sign-out then doesn't erase the days already saved.

---
title: Screen Time not showing apps? Why apps are missing and how to fix it
description: When Screen Time shows a total but no apps, or leaves some apps out, the list is usually cut off, filtered to another device or stuck. How to find the missing apps.
question: Why is my Screen Time not showing apps?
updated: 2026-12-06
related: screen-time-by-app, screen-time-not-adding-up, screen-time-not-updating, screen-time-not-working
schema: howto
---
**Most of the time the apps are there but hidden by how the list is shown.** Screen Time lists only the top apps until you tap **Show More**, can be filtered to a single device, and groups some time under websites or system items instead of an app name. If the report shows a total but the app list is completely empty, reporting is usually stuck, and a restart and software update fix it. If the whole report is blank, check that **App & Website Activity** is on in **Settings > Screen Time**, then restart the device.

## Find apps that seem to be missing

### On iPhone or iPad

1. Open **Settings > Screen Time** and tap **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**).
2. Choose **Day** or **Week**, and the day you care about.
3. If you have more than one device, tap **Devices** at the top and choose the device the app runs on, or all devices.
4. Scroll to **Most Used** and tap **Show More** until the list ends.
5. Tap **Show Categories** to switch to categories, then tap a category to see the apps inside it. Tap again to switch back to apps.

### On Mac

1. Choose **Apple menu > System Settings > Screen Time** and click **App & Website Activity**.
2. Pick the device from the **Device** pop-up menu, or **All Devices**.
3. Click **Apps** (not **Categories**) and scroll the list.

## Why apps don't appear

### The list is cut off

Only the most-used apps show at first. An app you used for a few minutes may sit far down the list. An app won't appear for a day you didn't open it.

### You're looking at another device

On a Mac showing your iPhone, or the other way round, the list only contains apps used on the selected device. Apps used on an iPad won't appear when the iPhone is selected.

### The time went to a website or system screen

A video watched in Safari shows as the website, not as an app. Time on the Home Screen and Lock Screen isn't credited to any app. That's also why [the app times don't add up to the total](/screen-time-not-adding-up/).

### The day isn't over or hasn't synced

For your own device, apps normally appear within minutes. For another device, the app list arrives with sync, which can take hours. See [Screen Time not syncing](/screen-time-not-syncing/).

### The app was deleted

Usage from a deleted app can drop out of the list or show without its icon. That depends on the iOS version, and Apple doesn't document it.

## Total shows, but the app list is empty

This is a reporting glitch reported in Apple's forums, often after an update. Try in order:

1. **Restart the device.**
2. **Update** via **Settings > General > Software Update** (Mac: **System Settings > General > Software Update**).
3. **Check that App & Website Activity is on** in **Settings > Screen Time**.
4. **Turn Share Across Devices off and on** if the missing apps are from another device.
5. As a last resort, **turn App & Website Activity off and on**. That deletes the device's Screen Time history and limits, so save screenshots first; see [Why did my Screen Time reset?](/screen-time-reset/) before doing it.

For a permanently blank report, other community suggestions include signing out of and back into the Apple Account, then **Settings > General > Transfer or Reset iPhone > Reset > Reset All Settings** as a final step. This resets settings, not your data. If the report stays empty, contact Apple Support.

## If the whole report is blank

In **Settings > Screen Time** (Mac: **System Settings > Screen Time**), look for **Turn On App & Website Activity**. If it is off, turn it on: recording only starts then, and a recent reset can also leave little data yet.

Open **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**) and switch between **Day** and **Week**; sometimes one view loads when the other doesn't. On Mac, open **App & Website Activity** and check the **Device** menu. Restart, update, then wait a few minutes unlocked and on Wi-Fi before checking again. If only today is empty, see [Screen Time not updating](/screen-time-not-updating/).

An iPhone missing from the Mac's **Device** menu needs **Share Across Devices** enabled on both devices, with the same Apple Account. If Screen Time itself is missing from Settings, a work or school organization may restrict it; a child account's options also depend on the family organizer.

## Apps missing when you set a limit

When you add a time allowance (App Limit on iOS 26 and earlier), the picker shows categories and the apps installed on that device. An app only installed on another device won't appear there. Install it first, or set the limit on the device where it's installed.

## Common questions

### Why do I see "Other" instead of app names?

Some usage isn't tied to a recognisable app. If "Other" keeps growing for no reason, it's a known bug: restart and update. See [Is Screen Time wrong?](/screen-time-not-adding-up/).

### Why is a child's report missing on the parent's device?

Family reports need the child's device online, signed in to their own Apple Account and running a recent iOS. Community suggestions include restarting the child's device or turning its **App & Website Activity** off and on. The latter clears the child's history on that device; these are community suggestions, not official Apple fixes.

### Can I see apps from a week ago?

Yes, for about four weeks. Tap back in **Week** or **Day** view. Older days are deleted by Apple.

## Where Screen Time History helps

[Screen Time History](/) lists your most-used apps for any day, week, month or year since you installed it, for your Mac and for your iPhone when Share Across Devices is on, with a daily per-app export. It reads Apple's own data, so if Apple didn't record an app, the app can't show it either.

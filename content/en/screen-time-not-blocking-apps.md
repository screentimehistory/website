---
title: Screen Time not blocking apps? Settings to check (iOS 27)
description: Time Allowances or a Screen Time Schedule not blocking an app? Check the passcode, Always Allowed, categories, the right device and iOS versions. For owners and parents.
question: Why is Screen Time not blocking apps?
updated: 2026-12-02
related: screen-time-not-working, app-limits-iphone, screen-time-downtime, screen-time-family-sharing, forgot-screen-time-passcode, screen-time-schedule-ios-27
schema: howto
---
**Usually one setting is letting the app through: no Screen Time passcode, the app is on the Always Allowed list, the app isn't in a category that has an allowance, or the limit was set on a different device.** On iOS 27, Time Allowances and Screen Time Schedule (on iOS 26 and earlier: App Limits and Downtime) only block apps when a passcode protects them. In families, every device also needs version 27 for the new controls. This page is for the device owner or the parent managing a child's device.

## Quick checks, in order

1. **Is a Screen Time passcode set?** Without one, the limit screen can be dismissed. Go to **Settings > Screen Time > Passcode & Management > Lock Screen Time Settings** (on iOS 26 and earlier: **Lock Screen Time Settings** in Screen Time). For a child, set it from your own device: **Settings > Family**, child's name, **Passcode & Management**. Apple's steps: [How to set a Screen Time passcode](https://support.apple.com/126533).
2. **Is the app Always Allowed?** Go to **Settings > Screen Time > Always Allowed**. Apps there stay available during the schedule and after allowances run out. Remove any you meant to limit.
3. **Is the app in a limited category?** Time Allowances on iOS 27 work by category. Go to **Time Allowances > Manage Categories**, tap a category and check which apps are in it. Apple says you can add categories and change which apps belong to them ([iPhone User Guide](https://support.apple.com/guide/iphone/set-schedules-and-time-allowances-iphb0c7313c9/27/ios/27)).
4. **Is the schedule actually on?** In **Screen Time Schedule**, **Schedule** must be on and the time window must cover the current day and time. If you want allowances to apply only inside your windows, check **Match Screen Time Schedule** in Time Allowances.
5. **Is reporting on?** Limits rely on App & Website Activity. If **Settings > Screen Time** offers **Turn On App & Website Activity**, nothing is being tracked or enforced.

## The limit is on a different device

- **Your own devices:** limits set on your iPhone apply to your iPad and Mac only when **Share Across Devices** is on on each of them (iOS 27: **Settings > Screen Time > Manage Screen Time**). Otherwise each device keeps its own settings. See [Share Across Devices not working](/screen-time-not-syncing/).
- **A child's devices:** set limits from **your** device under **Settings > Family**, the child's name, **Screen Time**. Settings made on the child's own device without the parent passcode are easy for them to change.

## Mixed iOS 26 and iOS 27 devices in a family

Apple says the redesigned controls need iOS 27, iPadOS 27, macOS 27, watchOS 27 or visionOS 27 on every device in the Family Sharing group ([Apple](https://support.apple.com/guide/child-safety/k6zl0kw9zbgr/web)). Press reports say devices that can't update keep using the iOS 26 Screen Time settings ([9to5Mac](https://9to5mac.com/2026/06/10/apple-is-giving-screen-time-and-parental-controls-a-long-overdue-upgrade-in-ios-27/)). So a child's older iPad may still be governed by App Limits and Downtime, not the new allowances. Update every device you can, then check the older ones' settings separately.

## The app is still usable another way

- **Websites:** an app can be limited while the same service still works in Safari. On a child's device, use **Apps & Websites** in their Screen Time settings to block or allow sites, and **Ask to Browse** on iOS 27 to require approval for new sites ([Apple](https://support.apple.com/105121)). On iOS 26 and earlier, use **Content & Privacy Restrictions > Web Content** (the label can vary by version).
- **Apps that open other content inside them:** some apps show web pages or videos internally. Category limits apply to the app itself, so check which category it's in.

## A child keeps getting extra time

- Apple says the parent gets a notification whenever the Screen Time passcode is used on the child's device ([Apple](https://support.apple.com/126533)). If you see those and didn't enter it, change the passcode from your device to one the child doesn't know.
- Check whether more time was granted through a request you approved, or a quick action like **allow unlimited time** on iOS 27 that's still active.
- Look at the child's report for the app to see when it was used. See [a child's Screen Time history](/see-child-screen-time-history/).

## If the settings are right and it still doesn't block

1. Restart the device.
2. Update iOS on both the parent's and the child's device (**Settings > General > Software Update**). Apple has acknowledged Screen Time bugs affecting parental controls in some past releases ([TechRadar](https://www.techradar.com/phones/ios/apple-admits-bug-is-breaking-screen-time-parental-controls-on-ios-devices-but-a-fix-is-coming)).
3. Make sure **Settings > General > Date & Time > Set Automatically** is on, so schedules follow the right clock.
4. Delete the allowance or schedule and create it again.

For other kinds of failure (blank report, sync problems), see [Screen Time not working](/screen-time-not-working/).

## Common questions

### Why can I still tap "Ignore Limit"?

Because no Screen Time passcode is set, or you're the one who knows it. Limits you set for yourself are reminders unless someone else holds the passcode.

### Can I block a single app instead of a category?

On a child's device, yes: **Apps & Websites**, select the app, **Block App**. Apple says blocked apps are dimmed on the Home Screen, not deleted ([Apple](https://support.apple.com/105121)). For your own limits, put the app in its own category.

### I forgot the passcode I set. How do I fix the limits?

Reset it with your Apple Account; see [forgot Screen Time passcode](/forgot-screen-time-passcode/).

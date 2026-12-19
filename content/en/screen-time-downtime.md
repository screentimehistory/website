---
title: Screen Time Downtime: where it went in iOS 27 and how to set it
description: In iOS 27, Downtime became Screen Time Schedule with time windows. How to set it up on iPhone and Mac, the iOS 26 Downtime steps, and fixes.
question: Where is Downtime in Screen Time and how do I set it up?
updated: 2026-12-02
related: screen-time-history-vs-apple-screen-time, screen-time-not-updating, screen-time-on-mac, screen-time-family-sharing
schema: howto
---
**In iOS 27, Downtime is called Screen Time Schedule.** Go to **Settings > Screen Time > Screen Time Schedule** and turn on **Schedule**, then add time windows and choose which app categories are allowed in each. On iOS 26 and earlier it's still **Settings > Screen Time > Downtime**, with one start and end time and a list of apps that stay available. Both do the same basic job: outside the apps you allow, the device is locked down during the hours you pick.

## Set up Screen Time Schedule (iOS 27)

Apple describes this in [Set Screen Time Schedules and Time Allowances on iPhone](https://support.apple.com/guide/iphone/iphb0c7313c9/ios).

1. Open **Settings** and tap **Screen Time**. If Screen Time is off, tap **Screen Time Schedule**, then **Turn On App & Website Activity**.
2. Tap **Screen Time Schedule**, then turn on **Schedule**.
3. Add a schedule and pick the days it applies to (for example weekdays and weekends separately).
4. Add or edit **time windows**: give each a name, a start and stop time, and the app categories allowed during it.
5. In **Settings > Screen Time > Always Allowed**, pick apps and contacts that stay available at all times, regardless of the schedule.

If you also use Time Allowances, turn on **Match Screen Time Schedule** so the allowances follow your time windows.

The big change from Downtime is that a day can have several windows ("Work", "Evening", "Night") instead of a single on/off period. Apple says Screen Time Schedules need iOS 27, iPadOS 27, macOS 27, watchOS 27 or visionOS 27 or later on all your devices; in a Family Sharing group, every device has to be updated.

To turn it off: **Settings > Screen Time > Screen Time Schedule**, then turn off **Schedule**.

## Set up Downtime (iOS 26 and earlier)

1. Open **Settings > Screen Time** and tap **Downtime**.
2. Turn on **Scheduled**, then choose **Every Day** or **Customize Days** and set start and end times.
3. To start Downtime right now instead, tap **Turn On Downtime Until Tomorrow** (or **Until Schedule** if a schedule is set).
4. Go back and open **Always Allowed** to choose apps that keep working, such as Phone, Messages or Maps.
5. If you use a Screen Time passcode, turn on **Block at Downtime** so the device actually blocks apps instead of only showing a reminder.

You get a reminder five minutes before Downtime begins. Phone calls and the apps you allowed stay available.

## On a Mac

Open **System Settings > Screen Time** and click **Screen Time Schedule** (on macOS 26 and earlier: **Downtime**). The options match the iPhone. With **Share Across Devices** on, Apple says your schedules and limits apply to your iPhone, iPad and Mac together. For more Mac settings, see [changing Screen Time settings on Mac](/screen-time-on-mac/).

## For a child

Parents set it from their own device: **Settings > Family**, tap the child's name, then **Screen Time Schedule**. In iOS 27, Apple's default windows include Before School, School and After School, and you can pause device use or change the day's schedule as a quick action. Steps are in [Screen Time and Family Sharing](/screen-time-family-sharing/).

## When Downtime or the schedule doesn't block anything

- **No passcode, or Block at Downtime off (iOS 26).** Without it, Downtime is a reminder you can dismiss with **Ignore Limit**. On your own device this is often what people want: a nudge, not a lock.
- **App is in Always Allowed.** Check the list; Messages and Phone are often there by default.
- **Share Across Devices mismatch.** If one device has it off, that device keeps its own settings.
- **Mixed versions.** Apple says the iOS 27 schedule needs version 27 everywhere. An older iPad in the same account may still follow the old Downtime rules.
- **A schedule stuck on.** Some users on iOS 26 report Downtime turning on by itself or refusing to turn off. Turning off the schedule, restarting, and setting it again is the usual first fix. More in [Screen Time not working](/screen-time-not-updating/).

## Does Downtime work?

As a tool to stop yourself, it works if you treat it as a commitment, because on your own device you can always skip it. Many people get more from first seeing when they actually use the phone, then putting the schedule on those hours. [Screen Time limits vs tracking](/screen-time-history-vs-apple-screen-time/) covers the difference, and [screen time before bed](/screen-time-before-bed/) uses an evening schedule as its main example.

## Where Screen Time History helps

[Screen Time History](/) doesn't set schedules or block apps. What it does is keep your Screen Time data on the Mac from the day you install it, iPhone included with Share Across Devices, with an hour-by-hour heat map. That lets you see whether your evening hours actually got quieter in the months after you turned on a schedule, which Apple's four-week report can't show.

## Common questions

### Is Downtime gone in iOS 27?

The name is. Its job moved into Screen Time Schedule, and App Limits became Time Allowances. If you set up Downtime before updating, review your settings afterward; Apple prompts parents to review existing controls.

### Does Downtime block calls?

No. Phone calls stay available, and on iOS 26 Communication Limits decide who can reach you during Downtime. See [communication limits](/communication-limits/).

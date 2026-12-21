---
title: Screen time tracker for Mac without a subscription
description: You can track Mac screen time with no subscription: macOS Screen Time is built in, and ActivityWatch is open source. How to set each up and what each one misses.
question: How can I track screen time on my Mac without paying for a subscription?
updated: 2026-12-02
related: how-to-check-screen-time-on-mac, activitywatch-alternative-mac, timing-app-alternative, rescuetime-alternative-mac, export-screen-time-data-mac, screen-time-on-mac
schema: howto
faq: true
---
**Use the tracker macOS already has: Screen Time in System Settings records time per app and website on your Mac, with no subscription and no extra account.** If you want a more detailed log, such as window titles or a timeline, ActivityWatch is free and open source. The popular dedicated trackers, Timing and RescueTime, are subscription products, which is why many people look for another route.

## Option 1: macOS Screen Time (built in)

1. Choose **Apple menu > System Settings**, then click **Screen Time**.
2. Click **App & Website Activity** and turn it on if it's off.
3. Optional: turn on **Share Across Devices** to include your iPhone and iPad, and **Include Website Data** for Safari sites.
4. Open **App & Website Activity** any time to see the day or week, time per app or category, pickups and notifications.

What you get: per-app and per-website time, categories, pickups, notifications, limits, and combined totals for all your Apple devices. What you don't get: history past roughly four weeks, window titles or projects, and any way to export the report. Apple's guide: [View App & Website Activity on Mac](https://support.apple.com/guide/mac-help/view-app-website-activity-settings-screen-mchle37ec855/mac).

## Option 2: ActivityWatch (open source)

[ActivityWatch](https://activitywatch.net/) runs on macOS, Windows, Linux and Android and is free under the MPL-2.0 license; optional support plans exist but don't gate features.

1. Download the macOS build from the official site and move it to Applications.
2. Grant the Accessibility permission it asks for, so it can read the active window.
3. Add the browser extension for Chrome or Firefox if you want website tracking.
4. Open its dashboard in your browser to see the timeline and app totals.

What you get: a detailed local log of the active app and window title, with idle (AFK) detection and data kept on your Mac. What you don't get: your iPhone (there's no iOS app), Apple's pickup and notification counts, or anything from before you installed it.

## Option 3: keep the built-in data yourself

If Screen Time's numbers are enough but four weeks isn't, save them before they're deleted:

- Take a weekly screenshot of the **App & Website Activity** week view.
- Copy weekly totals into a [Screen Time spreadsheet](/screen-time-spreadsheet/).
- If you're technical, the underlying database can be read directly; see [knowledgeC.db](/knowledgec-db-screen-time/) and [exporting Screen Time data on Mac](/export-screen-time-data-mac/).

## Subscription trackers, for comparison

- **Timing** is a Mac time tracker sold as a monthly or yearly subscription with a free trial ([Timing pricing](https://timingapp.com/pricing)). Its higher editions can import iPhone usage from Screen Time.
- **RescueTime** has a free Lite plan and paid monthly or annual plans; its iPhone app requires a paid plan ([RescueTime pricing](https://www.rescuetime.com/pricing)).

Both are strong for work time tracking: projects, timesheets, reports for clients. If you only want to know where your screen time goes, you may not need them. See [Timing alternatives](/timing-app-alternative/) and [RescueTime alternatives on Mac](/rescuetime-alternative-mac/).

## Common questions

### Does macOS Screen Time slow down my Mac?

No noticeable effect. It's a system feature that runs whether or not you look at the report, as long as App & Website Activity is on.

### Can I see my iPhone time on the Mac without an app?

Yes. Turn on Share Across Devices on both devices, then pick the iPhone from the device menu in **App & Website Activity**. If it doesn't appear, see [Share Across Devices not working](/screen-time-not-syncing/).

### Why does Screen Time show less than ActivityWatch (or the reverse)?

They measure differently. ActivityWatch uses idle detection and window focus; Screen Time counts time an app is in use on screen. Small differences are normal.

## Where Screen Time History helps

[Screen Time History](/) is a FREE Mac app (macOS 14+), with no subscription, that reads the Screen Time data your Mac already records and keeps every day from install, iPhone included via Share Across Devices. It needs Full Disk Access, has no account or analytics, backs up to your own iCloud, and exports per-app daily data. It doesn't block apps or track window titles.

---
title: How to turn on and check Screen Time on a Mac
description: On a Mac, open System Settings > Screen Time > App & Website Activity and turn it on. Turn on Share Across Devices to see your iPhone's usage on the Mac too.
question: How do I see Screen Time on my Mac?
updated: 2026-12-19
related: screen-time-not-syncing, screen-time-by-app, screen-time-not-showing-apps, screen-time-history-app-mac
schema: howto
---
**Open the Apple menu > System Settings > Screen Time, then click App & Website Activity.** If it's not on yet, click **Turn On App & Website Activity** and the Mac starts recording which apps and websites you use. To see your iPhone or iPad on the Mac as well, turn on **Share Across Devices** on every device, all signed in to the same Apple Account. Like on iPhone, the Mac shows only about the last four weeks.

## Turn on Screen Time on Mac

1. Choose **Apple menu** > **System Settings**, then click **Screen Time** in the sidebar. You may need to scroll down the sidebar.
2. If you're a parent in a Family Sharing group, choose yourself from the **Family Member** pop-up menu.
3. Click **App & Website Activity**, then click **Turn On App & Website Activity**.
4. Click the back button, scroll down, and turn on **Share Across Devices** if you want other devices included.
5. Optionally, turn on **Lock Screen Time Settings** to require a passcode for changes.

Turn on **Share Across Devices** on your iPhone too, in **Settings** > **Screen Time** > **Manage Screen Time** (on iOS 26 and earlier, directly in **Settings** > **Screen Time**). Apple requires it on each device you want included.

## Read the report

In **System Settings** > **Screen Time** > **App & Website Activity**:

- **Device pop-up menu**: pick one device, or **All Devices** for combined totals. It only appears when Screen Time is set up on more than one device.
- **Today**, the **left and right arrows**, and the **Date pop-up menu**: move between days, or switch to a week such as **This Week** or **Last Week**.
- **Chart**: total usage, with the top categories colored.
- **Show pop-up menu** under the chart: switch between **Show Apps** and **Show Categories**. Apps are ranked by time. Click one to filter the chart, then **All Apps** or **All Usage** to return to the total. Day bars are hours; Week bars are days.

Hover over an app and click **Info** for its category, age rating and limit, or **Add Limit** to set one. [Apple's report guide](https://support.apple.com/guide/mac-help/mchle37ec855/mac) describes these controls.

The Screen Time pane also has **Notifications** and **Pickups** sections, which show how many notifications you got per app and how often you woke a device and which app you opened first.

## If you can't find Screen Time

It isn't a separate app or menu bar item. Search the System Settings sidebar, or press **Command–Space**, type **Screen Time** and press **Return**. On Catalina through Monterey, use **System Preferences > Screen Time > App Usage**; Mojave and earlier have no Screen Time. A Guest User or work-managed account may have missing or locked settings.

## Read it for work

Choose **This Mac** and your work user account. Compare complete weeks, top apps and evening or weekend bars. Categories can mix work and personal use. Screen Time has no projects, clients or billable-hours tracking; Activity Monitor shows resource use rather than usage time.

## Where the history lives

The older database is `knowledgeC.db` in `~/Library/Application Support/Knowledge/`. Since macOS 13, Apple also records usage in `~/Library/Biome`. Reading these needs Full Disk Access. Copy a database before querying it; it has the same short history window. See [knowledgeC.db and Screen Time](/knowledgec-db-screen-time/).

A Time Machine backup may contain database copies, but Apple offers no Screen Time restore feature for them. For a lasting record, save weekly screenshots or use the [Mac export options](/export-screen-time-data-mac/).

## What the Mac counts

Screen Time on Mac counts time an app or website is in front while you use the Mac. An app left open in front while you step away can add time. Websites you visit can appear under their own names, separate from the browser. If numbers look off, see [why Screen Time can be wrong](/screen-time-not-adding-up/).

## Limits to know

- **About four weeks of history.** Older days disappear from the report and database. There is no month or year view. See [how far back Screen Time goes](/see-screen-time-from-months-ago/).
- **No export.** System Settings has no button to save or export the report.
- **Sync isn't instant.** iPhone usage reaches the Mac through iCloud and can lag by hours. If the iPhone is missing from the **Device** pop-up menu, see [Share Across Devices not working](/screen-time-not-syncing/).
- **Same Apple Account only.** A Mac signed in to a different account can't show your iPhone's personal usage. Children's devices show up for parents through Family Sharing instead.

## Change limits or turn Screen Time off

Tracking alone blocks nothing. Open **Screen Time Schedule** or **Time Allowances** (on version 26 and earlier: **Downtime**, **App Limits**) to change controls. Select a limit and click **Edit**, **Add Limit** or the remove (−) button. Use **Always Allowed** for exceptions. Parents choose the child in **Family Member** first. Use **Change Passcode** to change the code, or turn off **Lock Screen Time Settings** to remove it. If settings are managed by a parent or organization, ask them to change them. Apple's [Screen Time guide](https://support.apple.com/guide/mac-help/mchlfafa9773/mac) covers schedules.

To stop tracking, click **App & Website Activity > Turn Off App & Website Activity** and enter the passcode if asked. This clears the Mac's history and stops its limits. To keep iPhone tracking on, turn off **Share Across Devices** on the Mac first, then check the iPhone afterwards ([Apple's settings guide](https://support.apple.com/guide/mac-help/change-screen-time-settings-on-mac-mchlca5139d2/mac)). To separate reports without losing history, filter by device or turn off sharing only.

## Where Screen Time History helps

[Screen Time History](/) is a Mac app (macOS 14 or later) that reads the same Screen Time data System Settings shows and keeps every day from the day you install it. With Share Across Devices on, it includes your iPhone and shows it next to the Mac, with day, week, month and year totals. It doesn't set limits or replace Apple's controls.

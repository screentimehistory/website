---
title: Screen Time after travel and time zone changes
description: Screen Time uses your device's local clock, so crossing time zones can make a day look too short or too long and shift limits. What to expect and how to fix it.
question: Why is my Screen Time wrong after changing time zones?
updated: 2026-12-02
related: screen-time-not-resetting-at-midnight, screen-time-not-adding-up, screen-time-by-hour, screen-time-reset
faq: true
---
**Screen Time records usage against your device's local date and time, so when you change time zones the day boundaries move with you.** Flying east shortens a day, flying west lengthens it, and usage near midnight can land on a different date than you expect. Odd totals for a travel day are normal. If they stay wrong after you've arrived, the usual cause is a clock that isn't set to update automatically.

## What to expect on a travel day

- **Flying east** (for example New York to London): your day loses hours, so the total can look low and the next day starts "early".
- **Flying west** (for example London to Los Angeles): your day gains hours, so a day of normal use can show well over a usual total, sometimes beyond 24 hours of clock time between midnights.
- **The hourly chart** in the **Day** view can show gaps or stacked hours around the moment the time zone changed. See [Screen Time by hour](/screen-time-by-hour/) for how that chart is built.
- **The daily average** for that week is pulled up or down a little by the unusual day.

None of this means data is lost. Compare whole weeks, not single travel days.

## Make sure the clock follows you

Apple community answers point to the same fix: Screen Time reports usage by the date and time the device is set to, so every device should update its time zone automatically ([Apple Community discussion](https://discussions.apple.com/thread/256172091)).

### On iPhone or iPad

1. Open **Settings > General > Date & Time**.
2. Turn on **Set Automatically**.
3. If the time zone still looks wrong, check **Settings > Privacy & Security > Location Services > System Services** and make sure **Setting Time Zone** is on.

While Screen Time is on, you may find you can't turn **Set Automatically** off; that's intentional, to stop the clock being changed to get around limits.

### On Mac

1. Open **System Settings > General > Date & Time**.
2. Turn on **Set time and date automatically** and **Set time zone automatically using your current location**.

If your iPhone and Mac are in different time zones (say you travel with the phone but the Mac stays home), the same usage can appear on slightly different days on each device. That's expected with **Share Across Devices**.

## Limits and schedules while travelling

Screen Time Schedule and Time Allowances (on iOS 26 and earlier: Downtime and App Limits) run on local time. After a long flight:

- A bedtime schedule follows the new local clock, so it may start in the middle of your afternoon at home time, or not at all on the day you fly.
- Daily allowances reset at local midnight, which can mean two resets close together, or a long gap.
- Users report that limits can briefly misfire right after a time change. A restart once you've arrived usually settles it.

For a child travelling with their own device, check that their device also has automatic time zone on, since that's what their schedule follows.

## If totals still look wrong after the trip

1. Confirm automatic date and time are on (above), on every device.
2. Restart the device.
3. Wait a day: Share Across Devices can deliver another device's usage late, which can make a day change after the fact.
4. If one day remains clearly wrong, there's no way to edit it. It will age out with the rest of the report after about four weeks.

For totals that never add up, see [Screen Time not adding up](/screen-time-not-adding-up/). If today won't start at midnight at all, see [Screen Time not resetting at midnight](/screen-time-not-resetting-at-midnight/).

## Common questions

### Does Screen Time use my home time zone or local time?

Local time on the device, whatever its clock is set to.

### Can a day show more than 24 hours of screen time?

A travel day that gains hours is longer than 24 hours between midnights, so a very high total is possible. A normal day showing more than 24 hours means a reporting bug, not real use.

## Where Screen Time History helps

[Screen Time History](/) keeps every day as Screen Time recorded it, with daily and hourly views, so a trip shows up in your history as one odd day among many rather than a mystery. Its weekly, monthly and yearly averages make a single travel day matter less.

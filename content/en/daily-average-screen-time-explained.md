---
title: Daily average Screen Time explained: what the number means
description: Screen Time's daily average is a week's total divided by the days in that week so far. Why it jumps early in the week, what it includes, and why it can differ between devices.
question: What does daily average mean in Screen Time?
updated: 2026-12-19
related: average-screen-time, screen-time-not-adding-up, see-last-week-screen-time
faq: true
---
**The daily average is the total screen time for the selected week divided by the number of days counted in that week.** For a finished week, that's the week's total divided by seven. For the current week, it's only the days so far, which is why the number can swing on Monday and settle by the weekend. The percentage next to it compares this average with the previous week's. You find it in **Settings** > **Screen Time** > **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity** > **Week**), and in the week view of **App & Website Activity** on a Mac.

## How it's calculated

Take a finished week: Monday 3 h, Tuesday 4 h, Wednesday 2 h, Thursday 5 h, Friday 3 h, Saturday 6 h, Sunday 5 h. The total is 28 hours, and 28 ÷ 7 = **4 hours per day**.

Now the current week, checked on Wednesday evening after 3 h, 4 h and 2 h: 9 ÷ 3 = **3 hours per day**. Add a heavy weekend and it climbs. That's normal, not a bug.

The dashed line across the bar chart marks this average, so bars above the line are days you used more than average.

## What the average includes

- **All time the screen was on and in use** for apps and websites on the selected device(s): watching video, navigation, reading, calls with the screen on.
- **Every device included in the view.** With **Share Across Devices** on, the report can combine iPhone, iPad and Mac. Choose one device under **Devices** (iPhone) or the **Device** pop-up menu (Mac) to see a single device's average.
- **Days when you barely used the device.** A day with very little use still counts as a day in the week, pulling the average down.

## What it doesn't include

- **Other weeks.** Each week has its own average. Apple doesn't calculate a monthly, yearly or "all-time" average.
- **Time on other devices** that aren't signed in to the same Apple Account with Share Across Devices on.
- **Days that were deleted or not recorded.** If Screen Time was off for part of a week, those days simply aren't there.

## The percentage and arrow

Next to the average you'll see something like "↑ 12% from last week". It compares this week's daily average with last week's. Early in a week it compares a partial week with a full one, so it's most meaningful once the week is over. For a cleaner comparison, look at two finished weeks side by side; see [last week's Screen Time](/see-last-week-screen-time/).

## Why the average can look wrong

- **Different devices on iPhone and Mac.** One may show **All Devices**, the other only itself.
- **A screen left on.** An unlocked phone playing video, or a Mac app in front while you're away, adds hours. See [why Screen Time can be wrong](/screen-time-not-adding-up/).
- **App totals don't add up to the daily total.** Adding the apps in Most Used rarely matches the day's total exactly. See [Screen Time not adding up](/screen-time-not-adding-up/).
- **Midnight and time zones.** Usage after midnight belongs to the next day, and travel can stretch or shrink a day.

## Weekly totals, per-app averages and weekend comparisons

In **Week**, the headline is a daily average; the weekly total is below the chart. For a complete week, multiply the average by seven if no total is visible. For a partial week, use only the days counted.

For one app or category, open **Most Used**, use **Show Categories** if needed, tap the row and divide its weekly total by days counted. **Pickups** and **Notifications** also show daily averages. If **Devices** is absent, the report already shows only this iPhone.

Screen Time has no weekend filter. Tap each daily bar, add Monday–Friday and divide by five; add Saturday and Sunday and divide by two. Check two or three full weeks with the same device selected. Compare categories too: weekday Productivity and weekend Entertainment can have identical hours. Note holidays and use after midnight.

For population context, [DataReportal](https://datareportal.com/global-digital-overview) reports 34 h 16 min/week of online media worldwide; [Ofcom](https://www.ofcom.org.uk/media-use-and-attitudes/online-habits/from-apps-to-ai-search-how-the-uk-goes-online-in-2025) puts UK adults at about 31 h 30 min/week online; [Sensor Tower](https://sensortower.com/blog/state-of-mobile-2026) implies about 25 h/week in phone apps. Those scopes differ and exclude regular TV; don't add them together.

## Track a trend beyond one percentage

Tap an app in **Most Used** for its daily chart. To keep longer trends, record one row per week with total, daily average, pickups and your top two or three apps. A four-week rolling average smooths one-off spikes. Leave unrecorded weeks blank rather than entering zero, and note changes such as a new job or phone. Fewer pickups can mean fewer short checks even if total hours stay flat.

## “Down” as a service problem

A downward arrow means less use. If you mean Screen Time isn't working, check [Apple System Status](https://www.apple.com/support/systemstatus/) for **Screen Time**, **iCloud Account & Sign In** and **Apple Account**. A reported issue mainly affects syncing and shared settings; local recording and limits keep working. Wait rather than turning **App & Website Activity** off, which deletes history.

If Apple shows no issue, a frozen report points to [Screen Time not updating](/screen-time-not-updating/); different device totals point to [sync problems](/screen-time-not-syncing/). Restart, update, check automatic date and time, and confirm the same Apple Account on every device.

## Is my daily average high?

There's no single answer. Published figures for phone and overall screen time vary widely between surveys, depending on country, age group, which screens are counted, and whether time is measured by software or self-reported. Treat headline numbers with caution and compare yourself with your own previous weeks. More context: [average Screen Time](/average-screen-time/).

## Common questions

### Does the daily average include today?

Yes. In the current week, today counts as one of the days, even though it isn't over yet. That's one reason the average looks low in the morning.

### Why does the average change after the week ends?

Data from another device can sync late through iCloud. When it arrives, the week's total and average update.

## Where Screen Time History helps

Apple's daily average only covers one week at a time, for about four weeks. [Screen Time History](/) is a Mac app that keeps every day from the day you install it and calculates totals and daily averages for any week, month or year, with the change from the previous period, for your Mac and, with Share Across Devices on, your iPhone.

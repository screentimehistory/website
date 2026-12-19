---
title: Battery usage vs Screen Time: why the numbers don't match
description: Settings > Battery measures energy; Screen Time measures time in apps, by day and across devices. Why the numbers differ and which one to trust.
question: Why is my battery screen time different from Screen Time?
updated: 2026-12-02
related: screen-time-not-adding-up, share-across-devices-screen-time, daily-average-screen-time-explained, screen-time-by-app
faq: true
---
**They measure different things.** **Settings > Battery** is about energy: how much charge each app used, including time running in the background and with the screen idle. **Screen Time** is about you: how long each app was on screen and in use, grouped into days and weeks, and possibly combined across your devices. So an app can rank high in Battery and barely appear in Screen Time (a navigation or music app), and the totals rarely line up. For "how long am I on my phone", use Screen Time.

## Where each number lives

### Battery

1. Open **Settings** and tap **Battery**.
2. The **Daily Usage** graph shows your battery level through the day; tap a day to see that day.
3. Tap **View All Battery Usage** to see each app's share of battery use. Apple says this list covers the last eight days ([Check battery usage on your iPhone](https://support.apple.com/102432)).
4. Tap an app to see how its use splits between active use and background or idle time.

On iOS 26 Apple redesigned this screen. Older versions show **Last 24 Hours** and **Last 10 Days** tabs and an Activity chart with **Screen On** and **Screen Off** time; the labels on your phone depend on your iOS version.

### Screen Time

1. Open **Settings > Screen Time** and tap **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**).
2. Choose **Day** or **Week**. Check which device is selected at the top; **All Devices** adds your iPad and Mac if Share Across Devices is on.

## Why they don't match

| Aspect | Battery | Screen Time |
|---|---|---|
| What it measures | Energy used by each app | Time each app was in use on screen |
| Background use | Counted (music, navigation, location, syncing) | Not counted as app time |
| Screen on with no app open | Counted toward screen use | Partly, depending on what's on screen |
| Time period | Rolling days, last ~8 days for the per-app list | Calendar days from midnight, about 4 weeks |
| Devices | This iPhone only | This iPhone, or all devices on your Apple Account |
| Unit | Percent of battery (plus time per app) | Hours and minutes |

### Specific reasons you'll see

- **Background apps.** Spotify playing with the screen off, Maps navigating in your pocket, a fitness app tracking a run: these use battery but little or no Screen Time. See [Spotify screen time](/does-music-count-as-screen-time/) for one example.
- **Different day boundaries.** Battery's views and Screen Time's midnight-to-midnight days don't cover exactly the same hours. If you look at Battery late at night, part of "today" may be yesterday in Screen Time.
- **"All Devices" in Screen Time.** If the report is set to All Devices, it includes your Mac and iPad, which Battery never sees. Switch it to your iPhone to compare like with like. More in [total screen time across all devices](/share-across-devices-screen-time/).
- **Screen idle.** Battery can show time the screen was on but not in active use, or apps working while you aren't touching them. Apple doesn't define every label in detail, and in Apple's community forums users disagree about exactly what "Screen Idle" includes, so don't treat it as precise.
- **Percent vs time.** A game used for 20 minutes can use more battery than a reading app used for two hours. High battery share doesn't mean high usage time.

## Which one to trust

- **For how much you use your phone:** Screen Time. It's designed for exactly that, keeps about four weeks, and breaks it down by app, category, pickups and notifications.
- **For what's draining your battery:** Battery. If an app you rarely open sits near the top, check its background activity and location settings. Apple's guide for this is [If your battery drains too quickly](https://support.apple.com/120745).
- **For a sanity check:** If the two are wildly different for an app you only use in the foreground (say, a social app showing 3 hours in Screen Time but 1% battery), Screen Time may be miscounting. See [Screen Time wrong](/screen-time-not-adding-up/) and [Screen Time not adding up](/screen-time-not-adding-up/).

## Where Screen Time History helps

[Screen Time History](/) works with Apple's Screen Time data, not battery data. It's a Mac app that keeps every day of Screen Time from the day it's installed, including your iPhone when Share Across Devices is on, with iPhone and Mac shown separately. That makes it easy to look at just your iPhone's usage over months, instead of the eight days of Battery or four weeks of Screen Time.

## Common questions

### Why does Battery show more screen time than Screen Time?

Usually because Battery counts screen-on time that isn't app use (Lock Screen, idle screen) and background activity, while Screen Time counts time in apps. Different day boundaries add to the gap.

### Why does Screen Time show more than Battery?

Most often the Screen Time report is set to **All Devices**, adding your iPad or Mac. Switch to the iPhone only.

### Can I see screen-on time per day in Battery?

Depending on your iOS version, tapping a day in Battery shows activity for that day. For a per-day total you can compare over weeks, Screen Time's **Week** view is easier.

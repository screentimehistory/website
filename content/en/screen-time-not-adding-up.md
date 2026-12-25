---
title: Why doesn't my Screen Time add up? App times vs. the total
description: Screen Time's app times rarely add up to the total. Websites are listed next to Safari, two apps can be on screen at once, and some time belongs to no app at all.
question: Why does my Screen Time not add up?
updated: 2026-12-25
related: screen-time-by-app, screen-time-not-showing-apps, average-screen-time, screen-time-not-updating
faq: true
---
**The app list and the total measure slightly different things, so they almost never match exactly.** The total is how long the screen was in use. The app list adds up how long each app was on screen. Several things push the two apart: websites are listed as separate rows next to the browser they ran in, two apps can be on screen at the same time, and time on the Home Screen, Lock Screen or system screens doesn't belong to any app. If you are comparing a single device with a total for all devices, the gap can be hours.

## First, make sure you're comparing the same thing

1. Open **Settings > Screen Time** and tap **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**).
2. Check whether the report shows **all devices** or one device. With Share Across Devices on, the top total may combine your iPhone, iPad and Mac. Tap **Devices** at the top (where offered) and pick one.
3. Choose **Day**, not **Week**, and pick the same day for the total and the app list.
4. Scroll to **Most Used** and tap **Show More** until the list ends. Small apps hide below the first few rows.

On Mac, open **System Settings > Screen Time > App & Website Activity** and set the **Device** pop-up menu to one device before comparing.

## Why the app list adds up to more than the total

### Websites are counted twice in the list

A website you visit in Safari or another browser can show up as its own row (for example *youtube.com*), while the browser's own row also includes that time. Add both and you count the same minutes twice.

### Two apps on screen at once

On iPad (Split View, Slide Over, Stage Manager) and on Mac, several apps are visible together. Each one gets time for being on screen, but the device total appears to count that time only once. Picture in Picture on iPhone can have a similar effect.

### Different devices mixed together

If the list is for all devices but you compare it with one device's total (or the other way round), the numbers can't match.

## Why the app list adds up to less than the total

### Time that belongs to no app

Unlocking, scrolling the Home Screen, reading notifications on the Lock Screen, Control Center, Spotlight and similar system screens all count as screen time. None of it shows up as an app you'd recognize, so the app list falls short of the total.

### Apps below the cut-off

Very short sessions in many small apps can add up to a lot. They only appear after **Show More**.

### Usage that hasn't synced yet

For another device's usage, the total and the app list can update at different moments. Wait a while and check again; see [Screen Time not updating](/screen-time-not-updating/).

## When the total itself looks wrong

In **Day** view, tap the app or website responsible in **Most Used**, then check the hourly chart for use while you were asleep or away.

- **An app stayed on screen.** Video, navigation or a recipe left open can count even when you aren't looking. Check **Settings > Display & Brightness > Auto-Lock** if it is set to **Never**. An app left in front on an awake Mac can also add time.
- **Background audio is the first thing to check.** If one app (often Phone or a music app) shows close to 24 hours on iPhone, the most common cause we see is audio that keeps playing in the background, such as Spotify left running. Stop the audio, close the app, and check the next day's numbers. CarPlay and location-using apps are counted for some people too; Apple doesn't document the exact boundaries. Some people also see lower totals after turning off **Settings > General > Background App Refresh** for apps they don't need refreshed.
- **Usage landed on the wrong day.** Travel or a manually changed clock can shift usage into a neighboring day. Turn on **Settings > General > Date & Time > Set Automatically**.

## Check accuracy, then the reason for a high total

Cross-check the suspicious hours in **Settings > Battery**. Little activity there can point to a Screen Time counting error, though the reports measure different things; see [Battery vs Screen Time](/battery-usage-vs-screen-time/).

A Mac can also add hours while locked or asleep with apps open, according to user reports. See [high Mac Screen Time](/mac-screen-time-too-high/). Phone and FaceTime calls are sometimes undercounted or absent, so a low app number isn't proof of little use.

If the hourly bars look plausible, check whether one app dominates or many short pickups add up. Kids using your phone, reading, video calls and navigation can all explain extra time. Aim the change at the cause: an [app allowance](/app-limits-iphone/) for one app, fewer notifications for frequent checks, or a shorter Auto-Lock for a screen left on. Compare your own weeks rather than a survey average.

## When it's a real bug

Sometimes one row grows without stopping, often a system item such as Settings or "Other", and the total grows with it, even overnight or after an update. Apple Community has many threads like this ([example](https://discussions.apple.com/thread/256311937)). Restart the device and update iOS or macOS. If it keeps happening, a community-suggested last resort is turning **App & Website Activity** off and on, but this deletes the history on that device.

## Common questions

### Do category totals add up to the total?
Not always. An app sits in one category, but websites and system time are handled differently, so the categories don't have to sum to the device total.

### Why does my weekly average not match the days I see?
The daily average is the week's total divided by the days of that week counted so far. A week with a very heavy day or a missing day will look off compared with "normal" days. See [average Screen Time](/average-screen-time/).

## Where Screen Time History helps

[Screen Time History](/) shows the same Apple data in a different shape, with iPhone and Mac side by side instead of merged, per-app time for each day and a daily per-app export. That makes it easier to see which device and which app a number came from. It reads Apple's data as is, so it doesn't correct Apple's counting, and it keeps days from the day you install it.

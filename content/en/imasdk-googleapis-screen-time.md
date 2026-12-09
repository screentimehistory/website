---
title: "imasdk.googleapis.com in Screen Time: what it is and why it shows up"
description: imasdk.googleapis.com and doubleclick.net in Screen Time are Google ad domains loaded inside apps and games. Not a hack. How to find the app behind them.
question: What is imasdk.googleapis.com on my Screen Time?
updated: 2026-12-09
related: screen-time-website-history, safari-screen-time, screen-time-not-showing-apps, is-screen-time-accurate, delete-screen-time-one-app, why-is-my-screen-time-so-high
faq: true
---
**imasdk.googleapis.com is a Google domain that apps use to load video ads, so it appears in Screen Time when an app or game shows you an ad through a built-in web view.** "IMA SDK" stands for Google's Interactive Media Ads software kit, which many free apps and games use to play ads. Screen Time sees the ad loading as a website and lists the domain next to your apps. It doesn't mean your phone was hacked or that you opened that site yourself. Other ad and security domains, such as googleads.g.doubleclick.net, adx.doubleclick.net and recaptcha.net, show up the same way.

## Why an ad domain gets its own Screen Time row

Screen Time lists websites by domain, and it counts web content that an app opens inside itself, not only pages you open in Safari. When a game shows a 30-second video ad, the ad usually loads from Google's ad servers inside the game. Screen Time can record that time under the ad domain instead of, or as well as, under the game.

Common domains people ask about:

| Domain in Screen Time | What it usually is |
|---|---|
| imasdk.googleapis.com | Google's video ad kit, used by apps and games |
| googleads.g.doubleclick.net | Google ad serving |
| adx.doubleclick.net | Google's ad exchange |
| recaptcha.net | Google's "I'm not a robot" check, loaded by apps and sites at login |

Apple and Google don't document how these rows are counted. What follows is based on user reports in Apple Community and our reading of how the report works.

## Why it can show a lot of time

People often see one of these domains with an hour or more, sometimes while they say the phone was down. Reported reasons:

- **Rewarded ads.** Games that give coins or lives for watching an ad can add up to long ad time over a day.
- **An ad left open.** An ad screen that stays open when you put the phone down keeps counting until the screen locks.
- **Counting glitches.** Some users report ad domains logging time while the screen was off. If the hourly chart shows use while you were asleep, treat it as a counting problem, like the ones on [is Screen Time accurate?](/is-screen-time-accurate/)

## How to find the app behind it

1. Open **Settings > Screen Time** and tap **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**).
2. Choose **Day** and pick a day when the domain appears.
3. Tap the domain in **Most Used** to see the hours it was used.
4. Compare those hours with the apps used at the same time. The game or free app you had open then is almost always the source.
5. If you want to confirm, avoid that app for a day and check whether the domain disappears.

## Can you remove it or stop it?

You can't delete one website row from Screen Time; the only way to clear the report is to reset all of it (see [delete Screen Time for one app](/delete-screen-time-one-app/)). To stop new entries, the practical options are:

- Use the app less, or switch to an ad-free version if the developer offers one.
- If the game works offline, play it in Airplane Mode. Most ads can't load without a connection.
- Set a limit for the app itself rather than the domain; ad time inside the app then stops with it.

Blocking the domain in Screen Time's website restrictions isn't a reliable fix. Apps may fail to load, and the time was spent in the app anyway.

## Is it a sign of malware or tracking?

On its own, no. These are ordinary Google services that many apps load. If you're worried about account access, check **Settings > [your name]** for devices you don't recognise, and make sure your Apple Account password is strong and two-factor authentication is on. A Google domain in Screen Time isn't evidence that someone else is using your phone.

## Common questions

### Why does googleads.g.doubleclick.net show up in Screen Time?

For the same reason: an app loaded a Google ad inside a web view. Screen Time logs the domain like a website. The app you were using at that hour is the source.

### Does ad time count toward my total Screen Time?

Yes, if the screen was on. Time spent watching an ad is screen time. It may be listed under the domain, the app, or both, which is one reason [app times don't add up](/screen-time-not-adding-up/) to the total.

### Does it appear on a child's iPhone too?

Yes. Parents often spot it in a child's report. It usually points to free games with video ads, not to the child browsing Google.

### Will it disappear on its own?

Yes, with the rest of Apple's report. Screen Time keeps about four weeks of history, so old rows age out once the app stops loading ads.

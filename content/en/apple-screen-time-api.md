---
title: "Apple's Screen Time API explained: what apps can and can't do"
description: Apple's Screen Time API (Family Controls, Managed Settings, Device Activity) lets apps block apps and show usage on iPhone, but not read or export your raw Screen Time history. What it allows, what it doesn't, and why.
question: What is Apple's Screen Time API?
updated: 2026-12-10
related: export-screen-time-data-iphone, screen-time-database-biome, knowledgec-db-screen-time, is-full-disk-access-safe-mac, best-screen-time-app-iphone, screen-time-privacy-who-can-see
faq: true
---
**Apple's Screen Time API is a set of iOS frameworks, Family Controls, Managed Settings and Device Activity, that lets approved third-party apps block or limit apps and show usage reports on iPhone and iPad.** It was introduced with iOS 15 for parental-control apps, and iOS 16 added "individual" authorization so people can use these apps on their own device. What it does not do is hand your usage numbers to the app: report data stays inside a sandboxed extension that can't send it anywhere, so no iPhone app can export your Screen Time history through it.

## The three frameworks

| Framework | What it does |
|---|---|
| **Family Controls** | Asks for permission (a parent for a child's device, or you for your own) and provides the app picker. Without this authorization nothing else works. |
| **Managed Settings** | Applies restrictions: shield (block) chosen apps, categories or websites, block app deletion, and so on. |
| **Device Activity** | Runs code when a schedule starts or ends, or when usage passes a threshold, so an app can apply or lift blocks. Its report extension draws usage charts. |

Apps that use them need a special Family Controls entitlement from Apple before they can be distributed.

## What apps can and can't see

- **Usage reports are shown, not shared.** A Device Activity report extension can display your time per app inside the app's interface. Apple's [DeviceActivityReport documentation](https://developer.apple.com/documentation/deviceactivity/deviceactivityreport) says the extension runs in a sandbox that prevents it from making network requests or moving sensitive content outside the extension, and developers on Apple's forums report that writes to shared storage from the extension are blocked too.
- **Apps are tokens, not names.** When you pick apps to block, the developer receives opaque tokens rather than a readable list of your apps.
- **No history download.** There's no call that returns your past days of Screen Time as numbers, and no web API from Apple for Screen Time data.
- **Same four-week window.** Reports draw on the same data as Apple's Screen Time, so they can't show further back than the device keeps (about four weeks).

That's why most iPhone screen time apps either block apps (via Managed Settings) or show charts inside their own screens, but can't give you a CSV of your usage.

## Why Apple built it this way

Screen Time data reveals a lot: which apps you use, when you sleep, which sites you visit. Keeping it in a sealed extension means an app can help you limit use without learning your habits. The trade-off is that you can't easily take your own data with you. Apple's own Settings app offers no export either; see [export Screen Time data from iPhone](/export-screen-time-data-iphone/).

## What about the Mac?

On a Mac, the usage report you see in **System Settings > Screen Time > App & Website Activity** is stored in a local database on the Mac. macOS protects that location, so an app can read it only after you grant **Full Disk Access** in **System Settings > Privacy & Security**. That's a user permission, not part of the Screen Time API. Details: [the Screen Time database](/screen-time-database-biome/) and [is Full Disk Access safe?](/is-full-disk-access-safe-mac/)

## Common questions

### Can a website or Shortcut read my Screen Time?

No. Shortcuts has no action that returns Screen Time totals, and websites have no access. Workarounds are covered on [Screen Time and Shortcuts](/screen-time-shortcuts-automation/).

### Do Screen Time API apps send my data to their servers?

They can't send the report data from the sandboxed extension. They may still collect other things you give them, such as an account or your settings, so read each app's privacy label.

### Is the API available on Android?

No, it's Apple-only. Android has its own usage-stats permission, which works differently; see [screen time on Android](/screen-time-android/).

## Where Screen Time History helps

Because iPhone apps can't export Screen Time, [Screen Time History](/) works on the Mac instead. It's a FREE Mac app (macOS 14 or later) that, with Full Disk Access, reads the Screen Time data your Mac stores, including your iPhone's when Share Across Devices is on, saves every day from install onward, and lets you export daily per-app totals. No account and no analytics; the history is backed up to your own iCloud.

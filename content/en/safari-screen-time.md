---
title: Safari screen time: see time per website on iPhone and Mac
description: Screen Time shows Safari as one app and each site you visit by domain. How to see which websites take your time, limit a single site, and why the totals differ.
question: How do I see how much time I spend on each website in Safari?
updated: 2026-12-19
related: screen-time-website-history, screen-time-by-app, screen-time-not-showing-apps
schema: howto
---
**Screen Time records Safari twice: once as the Safari app, and once per website you visited, listed by domain.** On iPhone, open **Settings** > **Screen Time** > **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**) and scroll **Most Used**: sites like `youtube.com` or `nytimes.com` appear alongside apps. On Mac, open **System Settings** > **Screen Time** > **App & Website Activity** and click **Websites** for a site-only list.

## See time per website on iPhone or iPad

1. Open **Settings** > **Screen Time**.
2. Tap **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**).
3. Choose **Day** or **Week**.
4. Scroll to **Most Used**. Websites appear by domain among the apps. Tap **Show More** for the long tail.
5. Tap a website to see its daily bars and the category it counts under.

If you want only the Safari total, tap **Safari** in the same list. The Safari line is all browsing in Safari together, which is why it's often near the top even when no single website is.

## See time per website on Mac

1. Choose **Apple menu > System Settings**, then **Screen Time**.
2. Click **App & Website Activity**.
3. Click **Websites** at the top of the list (next to **Apps** and **Categories**).
4. Use the arrows to choose a day or week, and the **Device** pop-up menu for **This Mac**, another device or **All Devices**.

The Mac's Websites view is the clearest way to see your browsing as a ranked list. Hover over a site to add a limit straight from the row. Apple's own guide: [View App & Website Activity on Mac](https://support.apple.com/guide/mac-help/view-app-website-activity-settings-screen-mchle37ec855/mac).

## What counts as a website

- **Domains, not pages.** All of `wikipedia.org` is one line. You won't see page titles or URLs.
- **Subdomains** such as `mail.google.com` and `docs.google.com` can appear as separate lines.
- **Web apps added to the Dock or Home Screen** are counted as websites or as their own small apps, depending on the OS version.
- **Pages opened inside other apps.** A link opened in Instagram's or Mail's in-app viewer usually counts toward that app, not Safari.

For what this list can and can't tell you as a browsing record, see [Screen Time website history](/screen-time-website-history/).

## Limit a website in Safari

### A daily time for one site

1. **Settings** > **Screen Time** > **Time Allowances** (on iOS 26 and earlier: **App Limits**). On Mac: **System Settings** > **Screen Time** > **Time Allowances** (on macOS 26 and earlier: **App Limits**).
2. Add a limit and open **Websites**. Pick a site you've visited, or add a domain.
3. Set a daily time.

When time is up, Safari shows a limit page for that site; other sites keep working.

### Block sites entirely (for children)

Under **Content & Privacy Restrictions** > **App Store, Media, Web & Games** > **Web Content**, choose **Limit Adult Websites** or **Allowed Websites Only** (wording varies slightly by version). For a child in Family Sharing, set this from your own device with a Screen Time passcode. In iOS 27 and macOS 27, Apple also adds **Ask to Browse**, which lets a child request a site for you to approve ([Apple Support](https://support.apple.com/127512)).

## Why Safari time and website times don't add up

- **New tabs, start page and search** count as Safari but not as any website.
- **Very short visits** may not show up as their own line, but still add to Safari.
- **Private Browsing** may not be listed per site in a consistent way.
- **Other browsers** appear as apps, and on a Mac their site-level time may not show at all.

## If you browse in Chrome

| Device | What Screen Time can show |
|---|---|
| iPhone or iPad | **Chrome** under **Most Used**, plus some website domains. Website limits apply in Chrome too, though site reporting can be less complete than Safari. |
| Mac | **Google Chrome** under **Apps** for total browser time; **Websites** may omit Chrome sites or show only some. |

On Mac, check both lists in **System Settings > Screen Time > App & Website Activity**. Multiple Chrome profiles count as one app. A web app installed through **Install page as app** can have its own row.

Chrome's **History** (Cmd-Y on Mac) lists pages and visit times, not duration. Chrome has no built-in daily time dashboard for adults. Extensions can log sites, but inspect their permissions because they see browsing activity.

Mac website limits and filters are reported to work fully mainly in Safari. To limit Chrome, limit the Chrome app through **Time Allowances** (formerly **App Limits**), or use Safari for the sites you want limited. For a child's Mac, use supported browsers with the web restrictions; **Ask to Browse** works in Safari and other supported browsers ([Apple](https://support.apple.com/127512)).

A history app can preserve only what Apple recorded. If Chrome's per-site time is absent, Screen Time History can't supply it.

## Website time over months

Screen Time keeps roughly four weeks of the Websites list. If you're trying to see whether a news site or forum takes less of your time this quarter than last, you'll need to save it. [Screen Time History](/) is a Mac app that keeps every day of Apple's Screen Time data from installation, websites included, for your Mac and your iPhone via Share Across Devices, with per-day export. It doesn't block sites and can't recover days Apple already deleted.


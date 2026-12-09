---
title: Does private browsing show up on Screen Time?
description: Private Browsing time still counts toward Safari in Screen Time, and some users see private sites listed. Why Private Browsing vanishes with a website limit.
question: Does private browsing show up on Screen Time?
updated: 2026-12-09
related: screen-time-website-history, safari-screen-time, clear-safari-history-screen-time, content-privacy-restrictions-iphone, screen-time-privacy-who-can-see
faq: true
---
**Yes, at least partly: time in Safari's Private Browsing still counts toward Safari in Screen Time, and users report that private sites can show up in the website list too.** Private Browsing keeps pages out of Safari's History and closes them when you're done, but Screen Time is a separate record of how long you used each app and site. Apple doesn't document how Screen Time treats private tabs, and reports differ by iOS version, so don't assume private sites are hidden. Separately, if Private Browsing is missing in Safari, a Screen Time website restriction is the usual reason.

## What Screen Time records from private tabs

- **Safari's app time:** private tabs count toward Safari's total, like any other use of the app.
- **Per-site rows:** some users and an Apple Community moderator say private sites can appear by domain, depending on the site ([thread](https://discussions.apple.com/thread/252356398)); others report private sites missing. Check your own report after a private session rather than relying on either.
- **The day's total:** always includes the time.

Apple's own guide says Private Browsing keeps visited pages out of Safari **History** and out of tabs on your other devices ([Apple](https://support.apple.com/guide/iphone/browse-the-web-privately-iphb01fc3c85/ios)). That describes Safari, not Screen Time.

## Why Private Browsing is missing or greyed out

When Screen Time limits websites, Safari turns off Private Browsing and blocks clearing history. This happens with **Limit Adult Websites** or **Approved Websites Only**:

- **iOS 26 and earlier:** **Settings > Screen Time > Content & Privacy Restrictions > App Store, Media, Web & Games > Web Content**.
- **iOS 27, child's device:** on the parent's iPhone, **Settings > Family**, tap the child, then **Apps & Websites > Restrictions > Filtering**.

To get Private Browsing back on your own iPhone:

1. Open the web content setting above.
2. Choose **Unrestricted** and enter the Screen Time passcode if asked.
3. Close Safari from the app switcher and reopen it. **Private** should be back in the tab view.

On a child's iPhone in Family Sharing, only the parent can change this. Some users report Private Browsing still available with a limit on; restarting Safari usually applies the setting.

## Website limits and private tabs

Users have reported that a time limit set for one website didn't stop that site in a private tab ([thread](https://discussions.apple.com/thread/254581130)). Apple hasn't confirmed this, and it may differ by version. If you want a site limit to stick, the website filter that disables Private Browsing is the more reliable route.

## Other browsers

Chrome's Incognito and Firefox's private mode count toward that browser app in Screen Time. Whether individual sites appear varies, and on Mac site-level time from other browsers may not show at all. See [Chrome screen time](/chrome-screen-time/).

## Common questions

### Can someone see my private browsing in Screen Time?

Anyone who can open your Screen Time report sees Safari's time, and possibly site names. With Family Sharing, a parent sees a child's report. See [who can see your Screen Time](/screen-time-privacy-who-can-see/).

### Does clearing Safari history remove private sites from Screen Time?

No. Screen Time's website list is separate from Safari history. Clearing one doesn't clear the other; see [clear Safari history with Screen Time on](/clear-safari-history-screen-time/).

### Why can't I turn on Private Browsing?

A website restriction in Screen Time, or a school or work profile in **Settings > General > VPN & Device Management**. Remove the restriction, or ask the organisation that manages the device.

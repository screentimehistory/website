---
title: Can't clear Safari history because of Screen Time? How to fix it on iPhone
description: Clear History is greyed out in Safari while a Screen Time website limit is on. Set web content to Unrestricted, clear history, then turn the limit back on.
question: How do I clear Safari history when Screen Time won't let me?
updated: 2026-12-09
related: clear-screen-time-ipad, delete-screen-time-history, content-privacy-restrictions-iphone, screen-time-website-history, private-browsing-screen-time, safari-screen-time
schema: howto
faq: true
---
**Safari's Clear History button is greyed out whenever a Screen Time website restriction is on, so remove the restriction, clear the history, then put it back.** Apple ties the two together on purpose: while adult websites are limited or only approved sites are allowed, Safari won't let you erase its history or open Private Browsing. Changing the restriction needs the Screen Time passcode if one is set, and on a child's iPhone in Family Sharing only the parent can do it.

## Clear Safari history on your own iPhone

1. Open **Settings > Screen Time > Content & Privacy Restrictions**.
2. Open the website setting. On iOS 26 and earlier it's **App Store, Media, Web & Games > Web Content** (on older versions: **Content Restrictions > Web Content**). On iOS 27, look for the web or websites filter in the same section; names vary slightly by version.
3. Choose **Unrestricted** (or **Unrestricted Access**). Enter the Screen Time passcode if asked.
4. Go to **Settings > Apps > Safari** (on iOS 17 and earlier: **Settings > Safari**) and tap **Clear History and Website Data**.
5. Return to the website setting and choose **Limit Adult Websites** again if you still want the filter.

Turning off **Content & Privacy Restrictions** completely has the same effect, but it also lifts every other restriction, so changing only the website setting is tidier.

## On a child's iPhone

The child can't change it. The parent changes the website filter for that child, clears history on the child's device (or lets the child do it), then restores the filter:

- **iOS 27:** on the parent's iPhone, **Settings > Family**, tap the child, then **Apps & Websites > Restrictions > Filtering** ([details](/content-privacy-restrictions-iphone/)).
- **iOS 26 and earlier:** **Settings > Screen Time**, tap the child's name under **Family**, then **Content & Privacy Restrictions > App Store, Media, Web & Games > Web Content**.

## Clearing Safari history doesn't clear Screen Time

These are two separate records:

- **Safari history** is the list of pages you visited. Clear History removes it.
- **Screen Time's website list** is how many minutes you spent on each site domain. It stays after you clear Safari, for about four weeks.

To remove the Screen Time side as well, you'd have to turn **App & Website Activity** off and on, which deletes all Screen Time history on that device. See [delete Screen Time history](/delete-screen-time-history/) and [Screen Time website history](/screen-time-website-history/).

## Still greyed out?

- **Restriction set on another device.** With Share Across Devices on, settings sync across your devices. Change the filter on the device where you set it, or on all of them.
- **Managed iPhone.** A school or work profile in **Settings > General > VPN & Device Management** can block clearing history; only the organisation can change that.
- **Website set to Approved Websites Only.** Change it to Unrestricted, not just to Limit Adult Websites.
- **Settings not refreshed.** Close Settings and Safari from the app switcher, then try again.

## Common questions

### Why can't I clear my search history with Screen Time on?

Because limiting websites is meant to keep a record a parent can check. If deleting history were allowed, the filter would be easy to hide. Apple disables Clear History and Private Browsing while a website limit is on.

### Can I clear history for one site only?

In Safari, yes: open **History** in Safari, swipe left on an entry and tap **Delete**. With a restriction on, this may also be blocked; remove the restriction first. Screen Time's per-site minutes can't be removed for one site.

### Does Chrome have the same problem?

The greyed-out button is a Safari setting. Chrome keeps its own history, and user reports differ on how website filters affect Chrome, so check Chrome's own settings. Time spent in Chrome still counts toward the Chrome app in Screen Time.

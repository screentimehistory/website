---
title: "How to set App Limits on iPhone (Time Allowances in iOS 27)"
description: Set daily app limits on iPhone with Time Allowances (iOS 27) or App Limits (iOS 26 and earlier), make them stick with a passcode, and check they worked.
question: How do I set app limits on my iPhone?
updated: 2026-12-19
related: forgot-screen-time-passcode, screen-time-ipad, screen-time-by-app
schema: howto
---
**On iOS 27, go to Settings > Screen Time > Time Allowances and set a daily allowance. On iOS 26 and earlier, go to Settings > Screen Time > App Limits > Add Limit, pick apps or categories, and set a time.** iOS 27 uses categories with a shared daily total. Either way, limits can be ignored unless a Screen Time passcode is set.

## Before you start

Turn on **App & Website Activity** in **Settings > Screen Time**. Open **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**) > **Week** and identify the apps taking your time. See [Screen Time by app](/screen-time-by-app/).

With **Share Across Devices** on, limits cover your iPad and Mac too, using the same Apple Account. On iOS 27 this switch is in **Screen Time > Manage Screen Time**.

## Set Time Allowances on iOS 27

Follow Apple's [iPhone User Guide](https://support.apple.com/guide/iphone/set-schedules-and-time-allowances-iphb0c7313c9/27/ios/27):

1. Open **Settings > Screen Time > Time Allowances**.
2. Set the overall allowance with the slider or minus and plus buttons.
3. Tap a category, such as **Social Media**, and set its allowance.
4. To add a category, tap **Manage Categories**, the add button, then choose one.
5. Optional: turn on **Match Screen Time Schedule** to apply allowances only during scheduled windows.

Apps stop at whichever runs out first: their category allowance or the overall total. To limit one app, put it in its own category; Apple allows category membership changes ([child safety guide](https://support.apple.com/guide/child-safety/ewy1p5l69ury/web)).

## Set App Limits on iOS 26 and earlier

Follow Apple's [iOS 26 guide](https://support.apple.com/guide/iphone/iphb0c7313c9/ios/26):

1. Open **Settings > Screen Time > App Limits > Add Limit**.
2. Choose categories, or tap a category and select individual apps.
3. Tap **Next**, set the time, and use **Customize Days** for different daily amounts.
4. Tap **Done**. With a Screen Time passcode, turn on **Block at End of Limit**.

For one cap covering the whole phone, select **All Apps & Categories**. On iOS 27, use the overall allowance instead. Start about 30–60 minutes below your current daily average. For restrictions at particular hours, use **Screen Time Schedule** (previously **Downtime**); a daily cap alone doesn't specify hours.

## Change, pause or remove a limit

| Version | Where to change it |
|---|---|
| iOS 27 | Open **Time Allowances** and adjust the category or overall slider. Remove a category through **Manage Categories** to stop limiting it. |
| iOS 26 and earlier | Open **App Limits**, tap the limit, and change the time or **Customize Days**. Turn its switch off to pause, or tap **Delete Limit**. Turn off **App Limits** at the top to pause all limits. |

If both a category and overall allowance apply, raise both as needed ([Apple](https://support.apple.com/guide/iphone/iphb0c7313c9/ios/27)). Deleting a limit preserves usage history; keep **App & Website Activity** on.

For a one-off extension, the limit screen offers **Ignore Limit** or **One More Minute** without a passcode. With one, use **Ask For More Time > Enter Screen Time Passcode**, then choose 15 minutes, an hour or all day. The daily limit resumes at midnight.

## Make the limit actually stop you

- Set a passcode in **Screen Time > Passcode & Management** on iOS 27; on older iOS, find the passcode option in **Screen Time**. Turn on recovery with your Apple Account. See [forgot Screen Time passcode](/forgot-screen-time-passcode/).
- Remove apps you intend to limit from **Always Allowed**.
- Check browser access too. Limiting an app can leave its website usable in Safari.

## Limits for a child's iPhone

Parents use their own device: **Settings > Family >** child's name **> Screen Time**. On iOS 26 and earlier, find the child's name under **Settings > Screen Time > Family**. Approve **Ask For More Time** requests by notification or Messages for 15 minutes, an hour or all day.

Every family device needs iOS 27, iPadOS 27 or macOS 27 for the new features. Older devices may retain older controls ([Apple requirements](https://support.apple.com/guide/child-safety/k6zl0kw9zbgr/web), [9to5Mac](https://9to5mac.com/2026/06/10/apple-is-giving-screen-time-and-parental-controls-a-long-overdue-upgrade-in-ios-27/)); check those settings separately.

For a child, **Apps & Websites > Block App** blocks one app. That section also controls sites, and **Ask to Browse** requests approval for new ones ([Apple](https://support.apple.com/105121)). Parents are notified when the passcode is used; change it if someone else knows it, and check previously approved extra time ([Apple](https://support.apple.com/126533)). See [a child's Screen Time history](/see-child-screen-time-history/).

## When limits end early or fail to block

| Symptom | What to check |
|---|---|
| Ends before the phone used its allowance | Choose **All Devices**, then each device in the report. iPad or Mac time shares the allowance. |
| One app stops unexpectedly | Check other apps and websites in its category, the overall cap, and today's earlier hourly bars. |
| Wrong reset time or weekends only | Check **Customize Days** and **Settings > General > Date & Time > Set Automatically**. |
| App still opens | Check category membership, passcode, **Block at End of Limit** on older iOS, and **Always Allowed**. |
| Schedule does nothing | Check **Screen Time Schedule > Schedule**, its days and windows, and **Match Screen Time Schedule**. |
| Settings unavailable | Ask the parent or work/school administrator managing the device. |

For an iPhone-only limit, turn off **Share Across Devices** on other devices; they also disappear from the phone's report. Alternatively, raise the shared allowance.

For apparent bugs, restart and update all devices, toggle sharing, then recreate the limit ([user reports](https://discussions.apple.com/thread/256226313)). Apple has acknowledged parental-control bugs in past releases ([TechRadar](https://www.techradar.com/phones/ios/apple-admits-bug-is-breaking-screen-time-parental-controls-on-ios-devices-but-a-fix-is-coming)).

## Check that the limit worked

Write down the starting usage now: Apple keeps about four weeks. After two weeks, compare the app's **Week** totals. If little changed, check ignored limits, other devices and website use.

## Where Screen Time History helps

[Screen Time History](/) doesn't set or enforce limits. It saves each day from installation on Mac, including iPhone through Share Across Devices, so you can compare per-app usage over months after changing a limit.

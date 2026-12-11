---
title: "AuthKitUIService in Screen Time: what it is and why it shows hours"
description: AuthKitUIService is an iPhone system process tied to Apple Account sign-in screens, not an app you installed. Why it appears in Screen Time, sometimes for hours, and what to do.
question: What is AuthKitUIService on my iPhone Screen Time?
updated: 2026-12-11
related: user-authentication-screen-time, screen-time-24-hours, is-screen-time-accurate, why-is-my-screen-time-so-high, screen-time-not-adding-up, imasdk-googleapis-screen-time
faq: true
---
**AuthKitUIService is a part of iOS, not an app someone installed. The name points to Apple's sign-in system: it draws the screens where you confirm your Apple Account, such as password prompts and sign-in sheets.** Apple doesn't document why it appears in Screen Time, but many iPhone owners have reported it there since iOS 18, sometimes with minutes, sometimes with hours ([Apple Community](https://discussions.apple.com/thread/255827083)). A few minutes is normal. Hours usually mean Screen Time is counting the wrong thing, and an iOS update or restart is the usual fix.

## Where you'll see it

It shows up in the app list of your Screen Time report, usually with a blank or generic icon:

- **iOS 27:** Settings > Screen Time > **Daily Average**, then scroll to the app list.
- **iOS 26 and earlier:** Settings > Screen Time > **See All App & Website Activity**.

You may also see related system entries with similar names, such as **Authentication Services UI** or **FamilyControlsAuthenticationUI**. They are system screens too, not hidden apps.

## What the related entries probably are

| Entry | What it likely covers |
|---|---|
| AuthKitUIService | Apple Account sign-in and password sheets |
| Authentication Services UI | Sign-in sheets apps open through iOS, such as Sign in with Apple or passkeys |
| FamilyControlsAuthenticationUI | The permission prompt when you allow an app to use Screen Time controls. A developer reports it appearing on individual accounts after granting that permission to an app ([Apple Developer Forums](https://developer.apple.com/forums/thread/719587)) |
| User Authentication | Face ID, Touch ID and passcode screens; see [User Authentication in Screen Time](/user-authentication-screen-time/) |

Apple hasn't published a list, so treat this table as a best reading of the names and of user reports, not official definitions.

## Why it can show hours

Users report a few patterns:

- **It mirrors another app.** One user noticed the AuthKitUIService time matched the time of another app almost exactly ([Apple Community](https://discussions.apple.com/thread/256039077)). That suggests the time is being credited to the wrong entry, not that a sign-in screen was open for hours.
- **A stuck prompt.** A sign-in sheet that stayed open in the background, for example an Apple Account password request you dismissed, can keep logging time.
- **A bug in a specific iOS version.** An Apple Community reply called it a likely bug and suggested updating iOS ([Apple Community](https://discussions.apple.com/thread/255827083)). Some users also see it in Battery with high usage ([Apple Community](https://discussions.apple.com/thread/256059429)).

## What to do

1. **Update iOS** in Settings > General > Software Update.
2. **Restart the iPhone.**
3. **Clear pending sign-in requests.** Open Settings and tap your name; if it asks for your Apple Account password, enter it. Check Settings for any "Update Apple Account Settings" banner.
4. **Compare with the other apps.** If AuthKitUIService has the same time as another app, the real time probably belongs to that app.
5. **If it's still hours after an update,** users report that turning **Share Across Devices** off and on again helped. It didn't stick for everyone.

You can't hide or delete the entry by itself. Screen Time has no per-app delete; see [delete one app from Screen Time](/delete-screen-time-one-app/).

## Is it a virus or someone logging in?

No sign of that. It's a built-in process name, and seeing it doesn't mean anyone else is signing into your account. If you're worried, check the devices listed under Settings > your name, and change your Apple Account password if you see one you don't recognise.

## Common questions

### Does AuthKitUIService count toward my total Screen Time?

Yes, it adds to the day's total like any other entry. If it shows hours, your total is inflated by the same amount. See [why Screen Time doesn't add up](/screen-time-not-adding-up/).

### Why does it appear on my Mac too?

With Share Across Devices on, entries from one device appear in the combined report. Switch the device filter to one device to see where it came from.

### Will Apple fix it?

Apple hasn't commented publicly. Reports drop off after some updates and come back after others.

## Where Screen Time History helps

If a system entry keeps inflating some days, it helps to see which days were affected over months, not just the last few weeks. [Screen Time History](/) is a FREE Mac app that saves each day of Screen Time from your Mac, and your iPhone with Share Across Devices on, from the day you install it, with per-app totals you can export. It can't correct Apple's numbers or recover days from before it was installed.

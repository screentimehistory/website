---
title: How to turn off Screen Time on Mac (but keep it on iPhone)
description: Turn off Screen Time on a Mac in System Settings > Screen Time > App & Website Activity. How to turn it off on the Mac only, stop iPhone usage showing up on the Mac, and what gets deleted.
question: How do I turn off Screen Time on my Mac?
updated: 2026-12-02
related: turn-off-screen-time, change-screen-time-settings-mac, screen-time-not-syncing, where-is-screen-time-on-mac, screen-time-reset, iphone-vs-mac-screen-time
schema: howto
---
**On a Mac, choose Apple menu > System Settings > Screen Time, click App & Website Activity, and turn it off.** That stops Screen Time on this Mac, switches off its schedule and limits, and clears the usage history stored on the Mac. If you only want the Mac out of your iPhone's reports (or your iPhone out of the Mac's), you don't need to turn Screen Time off at all: turn off **Share Across Devices** on the Mac instead.

## Pick what you actually want

| You want to… | Do this |
|---|---|
| Stop all Screen Time tracking and limits on the Mac | Turn off **App & Website Activity** on the Mac |
| Keep Screen Time on iPhone, but not on the Mac | Turn off **Share Across Devices** on the Mac first, then turn off App & Website Activity on the Mac |
| Stop iPhone time appearing in the Mac's report (and Mac time in the iPhone's) | Turn off **Share Across Devices** on the Mac; leave Screen Time on |
| Stop being blocked, but keep the report | Turn off **Screen Time Schedule** or **Time Allowances** (on macOS 26 and earlier: **Downtime** or **App Limits**) only |

## Turn off Screen Time on the Mac

1. Click the **Apple menu** and choose **System Settings**.
2. Click **Screen Time** in the sidebar. Can't find it? See [where Screen Time is on Mac](/where-is-screen-time-on-mac/).
3. If you're a parent, choose the right person from the **Family Member** pop-up menu first.
4. Click **App & Website Activity** and click **Turn Off App & Website Activity** (on macOS 27 it may sit under **Manage Screen Time**, matching the iPhone).
5. Enter the Screen Time passcode if asked.

The Mac stops recording usage, and the Screen Time Schedule, Time Allowances and Always Allowed settings on it stop applying. Its usage history is cleared, so screenshot or [export the Mac data](/export-screen-time-data-mac/) first if you want to keep it.

## Turn off Screen Time on Mac but not on iPhone

Screen Time settings and reports can sync through your Apple Account. To change the Mac without touching the iPhone:

1. On the Mac, open **System Settings > Screen Time** and turn off **Share Across Devices**. Apple describes this option as including time from your other devices signed in with the same Apple Account, and it has to be set on each device ([Apple: change Screen Time settings on Mac](https://support.apple.com/guide/mac-help/change-screen-time-settings-on-mac-mchlca5139d2/mac)).
2. Wait a minute, then turn off **App & Website Activity** on the Mac as above.
3. On the iPhone, open **Settings > Screen Time** and check it's still on. Tap **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**) to confirm the report is still running.

Doing it in this order makes it less likely the "off" setting travels to your other devices. If the iPhone did switch off, turn **App & Website Activity** back on there; its report starts again from that point.

## Only want the Mac out of the iPhone's numbers?

A common reason people search for this is that the iPhone report suddenly includes hours of laptop work. You can keep Screen Time on both devices and separate them:

- **Filter the report.** In Screen Time on either device, use the device menu (on Mac, the pop-up at the top of App & Website Activity; on iPhone, **Devices**) and pick one device.
- **Stop sharing.** Turn off **Share Across Devices** on the Mac. The Mac then keeps its own report and the iPhone keeps its own.

More on how the two reports differ: [iPhone vs Mac Screen Time](/iphone-vs-mac-screen-time/).

## Troubleshooting

- **Limits still apply after turning sharing off.** Some users report that Screen Time Schedule or Time Allowances keep syncing for a while after Share Across Devices is off on one device. Turn it off on both devices, then restart both.
- **It asks for a passcode you don't know.** On your own Mac, reset it with your Apple Account; see [forgot Screen Time passcode](/forgot-screen-time-passcode/). On a child's account in Family Sharing, the parent changes the settings; this page doesn't cover getting around parental controls.
- **The option is greyed out.** You may be signed in to a managed or child account, or a configuration profile from school or work controls Screen Time.
- **The Mac turned back on.** If Share Across Devices is still on on another device, settings can sync back. Check every device signed in to the same Apple Account.

## Common questions

### Does turning off Screen Time on Mac turn it off on iPhone?

It can, if Share Across Devices is on, because settings are shared. Turn sharing off on the Mac first, then turn Screen Time off there.

### Will I lose my Mac Screen Time history?

Yes, the history on that Mac is cleared, and turning it back on starts from zero. Save anything you want first. Apple only keeps about four weeks anyway; see [how far back Screen Time goes](/see-screen-time-from-months-ago/).

### Does Screen Time slow down my Mac?

Not in any noticeable way. Turning it off won't make a meaningful difference to speed or battery.

## Where Screen Time History helps

[Screen Time History](/) reads the Mac's Screen Time data, so it needs App & Website Activity left on. If your goal is to get rid of limits or notifications rather than the record, keep the report on, turn off only the limits, and the app keeps every day from the day it's installed (iPhone too, when Share Across Devices is on).

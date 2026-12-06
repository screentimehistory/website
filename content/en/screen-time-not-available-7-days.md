---
title: "Screen Time has not been available for 7 days": what it means
description: The parent's device hasn't received any Screen Time data from the child's iPhone for a week. Check that it's online, signed in to iCloud and updated, then reconnect it.
question: Why does it say Screen Time has not been available for 7 days?
updated: 2026-12-02
related: screen-time-not-syncing, screen-time-not-updating, screen-time-not-working, ipad-screen-time-not-working
schema: howto
---
**The message means the device you're viewing from hasn't received Screen Time data from the other device for about a week.** It appears most often on a parent's iPhone, for a child's device in Family Sharing. Apple's own wording asks you to make sure the other device is connected to the internet and signed in to iCloud with its Apple Account. Usually the child's device is fine and still records usage locally, but the data isn't reaching iCloud. In some cases the sync has broken after a device change or an update.

## What the message tells you

The full text usually reads something like: *"Screen Time for iPhone has not been available for 7 days. Make sure iPhone is connected to the internet and signed in to iCloud with [Apple Account]."* (Apple Community threads quote it this way, for example [this one](https://discussions.apple.com/thread/255020477).)

It is a sync warning, not an error on your own device. A few points that follow from that:

- Limits you set may still be enforced on the child's device even while the report is stale, because enforcement happens locally. Check on the child's device itself.
- Usage from that week isn't lost on the child's device right away. It ages out after about four weeks like all Screen Time data, so fix sync soon.
- The same message can appear for one of your own devices, for example an old iPad that sits in a drawer. If that device is no longer used, you can ignore the warning.

## Fix it, step by step

Do these on the **child's device** (or whichever device the message names):

1. **Connect it to Wi-Fi and unlock it.** A device that's been off, out of battery or in airplane mode can't sync.
2. **Check iCloud.** Open **Settings** and tap the name at the top. Look for a sign-in request, a password prompt or new terms to accept. Any pending iCloud alert can stall Screen Time sync.
3. **Confirm the Apple Account.** It must be the child's account that belongs to your Family Sharing group, not a parent's or an old account.
4. **Update iOS** on both devices: **Settings > General > Software Update**. Very different versions on the parent and child devices are a common trigger.
5. **Check App & Website Activity.** On the child's device, **Settings > Screen Time** should show reporting as on.
6. **Turn off Low Power Mode** on the child's device for a while.
7. **Restart both devices**, then leave the child's device unlocked on Wi-Fi for a few minutes.

Give it some hours before you judge. There's no fixed sync schedule.

## If the warning won't go away

Parents in Apple's forums report that the steps above don't always clear it, especially after the child moved to a new iPhone. These are community suggestions, not official Apple steps:

- **Sign the child's device out of iCloud and back in.** Restart afterwards.
- **Remove the old device** from the child's Apple Account (**Settings > [child's name]**, scroll to the device list) if the warning names a phone that's no longer used.
- **Turn Screen Time off and on for the child.** From the parent's device, go to **Settings > Screen Time**, tap the child's name and turn off App & Website Activity, then set it up again. This clears the child's history and limits, so note your settings first.
- **Reset network settings** on the child's device (**Settings > General > Transfer or Reset iPhone > Reset > Reset Network Settings**). Wi-Fi passwords are removed.

If none of that works, contact Apple Support with both devices' iOS versions.

## Common questions

### Does this mean my child turned off Screen Time?

Not necessarily. Usually it's just sync. With a Screen Time passcode only you know, a child can't turn off App & Website Activity. A child signing out of iCloud will produce the same warning, though, so check the child's device.

### Is the missing week gone forever?

The parent's report can't show what never arrived. If sync resumes within about four weeks, the child's device may still send those days, but there's no guarantee, and older days are deleted on the child's device anyway.

### It's my own iPad, not a child's device

Then it's the same problem as Share Across Devices: see [Screen Time not syncing](/screen-time-not-syncing/) and [Share Across Devices not working](/screen-time-not-syncing/).

## Where Screen Time History helps

For your own devices, [Screen Time History](/) on a Mac keeps every day of usage that syncs to it, iPhone included when Share Across Devices is on, so a week of sync trouble later doesn't shorten the history you already have. It reads your own Apple Account's data on that Mac; it isn't a parental control and doesn't show a child's devices.

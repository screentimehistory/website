---
title: What is "User Authentication" in Screen Time?
description: User Authentication in Screen Time is time logged to the system screens where you confirm it's you, such as Face ID, passcode and password prompts. Why it shows up and what to do when it's hours.
question: What is User Authentication in Screen Time?
updated: 2026-12-08
related: screen-time-24-hours, is-screen-time-accurate, screen-time-not-adding-up, screen-time-categories, screen-time-not-showing-apps
faq: true
---
**"User Authentication" in Screen Time is a system item, not an app you installed.** Apple doesn't document it, but users who see it link it to the moments the iPhone asks you to prove it's you: Face ID, Touch ID or passcode prompts, password sheets and similar confirmation screens. A few seconds or minutes a day is normal. Hours of User Authentication are very unlikely to be real use; they point to a counting glitch, the same kind that makes [Settings show 24 hours](/screen-time-24-hours/).

## Where you'll see it

1. Open **Settings > Screen Time** and tap **Daily Average** (on iOS 26 and earlier: **See All App & Website Activity**).
2. Choose **Day** and scroll **Most Used**, tapping **Show More**. User Authentication appears like an app row, usually near the bottom.

Users in Apple Community mostly noticed it after updating to iOS 18 ([example thread](https://discussions.apple.com/thread/255836694)).

## What probably counts as User Authentication

Based on what users describe, time can land here when a system prompt to confirm your identity is on screen, for example:

- Unlocking an app with **Require Face ID** (see [lock apps on iPhone](/lock-apps-iphone/)).
- Entering a passcode or password in a system sheet, such as for the App Store, Apple Account or a saved password.
- Approving an app's request for Screen Time access, which asks for Face ID, Touch ID or the passcode.

Apple hasn't confirmed this list. Treat it as the likely explanation, not an official one.

## When User Authentication shows hours

If the row shows an hour or more on a day you only unlocked things a few times:

1. Tap the row and check the hourly chart. Steady bars, especially at night, suggest the item is stuck in the background rather than on screen.
2. Restart the iPhone.
3. Install the latest iOS update in **Settings > General > Software Update**.
4. If it keeps growing every day, the last resort is turning **App & Website Activity** off and on in **Settings > Screen Time**. This deletes that device's Screen Time history.

On a child's device, a large User Authentication number on its own doesn't prove anything about what the child did. Look at the other rows and the hourly chart for the same period before drawing conclusions.

## Does it affect my total?

Yes. Time logged to User Authentication counts toward the day's total like any other row, so a stuck row inflates your Screen Time. That's one reason the total can look higher than what you remember; see [is Screen Time accurate?](/is-screen-time-accurate/)

## Common questions

### Is User Authentication a virus or someone logging into my phone?

Nothing in user reports suggests that. It's a normal system item that sometimes over-counts. If you're worried about account access, check your Apple Account's device list in **Settings > [your name]**.

### Can I hide or remove User Authentication from Screen Time?

No. You can't remove a single row from the report; see [delete Screen Time for one app](/delete-screen-time-one-app/).

### Is it the same as Screen Time passcode prompts?

Possibly part of it. Entering the Screen Time passcode is one of the system prompts users suspect, but Apple hasn't said exactly what is included.

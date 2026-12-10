---
title: What happens after failed Screen Time passcode attempts?
description: Wrong Screen Time passcodes lock entry for growing periods, about 1 minute up to an hour, but users report the iPhone isn't erased. What the waits are, what parents see, and how to reset instead.
question: What happens after 10 failed Screen Time passcode attempts?
updated: 2026-12-10
related: forgot-screen-time-passcode, forgot-passcode-option-missing, screen-time-passcode, change-screen-time-passcode, screen-time-has-been-restricted
faq: true
---
**After several wrong Screen Time passcodes, iOS makes you wait before you can try again, and the wait grows with each wrong entry; users report it tops out at about an hour per attempt, so ten wrong tries usually means an hour's lockout, not an erased iPhone.** Apple doesn't publish the Screen Time schedule. The "Erase Data after 10 failed attempts" setting belongs to the iPhone's own unlock passcode, which is a different code. If you've forgotten your own Screen Time passcode, stop guessing and [reset it with your Apple Account](/forgot-screen-time-passcode/).

## The lockout schedule users report

Apple documents escalating delays for the **device** passcode in its [Platform Security guide](https://support.apple.com/guide/security/sec20230a10d/web): 1 minute, 5 minutes, 15 minutes, 1 hour and longer. For the separate 4-digit **Screen Time** passcode, Apple publishes no table. Reports on Apple Community and in third-party guides broadly agree on this pattern, though the exact attempt numbers vary between iOS versions:

| Wrong entries | Reported wait |
|---|---|
| 1–5 | none |
| 6 | about 1 minute |
| 7 | about 5 minutes |
| 8 | about 15 minutes |
| 9 and later | about 60 minutes each |

Treat the numbers as approximate. What's consistent across reports: the waits get longer with each wrong entry, and nothing is wiped.

## Does the iPhone erase itself after 10 Screen Time attempts?

No erase is documented, and users don't report one. **Settings > Face ID & Passcode > Erase Data** only counts wrong unlock passcodes on the Lock Screen. Wrong Screen Time passcodes never count towards it.

## Does a parent find out?

On a child's device managed through Family Sharing, Apple documents two things:

- The parent can see when the passcode was last used: on the parent's device, **Settings > Family >** child's name **> Passcode & Management**, the **Last used** line shows the date and time of the last entry ([Apple](https://support.apple.com/guide/child-safety/ty3v2rlzjie5/web)).
- On iOS 27, Apple says parents "receive a notification any time they use the passcode on their device" ([Apple](https://support.apple.com/126533)).

Apple doesn't say whether wrong attempts alone send anything. Users haven't reported a separate "wrong passcode" alert.

## If it's your own passcode

The fastest route is never guessing:

1. Open **Settings** > **Screen Time** > **Passcode & Management** (on iOS 26 and earlier, find **Change Screen Time Passcode** on the Screen Time screen).
2. Tap **Change Screen Time Passcode**, then tap it again.
3. Authenticate with Face ID or your device passcode, and enter the Apple Account used for Screen Time Passcode Recovery if asked.
4. Set a new code.

The reset goes through your Apple Account rather than the old code, so the number of wrong guesses doesn't matter. If the reset option is missing, see [no "Forgot Passcode" option](/forgot-passcode-option-missing/).

## If it's a parent's passcode

The lockout is designed to stop guessing, and it works: at an hour per try after the ninth attempt, guessing a 4-digit code isn't realistic. Talk to the parent about the limit instead; they can add time, change the schedule, or approve **Ask For More Time** requests from their own phone. Passcode "finder" apps and websites ask for full access to your device or backups; avoid them.

## Common questions

### Does the timer keep running when the phone is off?

Apple doesn't document it. If you're the owner, skip the wait and use the Apple Account reset above.

### Is the Screen Time passcode the same as the lock screen passcode?

No. Apple says it "isn't the same as the passcode you use to unlock your device," and the two have separate counters.

### Can I see how many wrong attempts there were?

No. iOS shows only the waiting time. Parents see **Last used**, which records a successful entry.

## Where Screen Time History helps

Wrong attempts don't touch your usage data, but erasing a phone to get rid of a forgotten passcode does. [Screen Time History](/) is a FREE Mac app that keeps each day of Screen Time from your Mac, and your iPhone with Share Across Devices on, so saved days survive an erase.

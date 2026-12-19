---
title: Who can see your Screen Time? Privacy explained
description: Your Screen Time is visible on your own devices, to family organizers and parents for child accounts, and to apps only in limited ways. Apple says the sync is end-to-end encrypted.
question: Who can see my Screen Time?
updated: 2026-12-02
related: see-child-screen-time-history, screen-time-not-syncing, screen-time-website-history, knowledgec-db-screen-time, screen-time-reset-after-ios-update
faq: true
---
**Mostly just you, on your own devices.** Screen Time data is stored on your devices and, with Share Across Devices on, synced between devices on your Apple Account with end-to-end encryption, so Apple says it can't read it. The main exception is Family Sharing: a parent or guardian can see a child's Screen Time. Other people can see it only if they can unlock one of your devices, and apps get very limited access.

## Who can see it

### You, on every device with your Apple Account

With **Share Across Devices** on, your iPhone, iPad and Mac each show the combined report, and you can pick a single device from the device selector. Anyone who can unlock one of those devices can open the report too. If you share a Mac user account or an iPad with someone, they see your usage.

### Parents and guardians (Family Sharing)

For a child account in a Family Sharing group, the organizer and parents/guardians can see the child's Screen Time report on their own devices: total time, apps, websites, pickups and notifications. See [how to see your child's Screen Time history](/see-child-screen-time-history/).

Adults in the same family group can't see each other's Screen Time. Being in a family plan for iCloud storage or subscriptions doesn't share your usage with anyone.

### Apple

Apple's [iCloud data security overview](https://support.apple.com/102651) lists Screen Time among the data categories that are end-to-end encrypted, decryptable only on your trusted devices. Apple's Platform Security guide says usage data syncs between your devices through CloudKit end-to-end encryption, and between a parent's and child's devices through an end-to-end encrypted channel ([Apple Platform Security](https://support.apple.com/guide/security/secd8831e732/web)).

### Apps

On iPhone and iPad, third-party apps can't read your Screen Time report. Apps that use Apple's Screen Time framework, with your permission, can set limits and show usage reports inside the app, but the framework is designed so the raw numbers don't leave that report. That's also why [Shortcuts can't read Screen Time](/screen-time-shortcuts-automation/).

On a Mac, the underlying databases can be read by apps you give **Full Disk Access**, which is a broad permission. Grant it only to apps you trust, and check the list in **System Settings > Privacy & Security > Full Disk Access** from time to time. See [where Screen Time data is stored on a Mac](/knowledgec-db-screen-time/).

### Employers and schools

A managed device (through a company or school) can have its own restrictions, but standard Screen Time reports aren't sent to the organization. Device management is a separate system; ask your IT department what it collects.

## Hide or remove your Screen Time

- **Stop syncing to one device:** turn off **Share Across Devices** on that device. Its report then shows only its own usage.
- **Delete it:** turn off **App & Website Activity** in Screen Time. That clears the report on that device and turns off limits; see [Screen Time reset](/screen-time-reset-after-ios-update/).
- **Protect settings:** a Screen Time passcode stops others changing your limits. It doesn't hide the report from someone using your unlocked device.

There's no way to delete a single app or day from the report.

## Common questions

### Can someone see my Screen Time from their phone?

Only if your devices are signed in to their Apple Account, or if you're a child in their Family Sharing group.

### Can my partner see my Screen Time?

Not through Family Sharing between adults. Only if they can unlock your device, or your devices use a shared Apple Account.

### Does Screen Time record what I type or the pages I read?

No. It records time per app, website domains, pickups and notifications, not content. See [Screen Time website history](/screen-time-website-history/).

## Where Screen Time History helps

[Screen Time History](/) is a Mac app built around the same privacy model: no account and no analytics. It reads Screen Time data locally with Full Disk Access, keeps every day from the day it's installed, and backs up the history to your own iCloud.

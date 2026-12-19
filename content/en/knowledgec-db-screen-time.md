---
title: knowledgeC.db and Screen Time on Mac, explained
description: knowledgeC.db is a macOS SQLite database that records app usage behind Screen Time. Where it is, how to read it safely, and why it holds only a few weeks.
question: What is knowledgeC.db and how do I read Screen Time data from it?
updated: 2026-12-19
related: export-screen-time-data-mac, see-screen-time-from-months-ago, keep-screen-time-history-forever
---
**knowledgeC.db is a SQLite database where macOS records activity such as which app was in use and when.** The per-user copy is at `~/Library/Application Support/Knowledge/knowledgeC.db`, and it's one of the sources behind Screen Time. You can read it with the built-in `sqlite3` tool once Terminal has Full Disk Access, ideally on a copy. It is undocumented, covers only about the same four weeks as the Screen Time report, and on recent macOS versions much usage data has moved to a newer store called Biome.

## Where it is and what's inside

The file sits in your user Library, next to companion files ending in `-wal` and `-shm` that hold recent writes. The main table is `ZOBJECT`. Each row is an event with a start and end time and a "stream" name that says what kind of event it is. The ones relevant to Screen Time:

- `/app/usage`: which app was in the foreground, with `ZVALUESTRING` holding the bundle identifier (for example `com.apple.Safari`).
- `/app/webUsage`: website time recorded for browsers.

`ZSTARTDATE` and `ZENDDATE` are in Mac absolute time: seconds since January 1, 2001. Add 978307200 to get Unix time. The `ZSOURCE` column points to the `ZSOURCE` table, which includes a device identifier, so rows synced from other devices can be told apart.

There is also a system-wide copy under `/private/var/db/CoreDuet/Knowledge/`, which is protected more strictly. For your own usage, the one in your Library is the one to look at.

## How to read it safely

1. Open **Apple menu > System Settings > Privacy & Security > Full Disk Access** and turn it on for **Terminal**. Quit and reopen Terminal.
2. Copy the database and its companion files to a folder of your own: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Open the copy: `sqlite3 ~/kc/knowledgeC.db`
4. List the streams your Mac records: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Check the date range: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Type `.quit` when you're done, and switch Full Disk Access for Terminal off if you no longer need it.

Why copy first: the live file is in use by the system. Reading a copy can't interfere with it, and you won't accidentally change anything. Copy the `-wal` file too, or the most recent records may be missing.

For a per-app, per-day CSV query, see [export Screen Time data on Mac](/export-screen-time-data-mac/).

## Where Biome stores newer usage

| Store | Location and format |
|---|---|
| knowledgeC.db | `~/Library/Application Support/Knowledge/knowledgeC.db`, SQLite |
| Biome | `~/Library/Biome/streams/`, binary segment files, often called SEGB |
| Biome sync information | `~/Library/Biome/sync/` |

The `App.InFocus` stream can contain `local` usage for this Mac and a `remote` folder per synced device. On recent macOS, iPhone usage may be in Biome rather than knowledgeC.db. See [research notes](https://gist.github.com/0xdevalias/38cfc92278f85ae89a46f0c156208fd5) and the [SEGB write-up](https://www.magnetforensics.com/blog/event-snapshots-in-magnet-axiom/Context).

After granting Terminal Full Disk Access, inspect locations with:

```
ls ~/Library/Biome/streams/restricted/ ~/Library/Biome/streams/public/ 2>/dev/null
```

Look for `App.InFocus`. If present at this path, copy it before inspecting:

```
cp -R ~/Library/Biome/streams/restricted/App.InFocus ~/biome-copy/
```

Biome isn't SQLite; it needs a parser for the segment format. Reconstructed foreground durations can differ from Apple's report, and paths vary by OS version. Never edit the originals. Biome is local storage; Screen Time syncing is end-to-end encrypted according to [Apple's iCloud security overview](https://support.apple.com/102651).

## Limits to keep in mind

- **Same short window.** Records are pruned on roughly the same schedule as Screen Time, about four weeks. The database is not a hidden long-term archive, and deleted days can't be recovered from it.
- **Biome.** Since macOS 13 and iOS 16, Apple records much usage data in Biome, under `~/Library/Biome`, in an undocumented format. Depending on your version, `knowledgeC.db` may hold less than the Screen Time report shows, or some streams may be empty.
- **Undocumented and changing.** Apple can change table and stream names in any update. A query that works today may return nothing after an update.
- **Totals won't always match.** Screen Time applies its own rules to overlapping and very short sessions, so your sums can differ from Apple's report.
- **iPhone data.** iPhone usage only reaches the Mac when Share Across Devices is on, and where it's stored depends on the macOS version.

## Common questions

### Is there a knowledgeC.db on iPhone?

iOS has similar databases, but they aren't accessible on a normal iPhone. Apps and users can't open them, so the Mac is the practical place to read this data.

## Where Screen Time History helps

[Screen Time History](/) is a Mac app that reads Screen Time data with Full Disk Access, so you don't have to write queries or follow format changes yourself. It keeps every day from the day it's installed, including the iPhone when Share Across Devices is on, and can't bring back days the system already removed.

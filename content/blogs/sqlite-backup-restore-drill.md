---
title: "Two SQLite backups passed an integrity check. Only one restored the latest ticket."
date: 2026-11-30T09:00:00+07:00
draft: false
author: "Mahmoud Ouf"
tags: ["System Administration", "Backups"]
categories: ["System Administration"]
description: "A two-ticket restore drill with a live SQLite WAL, Python’s online backup API and an application-level check."
toc: true
---

Both restored databases opened. Both returned `ok` from `PRAGMA quick_check`. One was missing ticket 102, which the service had already committed before either backup began.

## Reproduce the result

The script creates a temporary SQLite database in write-ahead logging (WAL) mode. It commits ticket 101 and performs a checkpoint, so that ticket is in the main database file. It then commits ticket 102 and keeps the connection open. At that point the script makes two backups. One copies only the main file. The other uses Python’s SQLite online backup API.

Download the script and run `python3 sqlite-restore-check.py`. It needs the Python standard library, creates its own temporary directory and removes it when it exits. The exercise ran locally on macOS with SQLite 3.51.0 and 3.53.1. These were the results on both versions. [Download the exercise](/examples/sqlite-restore-check.py)

```text
file copy: quick_check=ok, tickets=[101]
online backup: quick_check=ok, tickets=[101, 102]
```

## What the restore proved

The file-only copy was internally consistent at an older point in time. Ticket 102 was still represented in the WAL when the main file was copied. The online backup captured the committed state. Opening both restored files independently and querying the ticket IDs exposed the difference.

For a Linux service using SQLite, an operator can use a known committed record as an acceptance check after restoring a snapshot to a separate path. Record the backup method, the expected record and the observed result before handing the service back. A successful integrity check alone would have signed off on both copies in this exercise.

The fixture covers a single local database. Storage failure, encrypted backups, restore time and acceptable data loss for a real service are separate tests. [SQLite backup API](https://www.sqlite.org/backup.html) · [SQLite write-ahead logging](https://www.sqlite.org/wal.html)

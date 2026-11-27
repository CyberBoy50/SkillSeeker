---
name: disk-timeline-basics
description: Build a disk timeline from a forensic image and identify the events that matter to the investigation.
domain: Digital Forensics
level: intermediate
minutes: 90
frameworks:
  attack: [TA0007]
  csf: [DE.CM-1]
tags: [forensics, disk, timeline]
---
## Purpose

Build a disk timeline from a forensic image and identify the events that matter to the investigation.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Verify the image hash and mount or process it read-only; never write to the original.
2. Generate a timeline of file system events: creation, modification, access, and deletion.
3. Filter the timeline to the incident window and the accounts or paths in scope.
4. Flag executions, downloads, archive creation, and deletion or wiping activity.
5. Correlate disk events with log and memory findings to confirm or challenge the timeline.
6. Write the findings as a short narrative with timestamps and file paths, and note what the timeline cannot prove.

## Verification

The timeline is built from a verified read-only image, filtered to the incident window, and correlated with at least one other source.

## Common mistakes

Working on the original disk; presenting a timestamp as proof without checking its source.

## Framework mapping

- MITRE ATT&CK: TA0007
- NIST CSF 2.0: DE.CM-1

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.

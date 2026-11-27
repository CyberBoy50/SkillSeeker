---
name: log-triage-basics
description: Triage logs during an incident: find the signal, build a timeline, and hand it to the responder.
domain: SOC Operations
level: beginner
minutes: 45
frameworks:
  attack: [TA0007]
  csf: [DE.CM-1]
tags: [logs, siem, triage]
---
## Purpose

Triage logs during an incident: find the signal, build a timeline, and hand it to the responder.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Define the time window and the assets in scope before opening any log source.
2. Pull authentication, process, and network logs for the window and normalise timestamps to one timezone.
3. Search for the known indicator first, then widen to anomalies: rare processes, odd hours, unusual destinations.
4. Build a timeline of the interesting events in order, with source and timestamp for each.
5. Separate confirmed malicious events from unexplained anomalies and list the anomalies as open questions.
6. Hand over the timeline with a one-paragraph summary: what happened, when, on what, and what is still unknown.

## Verification

The timeline is ordered, sourced, and time-normalised; open questions are listed, not guessed at.

## Common mistakes

Cherry-picking logs that fit a theory; mixing timezones in the timeline.

## Framework mapping

- MITRE ATT&CK: TA0007
- NIST CSF 2.0: DE.CM-1

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.

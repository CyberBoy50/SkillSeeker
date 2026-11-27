---
name: soc-alert-triage
description: Triage a SOC alert from first sight to a disposition: true positive, false positive, or needs escalation.
domain: SOC Operations
level: beginner
minutes: 30
frameworks:
  attack: [TA0007]
  csf: [DE.AE-2, RS.AN-1]
tags: [soc, triage, alerts]
---
## Purpose

Triage a SOC alert from first sight to a disposition: true positive, false positive, or needs escalation.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Read the alert in full: what fired, on which asset, at what time, and with what severity.
2. Gather context: the asset owner, its role, recent changes, and whether the same alert fired before.
3. Check the raw evidence behind the alert: the log lines, the process, the network connection.
4. Decide the disposition: true positive, false positive, benign true positive, or escalate for investigation.
5. If true positive, contain first (isolate or block), then document the timeline.
6. Write a short triage note with the disposition, the evidence, and the next action, and close or escalate the ticket.

## Verification

Every alert has a disposition, evidence, and a next action; nothing is closed without a reason recorded.

## Common mistakes

Closing alerts because they look familiar; escalating everything without checking the evidence first.

## Framework mapping

- MITRE ATT&CK: TA0007
- NIST CSF 2.0: DE.AE-2, RS.AN-1

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.

---
name: phishing-email-analysis
description: Analyse a suspicious email: headers, links, attachments and sender reputation, without detonating anything.
domain: SOC Operations
level: intermediate
minutes: 45
frameworks:
  attack: [T1566]
  csf: [DE.AE-2, PR.AT-1]
tags: [phishing, email, analysis]
---
## Purpose

Analyse a suspicious email: headers, links, attachments and sender reputation, without detonating anything.

## When to use

Use this skill when the task matches its domain and you are working on a system you own or have written permission to test.

## Prerequisites

- Written authorisation to test the target system.
- Access to the system or data described in the steps.
- A way to record evidence (notes, screenshots, or logs).

## Steps

1. Preserve the original message and work from a copy; never forward it to real users.
2. Read the headers: Return-Path, Received chain, SPF/DKIM/DMARC results, and the Reply-To address.
3. Hover over links to reveal the real destination; expand shortened URLs in a safe sandbox only.
4. Check attachments by hash against a reputation source; do not open them on a workstation.
5. Compare the sender, tone, and requested action against the organisation's known patterns.
6. Record the verdict (phishing, spam, or legitimate), the indicators, and whether anyone clicked or replied.

## Verification

The verdict is recorded with header evidence, link destinations, and attachment hashes; no attachment was executed on a user machine.

## Common mistakes

Clicking a link to 'check it'; replying to the sender; deleting the email before preserving evidence.

## Framework mapping

- MITRE ATT&CK: T1566
- NIST CSF 2.0: DE.AE-2, PR.AT-1

## References

- MITRE ATT&CK knowledge base (attack.mitre.org)
- NIST Cybersecurity Framework 2.0
- agentskills.io open standard for skill format

> AUTHORIZED USE ONLY — only test systems you own or have written permission to test. The operator alone is responsible.
